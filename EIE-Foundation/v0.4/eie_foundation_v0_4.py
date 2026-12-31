#!/usr/bin/env python3
"""EIE foundation v0.4 — separate experimental rebuild of Luke's rules.
Archive-first discovery; no calculator interface. Core: structural S and I only. Host Python handles storage, search scheduling,
metadata, display, validation and bounded enumeration, not numerical answers.
No third-party packages. Original Dragon Z source and archive are not accessed.
"""
import json
import os
import time
import hashlib
import sys
from collections import deque

VERSION = 'EIE-foundation-v0.3'
LEGACY_ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_3_archive.json')
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_4_archive.json')
DIRECTIONS = ('0+', 'i0', '-0', '-i0')
# Background rule: I moves to the next orientation in this ordered cycle.
NEXT = dict(zip(DIRECTIONS, ('i0', '-0', '-i0', '0+')))
OPPOSITE = dict(zip(DIRECTIONS, ('-0', '-i0', '0+', 'i0')))
ROOT = ('0+', '', '', '', '')
FAMILIES = ('events','paths','orientations','counter','plane','roles','slots',
            'splitters','mergers','products','divisions','tangents','deadlocks',
            'approaches','differences','groups','wanted','primitives',
            'path_index','compressions','addition_routes','repeat_observations','operators','expression_slots','visits','feedback')

# --------- mathematical kernel: no native numeric arithmetic ---------
def S(state):
    """Lay one unit in the current orientation, or cancel its opposite."""
    direction, *units = state
    bank = dict(zip(DIRECTIONS, units))
    opposite = OPPOSITE[direction]
    cancelled = bool(bank[opposite])
    if cancelled:
        bank[opposite] = bank[opposite][:-1]  # structural removal, not subtraction
    else:
        bank[direction] = ''.join((bank[direction], '1'))
    return (direction, *(bank[d] for d in DIRECTIONS)), cancelled


def I(state):
    """One turn; orientation is retained even at zero magnitude."""
    direction, *units = state
    return (NEXT[direction], *units)


def unit_counts(state):
    return tuple(state[1:])


def regroup(units, size, step=S):
    """Physical splitting: count one unit per S, compare structurally."""
    if not size:
        return None
    groups, remainder, quotient = [], ROOT, ROOT
    for unit in units:
        if unit != '1':
            raise ValueError('Non-unit in split')
        remainder, _ = step(remainder)
        if remainder[1] == size:
            groups.append(remainder[1])
            quotient, _ = step(quotient)
            remainder = ROOT
    return {'groups': groups, 'quotient_units': quotient[1], 'remainder_units': remainder[1]}


def display(state):
    # Host display only; these lengths are never fed into core discoveries.
    d, p, i, n, j = state
    real = str(len(p)) if p else ('-' + str(len(n)) if n else '0')
    imag = ('+' + str(len(i)) + 'i') if i else ('-' + str(len(j)) + 'i' if j else '')
    return real + imag + ' [' + d + ']'


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def digest(data):
    return hashlib.sha256(canonical(data).encode('utf-8')).hexdigest()


class Engine:
    def __init__(self, replay=False, session=1):
        self.replaying = replay
        self.session = session
        self.records = []
        self.archives = {name: [] for name in FAMILIES}
        self.keys = {}
        self.paths = {}
        self.states = {}
        self.roles = {}
        self.frontier = deque([''])
        self.path_expanded = set()
        self.counters = {}
        self.wants = {}
        self.visit_queue = deque()
        self.visit_scheduled = set()
        self.visit_cursor = 0
        self.emit('paths', '', {'recipe':'','state':list(ROOT),'parent':None,'action':'Z0','cancelled':False})
        self.paths[''] = self.records[-1]['gid']
        self.states[''] = ROOT
        self.emit('plane', canonical(list(ROOT)), {'state':list(ROOT),'path':self.paths['']})
        self.establish()  # mandatory genesis, before any S execution

    def emit(self, family, key, data):
        """Z0: all records receive an ID, recipe/evidence and clock stamp here."""
        k = (family, key)
        if k in self.keys:
            return self.keys[k]
        gid = len(self.records) + 1  # host-only archive ID, never core arithmetic
        record = {'gid':gid, 'z0_tick':gid, 'family':family, 'key':key, 'data':data}
        if not self.replaying:
            record['stamp'] = {'session':self.session, 'wall_ns':time.time_ns(),
                               'monotonic_ns':time.monotonic_ns(), 'cpu_ns':time.process_time_ns()}
            record['previous_hash'] = self.records[-1]['hash'] if self.records else 'GENESIS'
            record['hash'] = digest(record)
        self.records.append(record)
        self.archives[family].append(record)
        self.keys[k] = gid
        return gid

    def role(self, name, evidence, rule):
        if name not in self.roles:
            self.roles[name] = self.emit('roles', name, {'name':name,'evidence':evidence,'recognition_rule':rule})

    def primitive(self, action, state, purpose):
        """Every actual kernel invocation has a unique Z0 record; cache reads do not."""
        if action == 'S':
            if len(self.archives['orientations']) != len(DIRECTIONS) or 'full_turn' not in self.roles:
                raise ValueError('S before orientation cycle completed')
            after, cancelled = S(state)
        elif action == 'I':
            after, cancelled = I(state), False
        else:
            raise ValueError('Only S and I are core actions')
        gid = self.emit('primitives',str(len(self.archives['primitives'])),
            {'action':action,'before':list(state),'after':list(after),'cancelled':cancelled,'purpose':purpose})
        return after,cancelled,gid

    def walk(self, recipe):
        if set(recipe)-{'S','I'}:
            raise ValueError('Only S and I are core actions')
        if recipe in self.paths:
            return self.paths[recipe], self.states[recipe]
        prefix = ''
        for action in recipe:
            next_recipe = ''.join((prefix, action))
            if next_recipe not in self.paths:
                old = self.states[prefix]
                state,cancelled,execution = self.primitive(action,old,'path:'+next_recipe)
                gid = self.emit('paths', next_recipe, {'recipe':next_recipe,'state':list(state),
                    'parent':self.paths[prefix],'action':action,'cancelled':cancelled,'execution':execution})
                self.paths[next_recipe], self.states[next_recipe] = gid, state
                self.emit('plane', canonical(list(state)), {'state':list(state),'path':gid})
                if cancelled:
                    self.role('subtract', gid, 'An S unit meets an opposing unit and cancels')
                if action == 'S' and prefix.endswith('S') and not cancelled and not self.records[self.paths[prefix]-1]['data']['cancelled']:
                    self.role('add', gid, 'Consecutive S placements in the same direction without cancellation')
                if state[3] or state[4]:
                    self.role('negative', gid, 'A unit remains in a negative orientation')
                if (state[1] or state[3]) and (state[2] or state[4]):
                    self.role('plane', gid, 'Both axes retain units')
            prefix = next_recipe
        return self.paths[recipe], self.states[recipe]

    def establish(self):
        # Four ordered zero orientations before any nonzero walk.
        recipe = ''
        for direction in DIRECTIONS:
            gid, state = self.walk(recipe)
            if state[0] != direction or any(unit_counts(state)):
                raise ValueError('Orientation cycle violated')
            self.emit('orientations', direction, {'orientation':direction,'path':gid,'recipe':recipe})
            recipe = ''.join((recipe,'I'))
        gid, state = self.walk(recipe)
        if state != ROOT:
            raise ValueError('Four turns must return to starting orientation')
        self.role('full_turn', gid, 'Four I actions returned to the original oriented zero')

    def count(self, extent):
        # range is only the host work quota. Each value is made by S.
        recipe = ''
        for _ in range(extent + 1):
            gid, state = self.walk(recipe)
            self.counters[state[1]] = self.emit('counter', state[1], {'units':state[1],'path':gid,'recipe':recipe})
            # S walks along all four learned orientations.
            turn_recipe = ''
            for direction in DIRECTIONS:
                path = ''.join((turn_recipe, recipe))
                self.walk(path)
                turn_recipe = ''.join((turn_recipe,'I'))
            recipe = ''.join((recipe,'S'))

    def expand(self, budget):
        for _ in range(budget):
            parent = self.frontier.popleft()
            if parent in self.path_expanded:
                raise ValueError('duplicate expansion')
            self.path_expanded.add(parent)
            for action in ('S','I'):
                recipe = ''.join((parent,action))
                self.walk(recipe)
                self.frontier.append(recipe)

    def split_template(self):
        # The given template is notation, not a source of numerical answers.
        template = '00404'
        # Construct the display alphabet by enumerating already-walked counters.
        lookup = dict(zip('0123456789', self.counters))  # display labels for ordered, already discovered counters
        if any(c != '0' and c not in lookup for c in template):
            return
        expanded = ''.join('0' if c == '0' else lookup[c] for c in template)
        parts = expanded.split('0')  # preserve empty groups from leading zeros
        gid = self.emit('splitters',template,{'template':template,'expanded':expanded,'groups':parts,
                          'evidence':[self.counters[lookup[c]] for c in template if c != '0']})
        self.role('split',gid,'A zero separator creates distinct groups, including empty groups')
        # Explore every mask of the three separator occurrences; keep all variants.
        variants = [('','')]
        for char in expanded:
            if char == '0':
                variants = [(a + mark, b + flag) for a,b in variants for mark,flag in (('0','keep'),('','join'))]
            else:
                variants = [(a + char,b) for a,b in variants]
        for merged, mask in variants:
            m = self.emit('mergers', mask, {'splitter':gid,'choices':mask,'symbols':merged})
            if 'join' in mask:
                self.role('merge',m,'A separator is removed and adjacent symbol sequences join')
        self.emit('mergers','raw-digit-join',{'splitter':gid,'notation':'raw digits, not a numerical result','symbols':''.join(c for c in template if c != '0')})

    def group_paths(self):
        # Explore cumulative stacks of counted parts. This is a supplied exploration
        # policy, not multiplication. Each new state must be walked before use.
        total = ''
        prior = None
        for part in self.counters:
            if not part:
                continue
            total = ''.join((total, part.replace('1','S')))
            gid,state = self.walk(total)
            g = self.emit('groups',part,{'part_units':part,'previous_group':prior,
                'expanded_recipe':total,'path':gid,'total_units':state[1]})
            if prior is not None:
                self.role('group',g,'Counted part is stacked onto an existing whole')
            prior = g

    def operator(self, symbol, role):
        # A symbol is a host notation for an earned role, never a kernel action.
        if role not in self.roles:
            raise ValueError('Operator not earned')
        evidence = self.roles[role]
        return self.emit('operators',symbol,{'symbol':symbol,'role':evidence,
            'witness':self.records[evidence-1]['data']['evidence']})

    def index_paths(self):
        # Every distinct recipe is retained, even when another recipe has the
        # same placement. State includes orientation; coordinates do not.
        for recipe,path in self.paths.items():
            st = self.states[recipe]
            self.emit('path_index',recipe,{'path':path,'recipe':recipe,
                'state':list(st),'placement':self.keys['plane',canonical(list(st))],
                'coordinate_units':list(st[1:])})
            runs = []
            for action in recipe:
                if runs and runs[-1][0] == action:
                    runs[-1][1] = ''.join((runs[-1][1],'1'))
                else:
                    runs.append([action,'1'])
            # Compress only using a previously counted magnitude. Preserve the
            # literal route for any run whose count has not yet been archived.
            tokens = []
            for action,units in runs:
                counter = self.counters.get(units)
                tokens.append({'action':action,'units':units,'counter':counter,
                    'expanded':units.replace('1',action),
                    'notation':str(len(units))+action if counter is not None else units.replace('1',action)})
            key = canonical([path,[t['counter'] for t in tokens]])
            self.emit('compressions',key,{'path':path,'tokens':tokens,
                'expanded_recipe':recipe,'state':list(st),
                'notation': ' '.join(t['notation'] for t in tokens) or 'Z0',
                'literal_score':(''.join('1'+a for a in recipe) + ('0I' if 'I' not in recipe else '')) if recipe else '0S0I'})

    def addition_route(self, target, blocks, kind):
        # Observe, don't calculate: a concatenation must exactly match a route
        # that was already walked. Locks refer to counted paths, not integers.
        recipe = ''.join(b.replace('1','S') for b in blocks)
        if self.paths.get(recipe) != target:
            raise ValueError('Addition observation must refer to existing path')
        if 'add' not in self.roles:
            return None
        op = self.operator('+','add')
        locks = [self.counters[b] for b in blocks]
        key = canonical([target,locks])
        gid = self.emit('addition_routes',key,{'target_path':target,'locks':locks,
            'blocks':list(blocks),'expanded_recipe':recipe,'operator':op,'kind':kind,
            'locked_paths':[self.records[k-1]['data']['path'] for k in locks]})
        return gid

    def observe_routes(self):
        """Discover alternative expressions for *existing* straight S paths.
        No walk, S, I, or product executor is invoked by this phase. Structural
        splitting, repeated-block recognition and symbol conventions are given.
        """
        self.index_paths()
        if 'subtract' in self.roles:
            self.operator('-','subtract')
        if 'add' not in self.roles:
            return
        self.operator('+','add')
        parts = list(self.counters)
        if not parts:
            return
        # Each observed pure-S route has a known target; no unobserved product
        # is made just to populate an operand table.
        targets = [(r,p) for r,p in self.paths.items() if not set(r)-{'S'}]
        pending = []
        for recipe,target in targets:
            units = self.states[recipe][1]
            # All ordered two-lock splits supported by counted operands.
            for left in parts:
                if units.startswith(left):
                    right = units[len(left):]  # structural slicing only
                    if right in self.counters:
                        ar = self.addition_route(target,[left,right],'two_locks')
                        self.emit('expression_slots',canonical(['+',left,right,target]),{
                            'operator':'+','operator_record':self.keys['operators','+'],
                            'locks':[self.counters[left],self.counters[right]],'target_path':target,
                            'compressed_locks':[str(len(left))+'S',str(len(right))+'S'],
                            'witness':ar,'expanded_recipe':recipe})
            # Consume identical nonempty blocks from the already existing path.
            for block in parts:
                if not block or not units:
                    continue
                tail = units
                repeat = []
                while tail.startswith(block):
                    tail = tail[len(block):]
                    repeat.append(block)
                if tail:
                    continue
                count = ''.join('1' for _ in repeat)
                if count not in self.counters:
                    continue
                ar = self.addition_route(target,repeat,'repeated_locks')
                obs = self.emit('repeat_observations',canonical([block,count]),{
                    'block':block,'repeat_units':count,'target_path':target,
                    'addition_route':ar,'expanded_recipe':recipe,'zero_case':False})
                pending.append(obs)
        # Zero products retain the distinct operand locks. Empty repetitions
        # are an explicit structural background case, not an empirical factorization.
        if '' in self.counters:
            for block in parts:
                for unit,count in ((block,''),('',block)):
                    obs = self.emit('repeat_observations',canonical([unit,count]),{
                        'block':unit,'repeat_units':count,'target_path':self.paths[''],
                        'addition_route':None,'expanded_recipe':'','zero_case':True})
                    pending.append(obs)
        # Earn * only after a real repeated addition of nonempty units exists.
        if 'multiply' not in self.roles:
            for obs in pending:
                d = self.records[obs-1]['data']
                if not d['zero_case'] and d['repeat_units'].startswith('11'):
                    self.role('multiply',obs,'Observed repeated identical counted locks on an already walked addition route')
                    break
        if 'multiply' not in self.roles:
            return
        op = self.operator('*','multiply')
        for obs in pending:
            d = self.records[obs-1]['data']
            block,count = d['block'],d['repeat_units']
            target = d['target_path']
            locks = [self.counters[block],self.counters[count]]
            key = canonical([block,count])
            product = self.emit('products',key,{'block':block.replace('1','S'),
                'repeat_units':count,'expanded_recipe':d['expanded_recipe'],
                'result_units':self.records[target-1]['data']['state'][1],
                'path':target,'method':'observed_existing_path','observation':obs,
                'operator':op,'operands':locks})
            self.emit('expression_slots',canonical(['*',block,count,target]),{
                'operator':'*','operator_record':op,'locks':locks,'target_path':target,
                'compressed_locks':[str(len(block))+'S',str(len(count))+'S'],
                'witness':product,'expanded_recipe':d['expanded_recipe']})
        for product in self.archives['products']:
            d = product['data']
            block,count = d['block'].replace('S','1'),d['repeat_units']
            if not count:
                continue
            previous = self.keys.get(('products',canonical([block,count[:-1]])))
            if previous is None:
                continue
            diff = self.emit('differences',canonical([previous,product['gid']]),{
                'previous':previous,'next':product['gid'],'change_units':block,
                'change_path':self.paths[block.replace('1','S')],
                'evidence':self.counters[block]})
            if block:
                self.role('difference',diff,'Adjacent observed repeats differ by one already walked block')

    def divisions(self):
        parts = list(self.counters)
        one = next((u for u in parts if u == '1'),None)
        chain = []
        for a in parts:
            for b in parts:
                key = canonical([a,b])
                existing = self.keys.get(('divisions',key))
                if existing is not None:
                    if a == one: chain.append((b,existing))
                    continue
                if ('deadlocks',key) in self.keys:
                    continue
                def traced_step(state):
                    after,cancelled,_ = self.primitive('S',state,'regroup:'+key)
                    return after,cancelled
                result = regroup(a,b,traced_step)
                if result is None:
                    self.emit('deadlocks',canonical([a,b]),{'rule':'Cannot form a group containing zero units','numerator_units':a,'group_units':b,
                             'evidence':[self.counters[a],self.counters[b]]})
                    continue
                quotient_path,_ = self.walk(result['quotient_units'].replace('1','S'))
                remainder_path,_ = self.walk(result['remainder_units'].replace('1','S'))
                d = self.emit('divisions',canonical([a,b]),{'numerator_units':a,'group_units':b,
                    'evidence':[self.counters[a],self.counters[b]],'quotient_path':quotient_path,'remainder_path':remainder_path,**result})
                if result['groups']:
                    self.role('divide',d,'A completed group is counted by a structural split')
                if result['remainder_units']:
                    self.role('remainder',d,'Unfilled group retains leftover units')
                if a == one:
                    chain.append((b,d))
        # Fixed positive numerator, denominators increase by one unit; a finite
        # witness of decreasing positive fractions, not a proof of an infinite limit.
        if len(chain) >= 3 and all(new == ''.join((old,'1')) for (old,_),(new,_) in zip(chain,chain[1:])):
            a = self.emit('approaches',canonical([b for b,_ in chain]),{'numerator_units':'1','denominator_units':[b for b,_ in chain],
                'division_records':[d for _,d in chain],'target_units':'','rule':'Fixed positive numerator; strictly increasing positive denominators','finite_witness':True})
            self.role('limit_candidate',a,'Finite sequence approaches zero without a zero numerator; no infinite limit asserted')

    def tangents(self):
        for units,counter in self.counters.items():
            base = units.replace('1','S')
            for kind,branch in (('turn','IS'),('back','IIS')):
                recipe = ''.join((base,branch))
                gid,state = self.walk(recipe)
                self.emit('tangents',canonical([base,kind]),{'main_counter':counter,'branch':kind,'recipe':recipe,'path':gid,'state':list(state)})

    def slot(self,left,right,depth):
        # Independently explore a relative recipe from oriented Z0. Apply the
        # same recipe to the locked left state to test closure against right.
        # Retain all bounded recipes, even when placements coincide.
        l, ls = self.walk(left)
        r, rs = self.walk(right)
        key = canonical([left,right,depth])
        if ('slots',key) in self.keys:
            return
        queue = deque([''])
        tested = []
        closures = []
        closed = None
        while queue:
            gap = queue.popleft()
            root_path, relative = self.walk(gap)
            applied_path, applied = self.walk(''.join((left,gap)))
            tested.append({'gap_path':root_path,'application_path':applied_path})
            if applied == rs:
                witness = {'gap_recipe':gap,'gap_path':root_path,'gap_state':list(relative),'path':applied_path}
                closures.append(witness)
                if closed is None:
                    closed = witness
            if len(gap) >= depth:
                continue
            for action in ('S','I'):
                g = ''.join((gap,action))
                queue.append(g)
        slot_id = self.emit('slots',key,{'left':l,'right':r,'left_state':list(ls),'right_state':list(rs),
            'gap_initial':list(ROOT),'gap_origin_path':self.paths[''],'search_depth':depth,'tested_paths':tested,'closure':closed,'closures':closures,
            'status':'closed' if closed is not None else 'unresolved_within_bound'})
        if closed is not None:
            self.role('slot_relation',slot_id,'Independent zero-root recipe closes the two locked states when applied to left')
        else:
            self.want(right_state=rs, source=slot_id, label='slot relation '+key, relation=[left,right])
        self.resolve_wants()

    def want(self,right_state,source=None,label='',relation=None):
        key = canonical([list(right_state),source,label,relation])
        if key not in self.wants:
            gid = self.emit('wanted',key,{'status':'requested','target':list(right_state),'source':source,'label':label,'relation':relation})
            self.wants[key] = (gid,tuple(right_state),relation)

    def resolve_wants(self):
        for key,(gid,state,relation) in self.wants.items():
            if relation is None:
                found = self.keys.get(('plane',canonical(list(state))))
            else:
                found = next((s['gid'] for s in self.archives['slots'] if s['data']['status']=='closed' and
                    self.records[s['data']['left']-1]['data']['recipe']==relation[0] and
                    self.records[s['data']['right']-1]['data']['recipe']==relation[1]),None)
            if found is not None:
                self.emit('wanted',key+':found',{'status':'found','request':gid,'evidence':found})

    def queue_arrivals(self):
        # A path recipe is never discarded merely because its destination is known.
        # FIFO, one primitive child at a time; paths made by old events also enter.
        paths = self.archives['paths']
        while self.visit_cursor < len(paths):
            recipe = paths[self.visit_cursor]['data']['recipe']
            self.visit_cursor += 1
            for action in ('S','I'):
                child = recipe + action
                if child not in self.visit_scheduled and child not in self.paths:
                    self.visit_scheduled.add(child)
                    self.visit_queue.append(child)

    def archive_feedback(self, gid):
        # Structural equality only: display arithmetic does not participate.
        r = self.records[gid-1]['data']; st = tuple(r['state']); recipe = r['recipe']
        peers = [p for p in self.archives['paths'] if p['gid'] != gid and tuple(p['data']['state']) == st]
        if peers:
            self.emit('feedback',canonical(['return',gid]),{'kind':'return','path':gid,'state':list(st),
                'equivalent_paths':[p['gid'] for p in peers]})
        # Revisit a pending slot using newly available path evidence. No new
        # primitive is executed here. An original blocked slot is never edited.
        for key,(request,target,relation) in self.wants.items():
            if relation is None or ('wanted',key+':found') in self.keys: continue
            left,right = relation
            if not recipe.startswith(left) or st != target: continue
            gap = recipe[len(left):]
            if gap not in self.paths: continue
            witness = self.emit('feedback',canonical(['slot_closure',request,gid]),{
                'kind':'slot_closure','path':gid,'state':list(st),'request':request,
                'left_path':self.paths[left],'right_path':self.paths[right],
                'gap_path':self.paths[gap],'gap_recipe':gap,'gap_state':list(self.states[gap])})
            self.emit('wanted',key+':found',{'status':'found','request':request,'evidence':witness})
        # A new relative gap can also unlock an already recorded application.
        for key,(request,target,relation) in self.wants.items():
            if relation is None or ('wanted',key+':found') in self.keys: continue
            left,right = relation; applied = left+recipe
            if applied not in self.paths or self.states[applied] != target: continue
            witness = self.emit('feedback',canonical(['slot_closure',request,self.paths[applied]]),{
                'kind':'slot_closure','path':self.paths[applied],'state':list(target),'request':request,
                'left_path':self.paths[left],'right_path':self.paths[right],
                'gap_path':gid,'gap_recipe':recipe,'gap_state':list(st)})
            self.emit('wanted',key+':found',{'status':'found','request':request,'evidence':witness})

    def explore(self, extent, budget):
        # Each work unit is one counter promotion OR one queued S/I child.
        # Observe and index before the next new primitive; old bulk operations
        # stay available via the legacy run event. FIFO prevents return loops
        # from taking all the exploration budget.
        self.queue_arrivals()
        for turn in range(budget):
            while self.visit_queue and self.visit_queue[0] in self.paths:
                self.visit_queue.popleft()
            units = next(reversed(self.counters), None)
            # Alternate counter opportunities with FIFO branches. Counter uses
            # structural append, and cannot exceed the requested host extent.
            advance = (units is None or len(units)<extent) and (turn % 2 == 0 or not self.visit_queue)
            if advance:
                next_units = '' if units is None else units+'1'
                recipe = next_units.replace('1','S')
                kind = 'counter'
            elif self.visit_queue:
                # Existing paths are valid archive material, but not new walks.
                recipe = self.visit_queue.popleft()
                kind = 'branch'
            else:
                break
            prior = self.paths.get(recipe)
            gid, state = self.walk(recipe)
            if kind=='counter':
                self.counters[state[1]] = self.emit('counter',state[1],{'units':state[1],'path':gid,'recipe':recipe})
                self.split_template()
            self.observe_routes()
            self.archive_feedback(gid)
            self.resolve_wants()
            self.emit('visits',str(len(self.archives['visits'])),{'kind':kind,'path':gid,
                'state':list(state),'recipe':recipe,'previously_walked':prior is not None,
                'counter_frontier':self.counters.get(state[1]) if kind=='counter' else None,
                'pending_branches':len(self.visit_queue)})
            self.queue_arrivals()

    def event(self, command, args):
        validate_event(command,args)
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        if command == 'run':
            extent,budget,depth = args
            self.establish()
            self.count(extent)
            self.expand(budget)
            self.split_template()
            self.group_paths()
            self.divisions()
            self.tangents()
            for left,right in (('SS','I'),('S','II'),('I','III')):
                self.slot(left,right,depth)
        elif command == 'explore':
            self.explore(*args)
        elif command == 'slot':
            self.slot(*args)
        elif command == 'want':
            recipe, = args
            # Build query state in isolation; not an earned discovery. No walk is registered.
            state = ROOT
            for action in recipe:
                state,_,_ = self.primitive(action,state,'query-only:'+recipe)
            self.want(state,label=recipe)
        else:
            raise ValueError('Unknown event')
        self.observe_routes()
        self.resolve_wants()

    def summary(self):
        print('\nZ0 records:',len(self.records),'| events:',len(self.archives['events']))
        for family in FAMILIES:
            if family != 'events':
                print(f'{family:14} {len(self.archives[family]):6}')
        print('Roles:', ', '.join(self.roles))
        for s in self.archives['slots']:
            d=s['data']; print('Slot',display(d['left_state']),'->',display(d['right_state']),d['status'],d['closure'])


def validate_event(command,args):
    if command == 'run':
        if len(args)!=3 or any(type(x) is not int for x in args): raise ValueError('Bad run event')
        if not (4<=args[0]<=16 and 0<=args[1]<=1000 and 0<=args[2]<=8): raise ValueError('Run exceeds phone bounds')
    elif command == 'explore':
        if len(args)!=2 or any(type(x) is not int for x in args) or not (0<=args[0]<=16 and 1<=args[1]<=64): raise ValueError('Use explore [extent 0..16] [budget 1..64]')
    elif command == 'slot':
        if len(args)!=3 or type(args[2]) is not int or not 0<=args[2]<=8: raise ValueError('Bad slot event')
        if any(not isinstance(p,str) or len(p)>100 or set(p)-{'S','I'} for p in args[:2]): raise ValueError('Bad slot recipe')
    elif command == 'want':
        if len(args)!=1 or not isinstance(args[0],str) or len(args[0])>100 or set(args[0])-{'S','I'}: raise ValueError('Bad want recipe')
    else: raise ValueError('Unknown event')


def replay(records):
    """Independent rebuild from root and recorded commands, plus clock/hash validation."""
    fresh = Engine(replay=True)
    prev='GENESIS'; last_session=0; last_mono=0; last_cpu=0
    for expected,record in enumerate(records,1):
        if record['gid']!=expected or record['z0_tick']!=expected: raise ValueError('ID/tick mismatch')
        if record['previous_hash']!=prev: raise ValueError('Broken hash link')
        body={k:v for k,v in record.items() if k!='hash'}
        if digest(body)!=record['hash']: raise ValueError('Record fingerprint mismatch')
        prev=record['hash']; t=record['stamp']
        if any(type(t[k]) is not int or t[k]<0 for k in ('session','wall_ns','monotonic_ns','cpu_ns')): raise ValueError('Bad clocks')
        if t['session']<last_session or t['session']>last_session+1: raise ValueError('Bad session sequence')
        if t['session']==last_session and (t['monotonic_ns']<last_mono or t['cpu_ns']<last_cpu): raise ValueError('Clock reversal within session')
        last_session,last_mono,last_cpu=t['session'],t['monotonic_ns'],t['cpu_ns']
        if record['family']=='events':
            command,args=record['data']['command'],record['data']['args']
            validate_event(command,args)
            fresh.event(command,args)
    actual=[{k:r[k] for k in ('gid','z0_tick','family','key','data')} for r in records]
    if actual!=fresh.records:
        for a,b in zip(actual,fresh.records):
            if a!=b: raise ValueError('Rebuilt record differs at ID '+str(a['gid']))
        raise ValueError('Rebuilt archive length differs')
    return fresh


def load(path):
    with open(path,encoding='utf-8') as f: obj=json.load(f)
    if obj['version']!=VERSION: raise ValueError('Archive version mismatch')
    records=obj['records']
    if obj['count']!=len(records) or obj['head']!=records[-1]['hash']: raise ValueError('Archive manifest mismatch')
    e=replay(records)
    if os.path.exists(path+'.head.json'): verify_checkpoint(records,read_receipt(path+'.head.json'))
    e.records=records
    e.archives={family:[] for family in FAMILIES}
    for r in records: e.archives[r['family']].append(r)
    e.replaying=False
    e.session=records[-1]['stamp']['session']+1
    return e


def checkpoint(records):
    return {'version':VERSION,'count':len(records),'head':records[-1]['hash'],
            'last_stamp':records[-1]['stamp']}


def verify_checkpoint(records, receipt):
    n = receipt['count']
    if receipt['version'] != VERSION or type(n) is not int or not 1 <= n <= len(records):
        raise ValueError('Checkpoint version/count mismatch or archive rollback')
    if records[n-1]['hash'] != receipt['head'] or records[n-1]['stamp'] != receipt['last_stamp']:
        raise ValueError('Checkpoint history mismatch')
    return True


def write_atomic(path, obj):
    with open(path+'.tmp','w',encoding='utf-8') as f:
        json.dump(obj,f,separators=(',',':')); f.flush(); os.fsync(f.fileno())
    os.replace(path+'.tmp',path)


def read_receipt(path):
    with open(path,encoding='utf-8') as f: return json.load(f)


def save(e,path):
    path = os.path.abspath(path)
    lock = path+'.lock'
    try:
        fd = os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError:
        raise ValueError('Archive locked by another writer or interrupted save; inspect lock before manual removal')
    try:
        os.close(fd)
        replay(e.records)
        head_path = path+'.head.json'
        if os.path.exists(head_path):
            receipt = read_receipt(head_path)
            if not os.path.exists(path): raise ValueError('Archive missing but checkpoint exists; recovery required')
            verify_checkpoint(e.records,receipt)
        if os.path.exists(path):
            old_e = load(path)
            if os.path.exists(head_path): verify_checkpoint(old_e.records,receipt)
            verify_checkpoint(e.records,checkpoint(old_e.records))
            if len(old_e.records)==len(e.records):
                write_atomic(head_path,checkpoint(e.records))
                return
            with open(path,'rb') as old,open(path+'.bak.tmp','wb') as backup:
                backup.write(old.read()); backup.flush(); os.fsync(backup.fileno())
            os.replace(path+'.bak.tmp',path+'.bak')
        obj={'version':VERSION,'count':len(e.records),'head':e.records[-1]['hash'],'records':e.records}
        write_atomic(path,obj)
        # Archive first: if interrupted before checkpoint write, the old receipt
        # remains a valid prefix of the new archive. Next save advances it.
        write_atomic(head_path,checkpoint(e.records))
    finally:
        os.unlink(lock)


# --------- v0.3.1 navigation: read-only views of v0.3 records ---------
UI_VERSION = 'EIE Foundation v0.4 (multi-purpose archive)'
# VERSION intentionally stays v0.3 for deterministic legacy-prefix replay.
# New explore events require this engine and are saved in a separate file.


def number_query(text):
    """Host notation only: parse coordinates, not arithmetic expressions."""
    s = ''.join(text.lower().split()).replace('−','-')
    if s in DIRECTIONS:
        return (0,0),s
    if s in ('z','z0','+0','0i'):
        return (0,0),None
    if not s or any(c not in '0123456789+-i' for c in s):
        raise ValueError('Enter a number such as 0, 4, -2, i, -i or 2+3i')
    def integer(t):
        if not t or len(t.lstrip('+-'))>100 or not t.lstrip('+-').isdigit() or t.count('+')+t.count('-')>1:
            raise ValueError('Invalid numeric placement')
        return int(t)
    if 'i' not in s:
        return (integer(s),0),None
    if s.count('i')!=1 or not s.endswith('i'):
        raise ValueError('Use i after its magnitude, e.g. 2+3i')
    t=s[:-1]
    cut=next((k for k,c in enumerate(t) if k and c in '+-'),None)
    real,imag=(0,t) if cut is None else (integer(t[:cut]),t[cut:])
    return (real,1 if imag in ('','+') else -1 if imag=='-' else integer(imag)),None


def coordinates(state):
    # Readout only. No coordinate arithmetic is used to discover a path.
    return len(state[1])-len(state[3]),len(state[2])-len(state[4])


def number_name(xy):
    x,y=xy
    if not y: return str(x)
    imaginary=('' if abs(y)==1 else str(abs(y)))+'i'
    if not x: return ('-' if y<0 else '')+imaginary
    return str(x)+('+' if y>0 else '-')+imaginary


def path_name(recipe):
    return recipe or 'Z0'


def stamp_name(record):
    t=record.get('stamp')
    if not t: return 'replay (no original clock)'
    seconds,ns=divmod(t['wall_ns'],1000000000)
    return time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(seconds))+'.%09dZ'%ns


def navigation(e, text, section='overview'):
    if section=='all':
        return archive_all(e,text)
    xy,orientation=number_query(text)
    title=number_name(xy)+((' ['+orientation+']') if orientation else '')
    def rec(g): return e.records[g-1]
    def path(g): return rec(g)['data']
    def matches(state): return coordinates(state)==xy and (orientation is None or state[0]==orientation)
    def matchpath(g): return matches(path(g)['state'])
    def units(u): return str(len(u))
    def scalar(u): return orientation is None and xy==(len(u),0)
    def value(g): return number_name(coordinates(path(g)['state']))
    def ids(gs): return ', '.join('#'+str(g) for g in gs)
    def lock_matches(g): return matchpath(rec(g)['data']['path'])
    def target_or_operand(target,locks):
        return matchpath(target),any(lock_matches(g) for g in locks)
    def tag(result,operand): return 'result + operand' if result and operand else 'result' if result else 'operand'
    sections={k:[] for k in ('paths','expressions','operands','slots','roles','tangents','divisions','deadlocks','approaches','differences','groups','notation','wanted','primitives','visits','feedback')}
    def put(sec,r,line): sections[sec].append((r['gid'],line))
    found=[r for r in e.archives['paths'] if matches(r['data']['state'])]
    path_ids={r['gid'] for r in found}
    by_direction={d:[] for d in DIRECTIONS}
    compressed={}
    for r in e.archives['compressions']:
        d=r['data']
        if d['path'] in path_ids: compressed.setdefault(d['path'],[]).append(r)
    for r in found:
        by_direction[r['data']['state'][0]].append(r)
    for direction, records in by_direction.items():
        for r in records:
            d=r['data']; variants=compressed.get(r['gid'],[])
            forms='; '.join(v['data']['notation']+' / '+v['data']['literal_score']+' (#'+str(v['gid'])+')' for v in variants)
            put('paths',r,'[%s] %s%s'%(direction,path_name(d['recipe']),(' | '+forms) if forms else ''))
    # Keep each expression archive's ID while grouping duplicate notation.
    expr={}
    used_operator_ids=set()
    def expression(r,op,blocks,target,locks):
        result,operand=target_or_operand(target,locks)
        if not (result or operand): return
        op_id=e.keys.get(('operators',op))
        if op_id is not None: used_operator_ids.add(op_id)
        name=op.join(units(b) for b in blocks)+' = '+value(target)
        key=(name,target)
        entry=expr.setdefault(key,[result,operand,[]]);entry[2].append(r['gid'])
    for r in e.archives['addition_routes']:
        d=r['data'];expression(r,'+',d['blocks'],d['target_path'],d['locks'])
    for r in e.archives['products']:
        d=r['data'];expression(r,'*',[d['block'],d['repeat_units']],d['path'],d['operands'])
    for r in e.archives['expression_slots']:
        d=r['data'];expression(r,d['operator'],[rec(g)['data']['units'] for g in d['locks']],d['target_path'],d['locks'])
    for (name,target),(result,operand,gs) in expr.items():
        line=f'{name} | {tag(result,operand)} | path #{target} | records {ids(gs)}'
        put('expressions' if result else 'operands',rec(gs[0]),line)
    for r in e.archives['repeat_observations']:
        d=r['data'];result=matchpath(d['target_path']);operand=scalar(d['block']) or scalar(d['repeat_units'])
        if result or operand:
            put('expressions' if result else 'operands',r,f"Repeat witness: {units(d['block'])} repeated {units(d['repeat_units'])} times | path #{d['target_path']}"+(' | structural zero case' if d['zero_case'] else ''))
    for r in e.archives['slots']:
        d=r['data']; left=matches(d['left_state']);right=matches(d['right_state'])
        relevant=[c for c in d['closures'] if matches(c['gap_state']) or matchpath(c['path']) or left or right]
        tests=[t for t in d['tested_paths'] if t['gap_path'] in path_ids or t['application_path'] in path_ids]
        if left or right or relevant or tests:
            put('slots',r,f"{display(d['left_state'])} -> {display(d['right_state'])} | {d['status']} | depth {d['search_depth']} | {len(d['closures'])} closures, {len(d['tested_paths'])} tests; {len(tests)} tests touch query (who {r['gid']} for full list)")
            for c in relevant:
                put('slots',r,f"  gap {path_name(c['gap_recipe'])} from Z0 -> {display(c['gap_state'])} (#{c['gap_path']}); applied path #{c['path']}")
    for r in e.archives['orientations']:
        d=r['data']
        if matchpath(d['path']): put('roles',r,f"Oriented zero {d['orientation']} | {path_name(d['recipe'])} | path #{d['path']}")
    for r in e.archives['counter']:
        d=r['data']
        if matchpath(d['path']): put('roles',r,f"Counted operand {units(d['units'])}S | {path_name(d['recipe'])} | path #{d['path']}")
    for r in e.archives['plane']:
        d=r['data']
        if matches(d['state']): put('roles',r,f"Placement {display(d['state'])} | first path #{d['path']}")
    for r in e.archives['tangents']:
        d=r['data']; base=lock_matches(d['main_counter']); result=matches(d['state'])
        if base or result: put('tangents',r,f"{d['branch']}: {path_name(d['recipe'])} -> {display(d['state'])} | path #{d['path']} | {tag(result,base)}")
    for r in e.archives['divisions']:
        d=r['data']; result=matchpath(d['quotient_path']) or matchpath(d['remainder_path']);operand=scalar(d['numerator_units']) or scalar(d['group_units'])
        if result or operand: put('divisions',r,f"{units(d['numerator_units'])} split into groups of {units(d['group_units'])}: quotient {units(d['quotient_units'])}, remainder {units(d['remainder_units'])} | paths #{d['quotient_path']}, #{d['remainder_path']} | {tag(result,operand)}")
    for r in e.archives['deadlocks']:
        d=r['data']
        if scalar(d['numerator_units']) or scalar(d['group_units']): put('deadlocks',r,f"{units(d['numerator_units'])} / {units(d['group_units'])} blocked | {d['rule']}")
    for r in e.archives['approaches']:
        d=r['data']
        if any(scalar(u) for u in [d['numerator_units'],d['target_units'],*d['denominator_units']]):
            put('approaches',r,', '.join(units(d['numerator_units'])+'/'+units(b) for b in d['denominator_units'])+' -> '+units(d['target_units'])+' | finite witness, not a limit proof')
    for r in e.archives['differences']:
        d=r['data']; old=rec(d['previous'])['data'];new=rec(d['next'])['data']
        if matchpath(d['change_path']) or any(matchpath(p['path']) or any(lock_matches(g) for g in p['operands']) for p in (old,new)):
            put('differences',r,f"{units(old['block'])}*{units(old['repeat_units'])} = {value(old['path'])} -> {units(new['block'])}*{units(new['repeat_units'])} = {value(new['path'])} | change {units(d['change_units'])} | products #{d['previous']}, #{d['next']}")
    for r in e.archives['groups']:
        d=r['data']; prev=rec(d['previous_group'])['data']['total_units'] if d['previous_group'] else ''
        if matchpath(d['path']) or scalar(d['part_units']) or scalar(prev): put('groups',r,f"{units(prev)} with part {units(d['part_units'])} -> {units(d['total_units'])} | {path_name(d['expanded_recipe'])} | path #{d['path']}")
    for r in e.archives['splitters']:
        d=r['data']; relevant=orientation is None and xy[1]==0 and str(xy[0]) in d['template']
        if relevant:
            put('notation',r,f"Template {d['template']} -> {d['expanded']} (symbolic, not an arithmetic result)")
            for m in e.archives['mergers']:
                if m['data']['splitter']==r['gid']: put('notation',m,'Merge notation: '+m['data']['symbols'])
    for r in e.archives['mergers']:
        d=r['data']
        if orientation is None and xy[1]==0 and d['symbols']==str(xy[0]) and not any(g==r['gid'] for g,_ in sections['notation']): put('notation',r,'Exact notation match: '+d['symbols']+' (not proof of a numeric placement)')
    for r in e.archives['wanted']:
        d=r['data']; req=rec(d['request'])['data'] if d['status']=='found' else d
        if matches(req['target']): put('wanted',r,f"{d['status']} | {req['label']}"+(f" | evidence #{d['evidence']}" if d['status']=='found' else ''))
    for r in e.archives['primitives']:
        d=r['data']
        if matches(d['before']) or matches(d['after']): put('primitives',r,f"{d['action']} {display(d['before'])} -> {display(d['after'])} | {d['purpose']}")
    for family in ('visits','feedback'):
        for r in e.archives[family]:
            d=r['data']
            if matches(d['state']) or ('gap_state' in d and matches(d['gap_state'])):
                put(family,r,f"{d['kind']} | path #{d['path']} | {display(d['state'])}")
    related={g for sec,rows in sections.items() if sec!='primitives' for g,_ in rows}|path_ids
    for r in e.archives['roles']:
        d=r['data']
        if d['evidence'] in related or any(rec(g)['data']['role']==r['gid'] for g in used_operator_ids):
            put('roles',r,f"{d['name']} | witness #{d['evidence']} | {d['recognition_rule']}")
    role_ids={g for g,_ in sections['roles']}
    for r in e.archives['operators']:
        d=r['data']
        if d['role'] in role_ids: put('roles',r,f"Operator {d['symbol']} earned | role #{d['role']} | witness #{d['witness']}")
    if section=='summary': selected=[]
    elif section=='overview': selected=[k for k in sections if k!='primitives']
    elif section in sections: selected=[section]
    else: raise ValueError('Unknown section. Type a number followed by summary, paths, expressions, operands, slots, roles, tangents, divisions, deadlocks, approaches, differences, groups, notation, wanted primitives, visits or feedback.')
    print('\n=== '+title+' | DISCOVERY ARCHIVE ===')
    print(f'{len(found)} recorded S/I paths | '+', '.join(d+': '+str(len(v)) for d,v in by_direction.items()))
    if found: print('First arrival: #'+str(found[0]['gid'])+' | '+path_name(found[0]['data']['recipe'])+' | '+stamp_name(found[0]))
    else: print('No recorded arrival at this placement. Related notation or requests are not proof of arrival.')
    print('Sections: '+', '.join(k+' '+str(len(v)) for k,v in sections.items() if v))
    if selected and not any(sections[k] for k in selected): print('No matching records in requested section.')
    for name in selected:
        rows=sections[name]
        if not rows: continue
        print('\n'+name.upper()+' ('+str(len(rows))+')')
        for gid,line in rows: print(f'  #{gid} {line}')
    if section=='overview': print('\nRaw execution records: '+str(len(sections['primitives']))+'; type '+text+' all for the full, unabridged archive.')
    print('Use who ID for original timestamps, evidence and full record. Lookup does not run discovery.')


# Explicit reference fields for archive navigation. Never treat arbitrary
# integers (counts, clock values) as global IDs. Reference traversal is optional.
REF_FIELDS = {'parent','execution','path','placement','counter','target_path','operator_record',
              'locked_paths','locks','operands','observation','addition_route','operator','witness',
              'role','evidence','splitter','main_counter','quotient_path','remainder_path',
              'division_records','previous','next','change_path','previous_group','left','right',
              'gap_origin_path','gap_path','application_path','source','request','equivalent_paths',
              'left_path','right_path','counter_frontier'}
STATE_FIELDS = {'state','before','after','left_state','right_state','gap_state','gap_initial','target'}
UNIT_FIELDS = {'units','block','repeat_units','result_units','numerator_units','group_units',
               'quotient_units','remainder_units','target_units','denominator_units','change_units',
               'part_units','total_units','blocks','groups','coordinate_units'}

def references(record):
    def scan(obj):
        if isinstance(obj,dict):
            for k,v in obj.items():
                if k in REF_FIELDS:
                    if type(v) is int: yield v
                    elif isinstance(v,list):
                        for x in v:
                            if type(x) is int: yield x
                if isinstance(v,(dict,list)): yield from scan(v)
        elif isinstance(obj,list):
            for v in obj:
                if isinstance(v,(dict,list)): yield from scan(v)
    return set(scan(record['data']))

class ArchiveIndex:
    """Read-only lookup of explicit coordinates, operands and typed links."""
    def __init__(self,e):
        self.e=e
        self.records={r['gid']:r for r in e.records}
        self.refs={g:references(r) for g,r in self.records.items()}
        self.reverse={}
        for g,rs in self.refs.items():
            for ref in rs: self.reverse.setdefault(ref,set()).add(g)

    def direct(self,text):
        xy,orientation=number_query(text)
        def state_match(v):
            return isinstance(v,(list,tuple)) and len(v)==5 and v[0] in DIRECTIONS and coordinates(v)==xy and (orientation is None or v[0]==orientation)
        def unit_match(v):
            return isinstance(v,str) and (not v or set(v)<={'1','S'}) and xy==(len(v),0) and orientation in (None,'0+')
        def scan(d):
            if isinstance(d,dict):
                for k,v in d.items():
                    if k in STATE_FIELDS and state_match(v): return True
                    # coordinate_units is a vector, not a scalar operand.
                    if k in UNIT_FIELDS-{'coordinate_units'}:
                        if unit_match(v) or isinstance(v,list) and any(unit_match(x) for x in v): return True
                    if isinstance(v,(dict,list)) and scan(v): return True
            elif isinstance(d,list):
                return any(scan(v) for v in d if isinstance(v,(dict,list)))
            return False
        # For oriented zero, scalar counts refer only to the positive orientation.
        matches={g for g,r in self.records.items() if scan(r['data'])}
        for r in self.e.archives['splitters']:
            if orientation is None and xy[1]==0 and str(xy[0]) in r['data']['template']:
                matches.add(r['gid'])
        for r in self.e.archives['mergers']:
            if orientation is None and xy[1]==0 and r['data']['symbols']==str(xy[0]): matches.add(r['gid'])
        for r in self.e.archives['groups']:
            d=r['data']; prior=d['previous_group']
            if unit_match(self.records[prior]['data']['total_units'] if prior else ''): matches.add(r['gid'])
        # One-hop incoming typed links, plus role/operator and slot associations.
        # Do not recursively follow arbitrary related numbers: that would make
        # every number match every record through the counter's shared root.
        associated=set(matches)
        for g in matches: associated.update(self.reverse.get(g,()))
        # Expression, slot, role and notation families carry additional typed
        # links. Two limited passes cover role->operator and witness->expression.
        allowed={'roles','operators','expression_slots','addition_routes','products','repeat_observations','mergers','wanted','feedback','visits'}
        for _ in range(2):
            associated.update(h for g in tuple(associated) for h in self.reverse.get(g,()) if self.records[h]['family'] in allowed)
        # Include direct evidence metadata without recursively pulling in the
        # entire universe through shared root paths. Full ancestry: debug trace.
        metadata={'roles','operators','counter','orientations','splitters','mergers','path_index','compressions'}
        associated.update(h for g in tuple(associated) for h in self.refs[g] if h in self.records and self.records[h]['family'] in metadata)
        event=None
        for g,r in self.records.items():
            if r['family']=='events': event=g
            elif g in associated and event is not None: associated.add(event)
        return matches,associated

    def trace(self,gid):
        if gid not in self.records: raise ValueError('Unknown global ID')
        todo=[gid]; seen=set()
        while todo:
            g=todo.pop()
            if g in seen or g not in self.records: continue
            seen.add(g); todo.extend(self.refs[g]-seen)
        return sorted(seen)


def archive_all(e,text):
    index=ArchiveIndex(e); direct,associated=index.direct(text)
    print('\n=== '+text+' | ALL ARCHIVE RECORDS (UNABRIDGED) ===')
    print(f'{len(direct)} explicit matches; {len(associated-direct)} typed linked records; {len(associated)} total.')
    print('Includes full raw data, IDs, clocks and hashes. Links are not all mathematical results.')
    for family in FAMILIES:
        rows=[r for r in e.archives[family] if r['gid'] in associated]
        if not rows: continue
        print('\n'+family.upper()+' ('+str(len(rows))+')')
        for r in rows:
            print('#'+str(r['gid'])+(' [direct]' if r['gid'] in direct else ' [linked]'))
            print(json.dumps(r,ensure_ascii=False,indent=2))
    if not associated: print('No matching records. Use want NUMBER to register a request.')
    print('END ALL | '+str(len(associated))+' full records | no discovery executed.')


def debug_lookup(e,parts):
    if not parts or parts[0]=='help':
        print('DEBUG (read only): debug stats | debug number NUMBER | debug family FAMILY | debug record ID | debug trace ID | debug links ID | debug frontier | debug visits | debug feedback | debug check')
        return
    cmd=parts[0].lower(); args=parts[1:]
    if cmd=='stats' and not args:
        for family in FAMILIES: print(f'{family:22} {len(e.archives[family]):8}')
        print('Checkpoint:',json.dumps(checkpoint(e.records)))
    elif cmd=='number' and len(args)==1:
        index=ArchiveIndex(e);direct,related=index.direct(args[0]); print('Direct IDs:',sorted(direct));print('Linked IDs:',sorted(related-direct))
        for family in FAMILIES:
            ids=[r['gid'] for r in e.archives[family] if r['gid'] in related]
            if ids: print(f'{family}: {len(ids)} | IDs {ids}')
    elif cmd in ('family','visits','feedback'):
        family=args[0] if cmd=='family' and len(args)==1 else cmd if cmd!='family' and not args else None
        if family not in e.archives: raise ValueError('Use debug family FAMILY; debug stats lists families')
        for r in e.archives[family]: print(json.dumps(r,indent=2,ensure_ascii=False))
    elif cmd in ('record','trace','links') and len(args)==1:
        g=int(args[0].lstrip('#')); index=ArchiveIndex(e)
        if g not in index.records: raise ValueError('Unknown global ID')
        if cmd=='links': print('Evidence IDs:',sorted(index.refs[g])); print('Referenced by:',sorted(index.reverse.get(g,())))
        else:
            ids=[g] if cmd=='record' else index.trace(g)
            for x in ids: print(json.dumps(index.records[x],indent=2,ensure_ascii=False))
            print('Records:',len(ids))
    elif cmd=='frontier' and not args:
        print('Legacy BFS queue:',len(e.frontier),'| placement queue:',len(e.visit_queue),'| paths awaiting enqueue:',len(e.archives['paths'])-e.visit_cursor)
        print('Next queued placement recipes (first 20):',list(e.visit_queue)[:20]);print('Next legacy recipes:',list(e.frontier)[:20])
    elif cmd=='check' and not args:
        replay(e.records);print('PASS: deterministic replay (isolated); active archive unchanged')
    else: raise ValueError('Invalid debug command; type debug help')

def help_text():
    print('''
NUMBER LOOKUP (read only)
  0, 4, -2, i, 2+3i     readable recorded routes and associations
  0 all / 4 all        ALL matching raw records; no output cap
  debug help           technical lookup and provenance commands
  0+, i0, -0, -i0       one exact oriented zero
  4 summary / 4 paths / 4 expressions / 4 operands
  0 slots / 0 roles / 0 tangents / 0 divisions / 0 deadlocks
  0 approaches / 0 differences / 0 groups / 0 notation
  0 wanted / 0 primitives / 0 visits / 0 feedback   individual sections
  who ID                 full original record and timestamps
  show FAMILY            raw archive records (advanced)
  routes RECIPE          lookup existing recipe's numeric placement
  slot                   list slot relationships
  want                   list wanted requests and resolutions
  status                 compact archive summary
  help                   this guide
DISCOVERY (writes new records)
  run / explore [extent budget]  placement-driven exploration; e.g. run 6 16
  run EXTENT BUDGET DEPTH       legacy batch exploration (old syntax)
      e.g. run 4 64 7 fills legacy division/group/slot libraries
  slot LEFT RIGHT [depth]    S/I recipes, Z = empty; e.g. slot SS I
  want NUMBER or RECIPE     record an explicit request if not found
INTEGRITY
  replay | save | receipt | verify-receipt PATH | quit
''')


def want_recipe(text):
    s=text.upper()
    if s=='Z': return ''
    if s and not set(s)-{'S','I'}: return s
    xy,orientation=number_query(text)
    x,y=xy
    if abs(x)+abs(y)>96: raise ValueError('Wanted recipe exceeds the 100-action phone limit')
    recipe=''; direction='0+'
    for n,pos,neg in ((x,'0+','-0'),(y,'i0','-i0')):
        if n:
            target=pos if n>0 else neg
            while direction!=target: recipe+='I';direction=NEXT[direction]
            recipe+='S'*abs(n)
    if orientation:
        while direction!=orientation: recipe+='I';direction=NEXT[direction]
    if len(recipe)>100: raise ValueError('Wanted recipe exceeds the 100-action phone limit')
    return recipe


def compact_status(e):
    print(f"\n{len(e.records):,} Z0 records | {len(e.archives['events'])} events | {len(e.paths):,} S/I paths")
    print(f"{len(e.archives['plane'])} oriented placements | {len(e.archives['roles'])} roles | {len(e.archives['expression_slots'])} expression slots | {len(e.archives['products'])} products")
    print('Type a number for a readable lookup, NUMBER all for every raw record, or debug help.')


def main():
    path=ARCHIVE
    if '--archive' in sys.argv:
        path=sys.argv[sys.argv.index('--archive')+1]
    if not os.path.exists(path) and path==ARCHIVE and os.path.exists(LEGACY_ARCHIVE):
        if os.path.exists(path+'.head.json'): raise ValueError('New archive missing; checkpoint retained')
        e=load(LEGACY_ARCHIVE); save(e,path)
        print('Imported verified v0.3 history into separate v0.4 archive; original untouched.')
    else:
        e=load(path) if os.path.exists(path) else Engine()
    if not os.path.exists(path) and os.path.exists(path+'.head.json'): raise ValueError('Archive missing; checkpoint retained')
    print(UI_VERSION,'| archive:',path)
    if not e.archives['events']:
        e.event('explore',[4,16]); save(e,path)
    compact_status(e)
    if '--once' in sys.argv: return
    while True:
        try:
            parts=input('EIE> ').strip().split()
            if not parts: continue
            cmd=parts[0].lower()
            if cmd in ('quit','exit'): return
            if cmd in ('help','?'): help_text(); continue
            if cmd=='status': compact_status(e); continue
            if cmd=='debug': debug_lookup(e,parts[1:]); continue
            if cmd=='replay': replay(e.records); print('PASS: full deterministic rebuild and hash/clock checks'); continue
            if cmd=='save': save(e,path); print('Saved'); continue
            if cmd=='receipt': print(json.dumps(checkpoint(e.records),indent=2)); continue
            if cmd=='verify-receipt':
                if len(parts)<2: raise ValueError('Use verify-receipt PATH')
                verify_checkpoint(e.records,read_receipt(' '.join(parts[1:]))); print('PASS: checkpoint matches archive prefix'); continue
            if cmd=='show':
                if len(parts)==1: print('Families:',', '.join(FAMILIES)); continue
                if parts[1] not in e.archives: raise ValueError('Unknown archive family; type show for list')
                for record in e.archives[parts[1]]: print(json.dumps(record,ensure_ascii=False))
                continue
            if cmd=='who':
                if len(parts)!=2: raise ValueError('Use who ID')
                gid=int(parts[1].lstrip('#'))
                if not 1<=gid<=len(e.records): raise ValueError('Unknown global ID')
                print(json.dumps(e.records[gid-1],indent=2)); continue
            if cmd in ('run','explore'):
                args=[int(x) for x in parts[1:]]
                if cmd=='run' and len(args)==3: pass # preserve legacy batch command
                else:
                    cmd='explore'; args=args or [min(16,max(4,len(e.counters))),16]
                    if len(args)==1: args.append(16)
            elif cmd=='slot':
                if len(parts)==1:
                    for r in e.archives['slots']:
                        d=r['data'];print(f"#{r['gid']} {display(d['left_state'])} -> {display(d['right_state'])} | {d['status']} | {len(d['closures'])} closures")
                    print('Use who ID for all tests; or type a number followed by slots. To explore: slot SS I 7.');continue
                if len(parts) not in (3,4): raise ValueError('Use slot LEFT RIGHT [depth], e.g. slot SS I 7; Z = empty')
                args=[x.upper().replace('Z','') for x in parts[1:3]]+[int(parts[3]) if len(parts)>3 else 7]
            elif cmd=='routes':
                if len(parts)!=2: raise ValueError('Use routes RECIPE, e.g. routes SSSS; or type a number directly')
                recipe=parts[1].upper().replace('Z','')
                if recipe not in e.paths: print('Path not yet discovered'); continue
                navigation(e,number_name(coordinates(e.states[recipe]))); continue
            elif cmd=='want':
                if len(parts)==1:
                    for r in e.archives['wanted']:
                        d=r['data']; print(f"#{r['gid']} {d['status']} | "+(display(d['target'])+' | '+d['label'] if d['status']=='requested' else 'request #'+str(d['request'])+' -> evidence #'+str(d['evidence'])))
                    if not e.archives['wanted']: print('No wanted requests recorded.')
                    print('To register a request, type want NUMBER or want RECIPE.');continue
                if len(parts)!=2: raise ValueError('Use want NUMBER or want RECIPE')
                try: xy,orientation=number_query(parts[1])
                except ValueError: xy=None;orientation=None
                if xy is not None and any(coordinates(st)==xy and (orientation is None or st[0]==orientation) for st in e.states.values()):
                    navigation(e,parts[1],'summary'); print('Already discovered; no new request needed.');continue
                args=[want_recipe(parts[1])]
                if args[0] in e.paths:
                    st=e.states[args[0]]
                    navigation(e,number_name(coordinates(st)),'summary'); print('Recipe already discovered; no new request needed.');continue
                print('Registering oriented recipe '+path_name(args[0])+' (not a discovered path).')
            else:
                if len(parts)>2: raise ValueError('Use NUMBER [section] or help')
                navigation(e,parts[0],parts[1].lower() if len(parts)==2 else 'overview');continue
            validate_event(cmd,args)
            before=len(e.records)
            try:
                e.event(cmd,args); save(e,path)
            except Exception:
                e=load(path)
                raise
            print(f'{len(e.records)-before} new Z0 records saved.')
            compact_status(e)
        except (ValueError,KeyError,IndexError) as ex: print('ERROR:',ex)
        except (EOFError,KeyboardInterrupt): print('\nExiting; last completed saved event retained.'); return

if __name__=='__main__':
    main()
