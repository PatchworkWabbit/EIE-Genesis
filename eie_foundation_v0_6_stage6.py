#!/usr/bin/env python3
"""EIE foundation v0.6 stage 6 — separate experimental rebuild of Luke's rules.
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
    if selected and not any(sections[k] for k in selected): print('No matching legacy records in requested section.' if getattr(e,'ordered_ready',False) else 'No matching records in requested section.')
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
        self.semantic_reverse={}
        for g,rs in self.refs.items():
            for ref in rs: self.reverse.setdefault(ref,set()).add(g)
            # The universal Z0 gate is provenance, not a mathematical operand.
            # Retain it in debug trace but do not flood unrelated results into 0 all.
            data=self.records[g]['data']; semantic=references({'data':{k:v for k,v in data.items() if k!='zero_slot'}})
            for ref in semantic:self.semantic_reverse.setdefault(ref,set()).add(g)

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
        for g in matches: associated.update(self.semantic_reverse.get(g,()))
        # Expression, slot, role and notation families carry additional typed
        # links. Two limited passes cover role->operator and witness->expression.
        allowed={'roles','operators','expression_slots','addition_routes','products','repeat_observations','mergers','wanted','feedback','visits'}
        for _ in range(2):
            associated.update(h for g in tuple(associated) for h in self.semantic_reverse.get(g,()) if self.records[h]['family'] in allowed)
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


# --- v0.5: one ordered discovery scheduler; legacy events remain replayable ---
# The host manages finite work slices, IDs, queues and notation. Numerical
# placements are only made by the inherited structural S/I kernel.
LegacyEngine = Engine
legacy_validate = validate_event
legacy_navigation = navigation
legacy_debug = debug_lookup
legacy_help = help_text
LEGACY_V4 = ARCHIVE
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_5_archive.json')
UI_VERSION = 'EIE Foundation v0.5 (ordered discovery)'
FAMILIES += ('operands_all','relations','cycles','work')
REF_FIELDS.update(('operand_paths','turn_evidence','factor_paths','addition_witness','product_witness','opposite_path','root_gap','result_path','prior_path','cycle_paths','source_paths','operand_records','gap_witness','split_witness','remainder_path','approach_target','gap_path','zero_slot','turn_witness'))
STATE_FIELDS.update(('operand_state','result_state'))

class Engine(LegacyEngine):
    def __init__(self, replay=False, session=1):
        super().__init__(replay,session)
        self.ordered_ready=False
        self.ordered_units=''
        self.ordered_spine=''
        self.ordered_turn=''
        self.ordered_stage='spine'
        self.ordered_lane='cycle'
        self.ordered_observed=0
        self.ordered_compress_cursor=0
        self.operand_by_units={}
        self.operand_by_state={}
        self.operand_recipes=[]
        self.rays={}
        self.pair_shell=0
        self.pair_offset=0
        self.active_pair=None
        self.completed_pairs={}
        self.pending_splits={}
        self.pending_additions=[]
        self.relation_products={}
        self.add_witnesses={}
        self.subtraction_waiting={}
        self.subtraction_role_waiting=[]
        self.seen_by_state={}
        self.ordered_groups={}
        self.ordered_approach=[]

    def record_relation(self, kind, key, paths, result, **details):
        # Every mathematical operand and result points at an actual root path.
        data={'kind':kind,'operand_paths':list(paths), 'result_path':result, **details}
        if kind in ('addition','subtraction','multiplication','division','slot'):
            data['zero_slot']=self.paths['']
        if result is not None:
            data['result_state']=list(self.records[result-1]['data']['state'])
            data['result_recipe']=self.records[result-1]['data']['recipe']
        return self.emit('relations',canonical([kind,key]),data)

    def _compress_one(self, recipe):
        path=self.paths[recipe]; st=self.states[recipe]
        self.emit('path_index',recipe,{'path':path,'recipe':recipe,'state':list(st),
            'placement':self.keys['plane',canonical(list(st))],'coordinate_units':list(st[1:])})
        runs=[]
        for action in recipe:
            if runs and runs[-1][0]==action: runs[-1][1]+='1'
            else: runs.append([action,'1'])
        tokens=[]
        for action,units in runs:
            counter=self.counters.get(units)
            tokens.append({'action':action,'units':units,'counter':counter,
                'expanded':units.replace('1',action),'notation':str(len(units))+action if counter is not None else units.replace('1',action)})
        self.emit('compressions',canonical([path,[t['counter'] for t in tokens]]),{'path':path,'tokens':tokens,
            'expanded_recipe':recipe,'state':list(st),'notation':' '.join(t['notation'] for t in tokens) or 'Z0',
            'literal_score':(''.join('1'+a for a in recipe)+('0I' if 'I' not in recipe else '')) if recipe else '0S0I'})

    def _observe_arrival(self, recipe):
        path=self.paths[recipe]; state=self.states[recipe]; units=unit_counts(state)
        self._compress_one(recipe)
        # Each oriented placement is a distinct operand candidate. Keep one
        # canonical coordinate witness only for matching numeric opposites.
        self.emit('operands_all',canonical(list(state)),{'state':list(state),'path':path})
        if state not in self.operand_by_state:
            self.operand_by_state[state]=recipe
            self.operand_recipes.append(recipe)
        if units not in self.operand_by_units:
            self.operand_by_units[units]=recipe
            for ar in self.subtraction_waiting.pop(units,[]):self._consider_subtraction(ar)
        # Branches and cancellation observations are explicit records.
        if recipe:
            parent=self.paths[recipe[:-1]]
            if recipe.endswith('I') or (recipe.endswith('S') and 'I' in recipe):
                self.record_relation('tangent',recipe,[parent],path,expanded_recipe=recipe)
            if self.records[path-1]['data']['cancelled']:
                self.record_relation('cancellation',recipe,[parent],path,expanded_recipe=recipe,
                                     execution=self.records[path-1]['data']['execution'])
        # Detect roots of all four rays from actual ordered I/S paths only.
        prefix=recipe[:len(recipe)-len(recipe.lstrip('I'))]
        tail=recipe[len(prefix):]
        changed=False
        if prefix in ('','I','II','III') and not set(tail)-{'S'}:
            d=self.states[prefix][0]; count=tail.replace('S','1')
            if (d,count) not in self.rays:
                self.rays[d,count]=recipe; changed=True
        # Keep every equivalent arrival without rescanning every earlier path.
        peers=self.seen_by_state.setdefault(state,[])
        if peers:self.emit('feedback',canonical(['return',path]),{'kind':'return','path':path,'state':list(state),'equivalent_paths':list(peers)})
        peers.append(path)
        if self.wants:self.archive_feedback(path)
        self.resolve_wants()
        self._observe_splits(recipe)
        self._observe_subtractions()
        if changed:
            self._observe_rays()

    def _observe_splits(self,recipe):
        # Every prefix/suffix split is considered. The relative displacement
        # starts at oriented zero; a missing root witness waits for later arrivals.
        for cut in range(1,len(recipe)):
            left=recipe[:cut]; suffix=recipe[cut:]
            heading=self.states[left][0]
            turns,evidence=self._turn_chain('0+',heading)
            root=turns+suffix
            if root in self.paths:
                self._observed_addition(left,root,recipe,evidence)
            else:
                self.pending_splits.setdefault(root,[]).append((left,recipe,evidence))
        for left,target,evidence in self.pending_splits.pop(recipe,[]):
            self._observed_addition(left,recipe,target,evidence)
        if 'add' in self.roles and self.pending_additions:
            pending=self.pending_additions;self.pending_additions=[]
            for left,right,target,evidence in pending:self._observed_addition(left,right,target,evidence)

    def _observed_addition(self,left,right,target,evidence):
        if 'add' not in self.roles:
            self.pending_additions.append((left,right,target,evidence));return
        lp,rp,tp=self.paths[left],self.paths[right],self.paths[target]
        ar=self.record_relation('addition',['path_split',lp,rp,tp],[lp,rp],tp,
            operator_record=self.operator('+','add'),root_gap=rp,turn_evidence=evidence,
            expanded_recipe=target,method='observed prefix and independently rooted directional suffix')
        self.add_witnesses[lp,rp,tp]=ar
        self._consider_subtraction(ar)

    def _next_pair(self):
        # Lazy diagonal enumeration: all ordered pairs, O(1) queue storage.
        if self.pair_shell>=len(self.operand_recipes):return None
        n=self.pair_shell;k=self.pair_offset
        if k<n: a,b=k,n
        elif k<n+n:a,b=n,k-n
        else:a=b=n
        if k==n+n:self.pair_shell+=1;self.pair_offset=0
        else:self.pair_offset+=1
        return self.operand_recipes[a],self.operand_recipes[b]

    def pending_pairs(self):
        return len(self.operand_recipes)**2-self.pair_shell**2-self.pair_offset

    def _drain_arrivals(self):
        paths=self.archives['paths']
        while self.ordered_observed<len(paths):
            recipe=paths[self.ordered_observed]['data']['recipe'];self.ordered_observed+=1
            self._observe_arrival(recipe)
        self.queue_arrivals()

    def _turn_chain(self, start, end):
        # Read the ordered zero turn cycle; no modulo/sign multiplication table.
        direction=start; recipe=''; witnesses=[]
        while direction!=end:
            witnesses.append(self.keys['orientations',direction]);direction=NEXT[direction];recipe+='I'
        witnesses.append(self.keys['orientations',direction])
        return recipe,witnesses

    def _compose_directions(self, a,b):
        turns,evidence=self._turn_chain('0+',b)
        direction=a
        for action in turns:
            evidence.append(self.keys['orientations',direction]);direction=NEXT[direction]
        evidence.append(self.keys['orientations',direction])
        return direction,evidence

    def _observe_rays(self):
        # Factor existing ray paths by consuming identical structural blocks.
        # Rotation of a repeated block by a multiplier's orientation is a
        # supplied background interpretation, not independently invented algebra.
        # No new S/I execution is allowed in this observer.
        if 'add' in self.roles: self.operator('+','add')
        if 'subtract' in self.roles: self.operator('-','subtract')
        rays=self.rays
        for (direction,units),recipe in tuple(rays.items()):
            target=self.paths[recipe]
            if units and (direction,units[:-1]) in rays and (direction,'1') in rays:
                prior=self.paths[rays[direction,units[:-1]]];one=self.paths[rays[direction,'1']]
                gid=self.record_relation('difference',[direction,units],[prior,one],target,prior_path=prior,expanded_recipe=recipe)
                if 'difference' not in self.roles:self.role('difference',gid,'Observed neighboring ray arrivals differ by one S unit')
            if units and 'add' in self.roles:
                for (d,block),br in tuple(rays.items()):
                    if d!=direction or not units.startswith(block):continue
                    other=units[len(block):]
                    if (d,other) not in rays:continue
                    ap,bp=self.paths[br],self.paths[rays[d,other]]
                    ar=self.record_relation('addition',[ap,bp,target],[ap,bp],target,operator_record=self.operator('+','add'),expanded_recipe=recipe,method='observed ray partition')
                    if block and other:
                        self.record_relation('group',[ap,bp,target],[ap,bp],target,addition_witness=ar,expanded_recipe=recipe)
                        if 'group' not in self.roles:self.role('group',ar,'Two nonempty observed blocks form one recorded ray')
            if not units:continue
            # Positive counts from the same observed ray; all direction pairs
            # are considered only if both factor placements already exist.
            for (d,block),br in tuple(rays.items()):
                if d!=direction or not block:continue
                tail=units; count=''; partitions=[]
                while tail.startswith(block):
                    tail=tail[len(block):];count+='1';partitions.append(block)
                if tail or ('0+',count) not in rays:continue
                if 'add' not in self.roles:continue
                witness=self.record_relation('repeat',[direction,block,count],[self.paths[br]]*len(partitions),target,
                    expanded_recipe=recipe,blocks=partitions,operator_record=self.operator('+','add'))
                if count.startswith('11') and 'multiply' not in self.roles:
                    self.role('multiply',witness,'Identical observed directional S blocks partition an already reached ray')
                if 'multiply' not in self.roles:continue
                op=self.operator('*','multiply')
                for a in DIRECTIONS:
                    if (a,block) not in rays:continue
                    for b in DIRECTIONS:
                        if (b,count) not in rays:continue
                        combined,turns=self._compose_directions(a,b)
                        if combined!=direction:continue
                        ap,bp=self.paths[rays[a,block]],self.paths[rays[b,count]]
                        p=self.record_relation('multiplication',[ap,bp,target],[ap,bp],target,operator_record=op,
                            addition_witness=witness,turn_evidence=turns,expanded_recipe=recipe,
                            method='observed repeated blocks + learned turn composition')
                        self.relation_products[ap,bp]=p
        # Empty repetition is a supplied structural case, not a new numeric walk.
        if 'multiply' in self.roles:
            op=self.operator('*','multiply')
            for (a,block),ar in tuple(rays.items()):
                for b in DIRECTIONS:
                    if (b,'') not in rays:continue
                    direction,turns=self._compose_directions(a,b)
                    if (direction,'') not in rays:continue
                    zero=self.paths[rays[direction,'']];ap,bp=self.paths[ar],self.paths[rays[b,'']]
                    for x,y,order in ((ap,bp,(a,b)),(bp,ap,(b,a))):
                        _,ordered_turns=self._compose_directions(*order)
                        p=self.record_relation('multiplication',[x,y,zero],[x,y],zero,operator_record=op,
                            turn_evidence=ordered_turns,expanded_recipe=rays[direction,''],method='structural empty repetition')
                        self.relation_products[x,y]=p
        # Exact inverse routes are earned from an existing product; the empty
        # denominator remains a deadlock. No quotient generator is called.
        for (ap,bp),product in tuple(self.relation_products.items()):
            target=self.records[product-1]['data']['result_path']
            for divisor,quotient in ((ap,bp),(bp,ap)):
                divisor_state=self.records[divisor-1]['data']['state']
                if not any(divisor_state[1:]):
                    self.record_relation('deadlock',['division',target,divisor],[target,divisor],None,
                        product_witness=product,rule='A zero divisor cannot identify a unique inverse')
                    continue
                split=self.record_relation('inverse_split',[product,divisor,quotient],[target,divisor],quotient,
                    product_witness=product,method='reverse an already observed product')
                pd=self.records[product-1]['data']; repeat=pd.get('addition_witness')
                if 'divide' not in self.roles and repeat is not None and len(self.records[repeat-1]['data']['blocks'])>=2:
                    self.role('divide',split,'An observed repeated nonempty block partition has an exact inverse split')
                if 'divide' in self.roles:
                    self.record_relation('division',[target,divisor,quotient],[target,divisor],quotient,
                        product_witness=product,split_witness=split,operator_record=self.operator('/','divide'))
        # Non-exact splits of observed oriented rays by positive group counts.
        # Consume units structurally; both quotient and remainder need observed rays.
        for (direction,units),recipe in tuple(rays.items()):
            if not units:continue
            for (d,size),divisor in tuple(rays.items()):
                if d!='0+' or not size:continue
                tail=units;count=''
                while tail.startswith(size): tail=tail[len(size):];count+='1'
                if not tail or (direction,count) not in rays or (direction,tail) not in rays:continue
                target=self.paths[recipe];dp=self.paths[divisor];q=self.paths[rays[direction,count]];rem=self.paths[rays[direction,tail]]
                rid=self.record_relation('remainder',[target,dp],[target,dp],q,remainder_path=rem,method='structural split; signed directional remainder, not fractional placement')
                if 'remainder' not in self.roles:self.role('remainder',rid,'A structural split leaves unmatched units')
        # Finite approach witnesses from the original positive unit and observed denominators.
        den=[u for (d,u) in rays if d=='0+' and u]
        den.sort(key=len)
        if len(den)>=3 and all(b==a+'1' for a,b in zip(den,den[1:])):
            paths=[self.paths[rays['0+',u]] for u in den]
            rid=self.record_relation('approach',den,paths,None,approach_target=self.paths[''],finite_witness=True,
                rule='1/n candidates with increasing observed denominator; not proof of an infinite limit or a fractional coordinate')
            if 'limit_candidate' not in self.roles:self.role('limit_candidate',rid,'Finite ordered denominator sequence')
        self.split_template()

    def _one_path(self, recipe):
        # At most one actual primitive between archive observation passes.
        if recipe not in self.paths:
            prefix=''
            for action in recipe:
                prefix+=action
                if prefix not in self.paths:
                    self.walk(prefix);break
        self._drain_arrivals()
        return recipe in self.paths

    def _init_ordered(self):
        if self.ordered_ready:return
        self.ordered_ready=True
        cycle_path=self.paths['IIII']
        self.emit('compressions',canonical(['turn-cycle',cycle_path]),{'path':cycle_path,'tokens':[{'action':'I','units':'1111','counter':None,'turn_witness':cycle_path,'expanded':'IIII','notation':'4I'}],
            'expanded_recipe':'IIII','state':list(ROOT),'notation':'4I 0S','literal_score':'1I1I1I1I0S'})
        self._drain_arrivals()
        self.emit('work','ordered-genesis',{'kind':'scheduler','rule':'ordered spine, ray, then fair root branches and operand slots; no numerical target'})

    def _cycle_tick(self):
        pure=self.ordered_units.replace('1','S');spine=self.ordered_spine
        # The physical backbone continues from the prior fourth I, then S.
        # Root-ray recipes are independently explored as reusable operands.
        recipe=spine+self.ordered_turn if self.ordered_stage=='spine' else self.ordered_turn+pure
        if not self._one_path(recipe):return
        if self.ordered_stage=='spine':
            if self.ordered_turn=='IIII':
                self.emit('cycles',self.ordered_units,{'units':self.ordered_units,
                    'cycle_paths':[self.paths[spine+t] for t in ('','I','II','III','IIII')],
                    'source_paths':[self.paths[t+pure] for t in ('','I','II','III')],
                    'state':list(self.states[recipe]),'expanded_recipe':recipe})
                self.ordered_units+='1';self.ordered_spine=recipe+'S';self.ordered_turn='';self.ordered_stage='spine';self.ordered_lane='branch';return
            self.ordered_stage='ray'
        else:
            if not self.ordered_turn and self.ordered_units not in self.counters:
                p=self.paths[pure]
                self.counters[self.ordered_units]=self.emit('counter',self.ordered_units,{'units':self.ordered_units,'path':p,'recipe':pure})
                for r in tuple(self.paths):self._compress_one(r)
                self.split_template()
            self.emit('work',canonical(['orientation',self.ordered_units,self.ordered_turn]),{'kind':'orientation_visit','path':self.paths[recipe],
                'source_paths':[self.paths[spine+self.ordered_turn],self.paths[recipe]],'state':list(self.states[recipe])})
            self.ordered_turn+='I';self.ordered_stage='spine';self.ordered_lane='branch'

    def _branch_tick(self):
        while self.visit_queue and self.visit_queue[0] in self.paths:self.visit_queue.popleft()
        if self.visit_queue:
            recipe=self.visit_queue[0]
            if self._one_path(recipe):self.visit_queue.popleft()
        self.ordered_lane='pair'

    def _pair_tick(self):
        # Reuse all emerged coordinate operands in both orders; the gap itself
        # is explored independently at Z0 before being applied to the left.
        if self.active_pair is None:
            pair=self._next_pair()
            if pair is not None:
                left,right=pair
                alignment,turns=self._turn_chain(self.states[left][0],'0+')
                self.active_pair=(left,right,alignment+right,turns)
        if self.active_pair is not None:
            left,right,gap,turns=self.active_pair
            if self._one_path(gap) and self._one_path(left+gap):
                lp,rp,tp=self.paths[left],self.paths[right],self.paths[left+gap]
                self.completed_pairs[lp,rp]=(tp,self.paths[gap],turns,left+gap)
                slot=self.record_relation('slot',[lp,rp,tp],[lp,rp],tp,root_gap=self.paths[gap],expanded_recipe=left+gap)
                if 'slot_relation' not in self.roles:self.role('slot_relation',slot,'Independently rooted slot recipe applied to an existing operand')
                self.active_pair=None
        if 'add' in self.roles:
            for (lp,rp),(tp,gap,turns,recipe) in self.completed_pairs.items():
                if (lp,rp,tp) in self.add_witnesses:continue
                ar=self.record_relation('addition',['pair',lp,rp,tp],[lp,rp],tp,operator_record=self.operator('+','add'),
                    root_gap=gap,turn_evidence=turns,expanded_recipe=recipe,method='open operand concatenation, heading aligned to operand')
                self.add_witnesses[lp,rp,tp]=ar
                self._consider_subtraction(ar)
        self._observe_subtractions()
        self.ordered_lane='cycle'

    def _consider_subtraction(self,ar):
        if 'subtract' not in self.roles:
            self.subtraction_role_waiting.append(ar);return
        data=self.records[ar-1]['data'];lp,rp=data['operand_paths'];target=data['result_path']
        state=self.records[rp-1]['data']['state'];bank=dict(zip(DIRECTIONS,state[1:]));opposite=tuple(bank[OPPOSITE[d]] for d in DIRECTIONS)
        r=self.operand_by_units.get(opposite)
        if r is None:
            self.subtraction_waiting.setdefault(opposite,[]).append(ar);return
        rr=self.paths[r]
        self.record_relation('subtraction',[lp,rr,target,ar],[lp,rr],target,operator_record=self.operator('-','subtract'),
            opposite_path=rp,addition_witness=ar,expanded_recipe=self.records[target-1]['data']['recipe'],
            method='observed addition of the opposing directional operand')

    def _observe_subtractions(self):
        if 'subtract' not in self.roles:return
        pending=self.subtraction_role_waiting;self.subtraction_role_waiting=[]
        for ar in pending:self._consider_subtraction(ar)

    def ordered(self,budget):
        self._init_ordered()
        for _ in range(budget):
            if self.ordered_lane=='cycle':self._cycle_tick()
            elif self.ordered_lane=='branch':self._branch_tick()
            else:self._pair_tick()
        self.resolve_wants()

    def event(self,command,args):
        if command!='ordered':
            super().event(command,args)
            if self.ordered_ready:self._drain_arrivals()
            return
        validate_event(command,args)
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.ordered(*args)


def validate_event(command,args):
    if command=='ordered':
        if len(args)!=1 or type(args[0]) is not int or not 1<=args[0]<=256:
            raise ValueError('Use run [work budget 1..256]; no counter target')
    else:legacy_validate(command,args)


def navigation(e,text,section='overview'):
    # Keep the v0.4 read-only navigation, add direct readable oriented relations.
    if section=='all':return archive_all(e,text)
    legacy_navigation(e,text,section)
    if section not in ('overview','summary','expressions','operands','slots','divisions','deadlocks','tangents','approaches','groups','differences','roles'):return
    xy,orientation=number_query(text)
    def matches(g):
        if g is None:return False
        s=e.records[g-1]['data']['state'];return coordinates(s)==xy and (orientation is None or s[0]==orientation)
    def val(g):
        if g is None:return 'blocked'
        return number_name(coordinates(e.records[g-1]['data']['state']))
    symbols={'addition':'+','subtraction':'-','multiplication':'*','division':'/'}
    groups={'slots':{'slot'},'divisions':{'division','remainder','inverse_split'},'deadlocks':{'deadlock'},'tangents':{'tangent'},'approaches':{'approach'},'groups':{'group'},'differences':{'difference'}}
    rows=[]
    for r in e.archives['relations']:
        d=r['data'];kind=d['kind'];result=matches(d['result_path']);operand=any(matches(g) for g in d['operand_paths'])
        if not (result or operand or matches(d.get('remainder_path')) or matches(d.get('approach_target'))):continue
        if section=='expressions' and (not result or kind not in symbols):continue
        if section=='operands' and not operand:continue
        if section in groups and kind not in groups[section]:continue
        if section=='roles' and kind not in symbols:continue
        names=[val(g) for g in d['operand_paths']]
        expr=(' '+symbols[kind]+' ').join(names) if kind in symbols else ', '.join(names)
        rows.append((r['gid'],kind,expr,('toward '+val(d['approach_target'])+' (not reached)' if kind=='approach' else val(d['result_path'])),d.get('expanded_recipe',d.get('result_recipe',''))))
    print('Ordered discovery relations:',len(rows))
    if section!='summary':
        for gid,kind,expr,result,recipe in rows:print(f'  #{gid} {kind}: {expr} -> {result}'+(f' | {recipe or "Z0"}' if recipe else ''))


def debug_lookup(e,parts):
    if parts and parts[0] in ('ordered','queue'):
        print('Counter phase:',len(e.ordered_units),'S | turn:',e.ordered_turn or '0I','| stage:',e.ordered_stage,'| lane:',e.ordered_lane)
        print('Completed cycles:',len(e.archives['cycles']),'| pending root branches:',len(e.visit_queue),'| pending ordered operand pairs:',e.pending_pairs())
        print('Active pair:',e.active_pair);return
    legacy_debug(e,parts)
    if not parts or parts[0]=='help':print('debug ordered / debug queue | debug family relations | debug family cycles')


def help_text():
    print('DISCOVERY: run [budget 1..256] (default 64); work slice, NOT a target.\n'
          'Number lookups: 0, 0 all, -2, i, 4 expressions, 4 operands, 0 slots, 0 divisions.\n'
          'debug ordered | debug help | debug family relations | debug family cycles\n'
          'who ID | show FAMILY | want NUMBER | slot LEFT RIGHT [depth] (manual investigation)\n'
          'status | replay | receipt | verify-receipt PATH | save | quit. Legacy events replay, not default exploration.')


def compact_status(e):
    counts={}
    for r in e.archives['relations']:
        kind=r['data']['kind'];counts[kind]=counts.get(kind,0)+1
    print(f"\n{len(e.records):,} Z0 records | {len(e.paths):,} S/I paths | {len(e.archives['cycles'])} completed ordered cycles")
    print(f"{len(e.archives['plane'])} oriented placements | {len(e.roles)} roles | {len(e.archives['relations'])} ordered relations")
    print('New relation records: '+', '.join(k+' '+str(counts.get(k,0)) for k in ('addition','subtraction','multiplication','division','slot','deadlock','group','difference','approach','tangent')))
    if e.archives['products'] or e.archives['divisions']:print(f"Legacy products {len(e.archives['products'])} | legacy divisions {len(e.archives['divisions'])} (preserved)")
    print('Operators:', ' '.join(r['data']['symbol'] for r in e.archives['operators']) or '(none yet)')
    print('Type a number, NUMBER all, debug ordered, or run [work budget].')


# v0.6 stage 1: independent, read-only Z0 reconstruction and recovery preview.
# No historical metadata is fabricated; no source or archive is rewritten.
UI_VERSION = 'EIE Foundation v0.6-stage1 (Z0 reconstruction)'

def structural_record(record):
    return {k:record[k] for k in ('gid','z0_tick','family','key','data')}

def zero_out(e, gid):
    """Resolve a record's typed evidence graph into independently checked root paths."""
    index=ArchiveIndex(e)
    ancestry=index.trace(gid)
    paths=[]
    for ref in ancestry:
        record=index.records[ref]
        if record['family']!='paths': continue
        d=record['data']; state=ROOT
        for action in d['recipe']:
            if action=='I': state=I(state)
            elif action=='S': state=S(state)[0]
            else: raise ValueError('Invalid path action')
        if list(state)!=d['state']: raise ValueError('Path fails reconstruction: '+str(ref))
        paths.append({'gid':ref,'recipe':d['recipe'],'state':list(state),'stamp':record.get('stamp')})
    return {'record':index.records[gid], 'evidence_ids':ancestry, 'verified_paths':paths,
            'scope':'Read-only path verification; not new discovery or a proof of every relation.'}

def recover_preview(obj):
    """Rebuild structural records from surviving complete event log, even if storage order changes.
    This is diagnostic only; recovered structural data is not an authentic historical record.
    """
    if obj['version']!=VERSION: raise ValueError('Archive version mismatch')
    count=obj['count']; survivors={}
    if type(count) is not int or count<1: raise ValueError('Invalid manifest count')
    for record in obj['records']:
        g=record['gid']
        if type(g) is not int or not 1<=g<=count or g in survivors: raise ValueError('Invalid or duplicate ID')
        if record['z0_tick']!=g or digest({k:v for k,v in record.items() if k!='hash'})!=record['hash']:
            raise ValueError('Surviving record fingerprint mismatch at '+str(g))
        survivors[g]=record
    events=sorted((r for r in survivors.values() if r['family']=='events'),key=lambda r:r['gid'])
    fresh=Engine(replay=True)
    for n,event in enumerate(events):
        if event['key']!=str(n): raise ValueError('Event missing: cannot safely reconstruct')
        d=event['data']; fresh.event(d['command'],d['args'])
    if len(fresh.records)!=count: raise ValueError('Rebuilt count differs: event history or manifest incomplete')
    for g,r in survivors.items():
        if structural_record(r)!=fresh.records[g-1]: raise ValueError('Rebuilt content differs at '+str(g))
        if g==1 and r['previous_hash']!='GENESIS': raise ValueError('Invalid genesis link')
        if g-1 in survivors and r['previous_hash']!=survivors[g-1]['hash']: raise ValueError('Broken surviving link')
        if g==count and r['hash']!=obj['head']: raise ValueError('Manifest head mismatch')
    missing=[r for r in fresh.records if r['gid'] not in survivors]
    return {'status':'structural reconstruction only' if missing else 'no missing structural records',
            'expected_count':count,'surviving_count':len(survivors),'missing_count':len(missing),
            'missing_structural_records':missing,
            'warning':'Missing original stamps and hashes cannot be recovered by event replay. No source files modified; do not use this report as an original archive.'}


# --- v0.6 stage 2: active Z0 associations, with historical replay preserved ---
# No numeric solver, added primitive, or target equation. A slot is an identity
# rooted at Z0, not a zero-valued operand. The archive records every association.
Stage1Engine = Engine
stage1_validate = validate_event
STAGE1_ARCHIVE = ARCHIVE
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage2_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage2 (active Z0 slots)'
FAMILIES += ('zero_slots','zero_bindings','zero_releases','zero_returns','zero_applications')
REF_FIELDS.update(('zero_origin','slot_record','binding_record','source_record',
                   'anchor_paths','candidate_path','relation_witness','returned_paths','return_record'))

class Engine(Stage1Engine):
    def __init__(self, replay=False, session=1):
        super().__init__(replay,session)
        self.zero_enabled=False
        self.zero_cursor=0
        self.zero_active={}
        self.zero_candidates={}
        self.zero_witnessed=set()
        self.zero_return_queue=deque()
        self.zero_return_seen=set()
        self.zero_apply_active=None
        self.zero_apply_turn=False

    def _existing(self,gid):
        if type(gid) is not int or not 1<=gid<=len(self.records):
            raise ValueError('Unknown source or slot ID')
        return self.records[gid-1]

    def _open_zero(self,key,**details):
        return self.emit('zero_slots',key,{'zero_origin':self.paths[''],
                         'initial_association':None,**details})

    def _associate(self,slot,source,**details):
        if self._existing(slot)['family']!='zero_slots':raise ValueError('Not a Z0 slot')
        self._existing(source)
        if slot in self.zero_active:raise ValueError('Z0 slot already associated; release first')
        gid=self.emit('zero_bindings',str(len(self.archives['zero_bindings'])),
                      {'slot_record':slot,'source_record':source,**details})
        self.zero_active[slot]=gid
        return gid

    def _release_zero(self,slot):
        if slot not in self.zero_active:raise ValueError('Z0 slot is not associated')
        gid=self.zero_active.pop(slot)
        return self.emit('zero_releases',str(gid),{'slot_record':slot,'binding_record':gid,
                         'association':None,'zero_origin':self.paths['']})

    def _manual_bind(self,slot,source):
        d=self._existing(slot)
        if d['family']!='zero_slots' or d['data']['mode']!='general':
            raise ValueError('Manual binding requires an open general Z0 slot')
        record=self._existing(source)
        expected=d['data']['accept_family']
        if expected!='*' and expected!=record['family']:raise ValueError('Incompatible association family')
        if slot in self.zero_active:raise ValueError('Release current association first')
        # Stage 1 independent path replay; purely read-only, never registers new
        # S/I discoveries. Full event replay validates the archive itself.
        out=zero_out(self,source)
        paths=[p['gid'] for p in out['verified_paths']]
        binding=self._associate(slot,source,association_family=record['family'],returned_paths=paths,
                                verification='referenced root paths replayed; relation not independently solved')
        self._return_zero(slot,binding,source,paths,'typed record return')
        return binding

    def _zero_relation(self,record):
        d=record['data']; kind=d['kind']
        # Only completed, witnessed relationships can bind a mathematical hole.
        # Deadlocks and finite approaches remain unresolved, not false answers.
        if d['result_path'] is None:return
        fields=list(d['operand_paths'])+[d['result_path']]
        labels=['operand:'+str(i) for i in range(len(d['operand_paths']))]+['result']
        if d.get('remainder_path') is not None:
            fields.append(d['remainder_path']);labels.append('remainder')
        states=[self._existing(p)['data']['state'] for p in fields]
        # Match exact oriented placements, not just their displayed magnitude.
        # The unknown is masked before opening; alternative root recipes are
        # retained as distinct witnesses, not collapsed into a single answer.
        for hole in range(len(fields)):
            anchors=[None if i==hole else s for i,s in enumerate(states)]
            key=canonical(['relation',kind,labels,hole,anchors])
            slot=self._open_zero(key,mode='relation',relation_kind=kind,positions=labels,
                                 unresolved_position=labels[hole],anchor_states=anchors)
            pair=(slot,record['gid'])
            if pair in self.zero_witnessed:continue
            self.zero_witnessed.add(pair)
            path=fields[hole]
            binding=self._associate(slot,path,association_family='paths',candidate_path=path,
                      candidate_state=states[hole],relation_witness=record['gid'],
                      anchor_paths=[p for i,p in enumerate(fields) if i!=hole],
                      verification='existing completed relation witness; no equation solver')
            self._return_zero(slot,binding,path,[path],'witnessed mathematical association',relation_witness=record['gid'])
            candidates=self.zero_candidates.setdefault(slot,set())
            candidates.add(tuple(states[hole]))
            if len({state[1:] for state in candidates})>1:
                self.role('variable',binding,'One unresolved Z0 position received distinct witnessed numerical unit banks with identical known oriented anchors')
            self._release_zero(slot)

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        ret=self.emit('zero_returns',str(binding),{'slot_record':slot,'binding_record':binding,
                      'source_record':source,'returned_paths':paths,'mode':mode,**details})
        for path in paths:
            if path not in self.zero_return_seen:
                self.zero_return_seen.add(path)
                self.zero_return_queue.append((path,ret,0))
        return ret

    def _reuse_tick(self):
        # Returned root recipes (including noncanonical routes) re-enter the
        # structural operand explorer. Each gets a persistent counterpart cursor.
        # No known result is supplied; an independently rooted gap is explored.
        if not self.ordered_ready:return False
        if self.zero_apply_active is None:
            for _ in range(len(self.zero_return_queue)):
                path,ret,cursor=self.zero_return_queue.popleft()
                if cursor>=len(self.operand_recipes):
                    self.zero_return_queue.append((path,ret,cursor));continue
                left=self._existing(path)['data']['recipe']; right=self.operand_recipes[cursor]
                self.zero_return_queue.append((path,ret,cursor+1))
                alignment,turns=self._turn_chain(self.states[left][0],'0+')
                gap=alignment+right
                # A genuine unassociated result slot exists before the walk.
                slot=self._open_zero(canonical(['application',path,self.paths[right]]),mode='application',
                        relation_kind='slot',positions=['operand:0','operand:1','result'],
                        unresolved_position='result',anchor_paths=[path,self.paths[right]],
                        anchor_states=[list(self.states[left]),list(self.states[right]),None],return_record=ret)
                self.zero_apply_active=(left,right,gap,turns,slot,ret)
                break
        if self.zero_apply_active is None:return False
        left,right,gap,turns,slot,ret=self.zero_apply_active
        if not self._one_path(gap):return True
        if not self._one_path(left+gap):return True
        lp,rp,tp=self.paths[left],self.paths[right],self.paths[left+gap]
        relation=self.record_relation('slot',[lp,rp,tp],[lp,rp],tp,root_gap=self.paths[gap],expanded_recipe=left+gap)
        if 'slot_relation' not in self.roles:self.role('slot_relation',relation,'Independently rooted slot recipe applied to an existing operand')
        if 'add' in self.roles:
            key=(lp,rp,tp)
            if key not in self.add_witnesses:
                ar=self.record_relation('addition',['zero-return',lp,rp,tp],[lp,rp],tp,operator_record=self.operator('+','add'),
                        root_gap=self.paths[gap],turn_evidence=turns,expanded_recipe=left+gap,return_record=ret,
                        method='returned Z0 recipe applied through independent root gap')
                self.add_witnesses[key]=ar;self._consider_subtraction(ar)
        binding=self._associate(slot,tp,association_family='paths',candidate_path=tp,
                 candidate_state=list(self.states[left+gap]),relation_witness=relation,
                 anchor_paths=[lp,rp],verification='structural gap application through S/I')
        self.emit('zero_applications',str(slot),{'slot_record':slot,'return_record':ret,'binding_record':binding,
                  'operand_paths':[lp,rp],'result_path':tp,'root_gap':self.paths[gap],'relation_witness':relation})
        self._return_zero(slot,binding,tp,[tp],'application result',relation_witness=relation)
        self._release_zero(slot);self.zero_apply_active=None
        return True

    def zero_work(self,budget):
        # Alternate observed-hole enumeration and real returned-recipe work.
        # Separate persistent cursors; no numerical target and no dropped pairs.
        relations=self.archives['relations']
        for _ in range(budget):
            did=False
            if self.zero_apply_turn:did=self._reuse_tick()
            if not did and self.zero_cursor<len(relations):
                self._zero_relation(relations[self.zero_cursor]);self.zero_cursor+=1;did=True
            if not did and not self.zero_apply_turn:did=self._reuse_tick()
            self.zero_apply_turn=not self.zero_apply_turn
            if not did:break

    def event(self,command,args):
        validate_event(command,args)
        if command not in ('zero-enable','zero-work','zero-open','zero-bind','zero-release','zero-reuse'):
            super().event(command,args)
            if self.zero_enabled and command=='ordered':self.zero_work(args[0])
            return
        if command=='zero-enable':
            if self.zero_enabled:raise ValueError('Z0 stage 2 already enabled')
        elif not self.zero_enabled:raise ValueError('Enable active Z0 first')
        # Validate manual requests before recording an event.
        if command=='zero-bind':
            slot,source=args; d=self._existing(slot); r=self._existing(source)
            if d['family']!='zero_slots' or d['data']['mode']!='general' or slot in self.zero_active:
                raise ValueError('Requires an unassociated general Z0 slot')
            if d['data']['accept_family'] not in ('*',r['family']):raise ValueError('Incompatible association family')
        if command=='zero-release' and args[0] not in self.zero_active:raise ValueError('Slot not associated')
        if command=='zero-reuse':self._existing(args[0])
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        if command=='zero-enable':self.zero_enabled=True
        elif command=='zero-work':self.zero_work(args[0])
        elif command=='zero-open':
            self._open_zero(canonical(['general',len(self.archives['zero_slots'])]),mode='general',accept_family=args[0])
        elif command=='zero-bind':self._manual_bind(*args)
        elif command=='zero-release':self._release_zero(args[0])
        elif command=='zero-reuse':
            slot=self._open_zero(canonical(['general',len(self.archives['zero_slots'])]),mode='general',accept_family='*')
            self._manual_bind(slot,args[0]);self._release_zero(slot)


def validate_event(command,args):
    if command=='zero-enable':
        if args:raise ValueError('Use zero-enable')
    elif command=='zero-work':
        if len(args)!=1 or type(args[0]) is not int or not 1<=args[0]<=256:raise ValueError('Use zero-work 1..256')
    elif command=='zero-open':
        if len(args)!=1 or args[0] not in ('*',*FAMILIES):raise ValueError('Use zero-open [family or *]')
    elif command in ('zero-bind','zero-release','zero-reuse'):
        if len(args)!=(2 if command=='zero-bind' else 1) or any(type(x) is not int or x<1 for x in args):raise ValueError('Expected positive archive IDs')
    else:stage1_validate(command,args)


def zero_status(e):
    print('Active Z0:',e.zero_enabled,'| slots:',len(e.archives['zero_slots']),
          '| bindings:',len(e.archives['zero_bindings']),'| currently associated:',len(e.zero_active),
          '| relation backlog:',len(e.archives['relations'])-e.zero_cursor,
          '| returned recipes:',len(e.zero_return_seen),'| completed applications:',len(e.archives['zero_applications']))
    print('zero-open [family] | zero-bind SLOT ID | zero-release SLOT | zero-reuse ID | zero-work [budget] | zero-status')


# --- Stage 3: directional ZN identities; clock views derived from evidence ---
Stage2Engine = Engine
stage2_validate = validate_event
STAGE2_ARCHIVE = ARCHIVE
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage3_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage3 (directional ZN lineage)'
FAMILIES += ('zn',)
REF_FIELDS.update(('origin_plane','origin_path','parent_zn'))

class Engine(Stage2Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.zn_enabled=False

    def _plane_for_state(self,state):
        return self.keys[('plane',canonical(list(state)))]

    def _origin_plane(self,gid):
        r=self._existing(gid)
        if r['family']=='plane':return gid
        if r['family']=='paths':return self._plane_for_state(r['data']['state'])
        if r['family']=='zn':return r['data']['origin_plane']
        raise ValueError('Origin must be an earned path, plane or ZN identity')

    def _open_zero(self,key,**details):
        if not self.zn_enabled:return super()._open_zero(key,**details)
        # One contextual identity per distinct anchor mask, rather than a
        # separate Z0 object plus an identity record. No candidate supplies origin.
        old=self.keys.get(('zero_slots',key))
        if old is not None:return old
        origin=details.pop('origin_plane',None)
        if origin is None:
            anchor=next((s for s in details.get('anchor_states',[]) if s is not None),ROOT)
            origin=self._plane_for_state(anchor)
        return self.emit('zn',key,{'origin_plane':origin,'zero_origin':self.paths[''],**details})

    def _slot_descriptor(self,slot):
        r=self._existing(slot)
        if r['family']=='zero_slots':return r['data']
        if self.zn_enabled and r['family']=='zn':return r['data']
        if self.zn_enabled and r['family']=='plane':return {'mode':'general','accept_family':'*'}
        raise ValueError('Not an available ZN identity')

    def _associate(self,slot,source,**details):
        if not self.zn_enabled:return super()._associate(slot,source,**details)
        self._slot_descriptor(slot);self._existing(source)
        if slot in self.zero_active:raise ValueError('Identity already associated; release first')
        gid=self.emit('zero_bindings',str(len(self.archives['zero_bindings'])),
                      {'slot_record':slot,'source_record':source,**details})
        self.zero_active[slot]=gid
        return gid

    def _validate_binding(self,slot,source):
        d=self._slot_descriptor(slot);r=self._existing(source)
        if d['mode']!='general' or slot in self.zero_active:raise ValueError('Requires unassociated general ZN')
        if d['accept_family'] not in ('*',r['family']):raise ValueError('Incompatible association family')

    def _manual_bind(self,slot,source):
        if not self.zn_enabled:return super()._manual_bind(slot,source)
        self._validate_binding(slot,source);r=self._existing(source)
        out=zero_out(self,source);paths=[p['gid'] for p in out['verified_paths']]
        b=self._associate(slot,source,association_family=r['family'],returned_paths=paths,
                         verification='referenced root paths replayed; relation not independently solved')
        self._return_zero(slot,b,source,paths,'typed record return')
        return b

    def event(self,command,args):
        validate_event(command,args)
        if command=='zn-enable':
            if self.zn_enabled or not self.zero_enabled:raise ValueError('Enable Stage 2 first; ZN only once')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.zn_enabled=True;return
        if not self.zn_enabled:
            if command=='zn-open':raise ValueError('Enable ZN first')
            return super().event(command,args)
        if command not in ('zn-open','zero-open','zero-bind','zero-reuse'):
            return super().event(command,args)
        if command=='zn-open':origin=self._origin_plane(args[0]);family=args[1]
        elif command=='zero-open':origin=self._plane_for_state(ROOT);family=args[0]
        elif command=='zero-bind':self._validate_binding(*args)
        else:self._existing(args[0]);origin=self._plane_for_state(ROOT);family='*'
        tick=len(self.archives['events'])
        self.emit('events',str(tick),{'command':command,'args':args})
        if command=='zero-bind':self._manual_bind(*args);return
        # Reuse the natural plane identity when free, otherwise use an
        # independent descendant. Explicit open always creates a descendant.
        if command=='zero-reuse' and origin not in self.zero_active:slot=origin
        else:
            parent={'parent_zn':args[0]} if command=='zn-open' and self._existing(args[0])['family']=='zn' else {}
            slot=self._open_zero(canonical(['general-event',tick]),mode='general',accept_family=family,origin_plane=origin,**parent)
        if command=='zero-reuse':self._manual_bind(slot,args[0]);self._release_zero(slot)


def validate_event(command,args):
    if command=='zn-enable':
        if args:raise ValueError('Use zn-enable')
    elif command=='zn-open':
        if len(args)!=2 or type(args[0]) is not int or args[0]<1 or args[1] not in ('*',*FAMILIES):
            raise ValueError('Use zn-open ORIGIN_ID [family or *]')
    else:stage2_validate(command,args)


def zn_sheet(e,gid):
    """Read-only character sheet: no duplicated stored clock or coordinate fields."""
    r=e._existing(gid);d=r['data'];kind=r['family']
    if kind=='paths':return zn_sheet(e,e._origin_plane(gid))
    if kind=='plane':origin=gid;parent=e.paths[''];mode='general'
    elif kind=='zn':origin=d['origin_plane'];parent=d.get('parent_zn',origin);mode=d['mode']
    elif kind=='zero_slots':
        anchor=next((s for s in d.get('anchor_states',[]) if s is not None),ROOT)
        origin=e._plane_for_state(anchor);parent=e.paths[''];mode=d['mode']
    else:raise ValueError('Use a path, plane, ZN or legacy slot ID')
    o=e._existing(origin);st=o['data']['state'];recipe=e._existing(o['data']['path'])['data']['recipe']
    bindings=[b for b in e.archives['zero_bindings'] if b['data']['slot_record']==gid]
    releases=[b for b in e.archives['zero_releases'] if b['data']['slot_record']==gid]
    returns=[b for b in e.archives['zero_returns'] if b['data']['slot_record']==gid]
    apps=[a for a in e.archives['zero_applications'] if a['data']['slot_record']==gid]
    # Only actual S/I applications count as transformations. A newly recorded
    # path after opening is a narrower discovery witness, not mathematical novelty.
    discoveries=[a for a in apps if a['data']['result_path']>gid]
    active=e.zero_active.get(gid);b=e._existing(active) if active else None
    def last(rows):return rows[-1]['z0_tick'] if rows else None
    latest=max([r,*bindings,*releases,*returns,*apps],key=lambda x:x['gid'])
    src=e._existing(b['data']['source_record']) if b else None
    current_state=(src['data'].get('state') if src else None)
    return {'identity':('Z0' if kind=='plane' and st==list(ROOT) else 'Z0/'+number_name(coordinates(st))+'/'+st[0]+'/P'+str(origin)+('' if kind=='plane' else '/N'+str(gid))),
            'gid':gid,'parent_identity_record':parent,'origin_plane':origin,'origin_state':st,
            'origin_coordinates':list(coordinates(st)),'primitive_ancestry':recipe,'mode':mode,
            'association':None if not b else {'binding':active,'source':src['gid'],'family':src['family'],'state':current_state},
            'association_coordinates':None if current_state is None else list(coordinates(current_state)),
            'clocks':{'genesis':r['z0_tick'],'association':last(bindings),'transformation':last(apps),
                      'discovery':last(discoveries),'physical':{'birth':r.get('stamp'),'latest_activity':latest.get('stamp')}},
            'last_release':last(releases),'binding_history':[b['gid'] for b in bindings],
            'return_history':[a['gid'] for a in returns],'application_history':[a['gid'] for a in apps],
            'capability_scope':'Association, release, typed return; S/I path reuse supported. Full operational role reuse not yet implemented.',
            'clock_scope':'Logical clocks are archive ticks; discovery means new recorded path after context opening, not a novel mathematical value.'}


def zn_status(e):
    print('ZN:',e.zn_enabled,'| natural oriented identities:',len(e.archives['plane']),
          '| contextual descendants:',len(e.archives['zn']),'| historical slots:',len(e.archives['zero_slots']))
    print('zn ID (character sheet) | zn-open PATH_OR_PLANE_ID [family] | zero-bind ID SOURCE | zero-release ID')


# --- Stage 4: reciprocal witnesses and Z0 repair lane (metadata only) ---
import sqlite3
import itertools

STAGE3_ARCHIVE=ARCHIVE
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage4_archive.json')
UI_VERSION='EIE Foundation v0.6-stage4 (reciprocal memory and repair)'
stage3_save=save
stage3_zn_sheet=zn_sheet

def stamped_id(r):
    return {'gid':r['gid'],'family':r['family'],'key':r['key'],'birth_stamp':r['stamp'],'hash':r['hash']}

def witness_db(path,kind,create=False):
    name=path+'.'+kind+'.sqlite'
    if not create and not os.path.exists(name):return None
    db=sqlite3.connect(name)
    if create:
        db.executescript('''CREATE TABLE IF NOT EXISTS witness(gid INTEGER PRIMARY KEY,payload TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS imprint(owner INTEGER, event INTEGER, peer INTEGER, snapshot TEXT NOT NULL, PRIMARY KEY(owner,event,peer));
        CREATE INDEX IF NOT EXISTS imprint_event ON imprint(event);
        CREATE INDEX IF NOT EXISTS imprint_peer ON imprint(peer);
        CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL);''')
    return db

def witness_sync(e,path):
    # Entire raw records in independent stores; identity links carry copies of full stamps.
    # No logical discovery events added: original replay stays byte-compatible.
    planes={canonical(r['data']['state']):r['gid'] for r in e.archives['plane']}
    for kind in ('characters','discoveries'):
        db=witness_db(path,kind,True)
        try:
            with db:
                for r in e.records:
                    g=r['gid']; payload=canonical(r)
                    old=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone()
                    if old and old[0]!=payload:raise ValueError('Witness history conflict at #'+str(g))
                    if old:continue
                    db.execute('INSERT INTO witness VALUES(?,?)',(g,payload))
                    refs={x for x in references(r) if 0<x<g}
                    owners={g,*refs}
                    # Recognition records also imprint the participants of their direct evidence.
                    if r['family']=='roles':
                        for ref in refs:owners.update(x for x in references(e.records[ref-1]) if 0<x<g)
                    # Event args are not general references: decode only ID-taking commands.
                    if r['family']=='events':
                        d=r['data']; cmd=d['command']; args=d['args']
                        if cmd in ('zero-bind','zero-release','zero-reuse','zn-open','role-apply'):
                            owners.update(x for x in args if type(x) is int and 0<x<g)
                        owners.add(1)
                    for x in tuple(owners):
                        p=e.records[x-1]
                        if p['family']=='paths':
                            plane=planes.get(canonical(p['data']['state']))
                            if plane is not None and plane<=g:owners.add(plane)
                    # Future plane creation itself links the earlier path, not retroactive time.
                    # Star links avoid quadratic participant pairs. Each owner's sheet contains
                    # the event's own stamped ID plus each direct participating identity.
                    peers=sorted(owners)
                    if kind=='characters':
                        for owner in peers:
                            for peer in (g,owner) if owner!=g else peers:
                                db.execute('INSERT OR IGNORE INTO imprint VALUES(?,?,?,?)',(owner,g,peer,canonical(stamped_id(e.records[peer-1]))))
                    else:
                        for peer in peers:
                            db.execute('INSERT OR IGNORE INTO imprint VALUES(?,?,?,?)',(g,g,peer,canonical(stamped_id(e.records[peer-1]))))
                db.execute('INSERT OR REPLACE INTO metadata VALUES(?,?)',('receipt',canonical(checkpoint(e.records))))
        finally:db.close()

def save(e,path):
    stage3_save(e,path)
    witness_sync(e,path)

def historical_sheet(e,path,gid,character=False):
    r=e._existing(gid)
    base=stage3_zn_sheet(e,gid) if character else {'record':r,'identity':stamped_id(r)}
    owner=base['gid'] if character else gid
    base['stamped_identity']=stamped_id(e._existing(owner))
    db=witness_db(path,'characters' if character else 'discoveries')
    rows=[]
    if db:
        try:
            for event,peer,snapshot in db.execute('SELECT event,peer,snapshot FROM imprint WHERE owner=? ORDER BY event,peer',(owner,)):
                rows.append({'interaction_id':event,'peer_id':peer,'imprint':json.loads(snapshot)})
            if character:
                by_event={}
                for row in rows:by_event.setdefault(row['interaction_id'],set()).add(row['peer_id'])
                for event,present in sorted(by_event.items()):
                    for peer,snapshot in db.execute('SELECT peer,snapshot FROM imprint WHERE owner=? AND event=? ORDER BY peer',(event,event)):
                        if peer not in present:rows.append({'interaction_id':event,'peer_id':peer,'imprint':json.loads(snapshot)})
                rows.sort(key=lambda row:(row['interaction_id'],row['peer_id']))
        finally:db.close()
    base['historical_imprints']=rows
    first={}
    for row in rows:
        g=row['interaction_id']
        if 1<=g<=len(e.records):
            w=e.records[g-1]; d=w['data']; label=w['family']+':'+str(d.get('name',d.get('kind','')))
            first.setdefault(label,stamped_id(w))
    base['first_witnessed_discoveries']=first
    rp=path+'.restorations.json'
    base['restoration_history']=[x for x in read_receipt(rp) if x['gid']==owner] if os.path.exists(rp) else []
    return base

def first_discoveries(e):
    out={}
    for r in e.records:
        d=r['data']; family=r['family']
        if family in ('roles','relations','events'):
            name=d.get('name',d.get('kind',d.get('command')))
            out.setdefault(family+':'+name,stamped_id(r))
    return sorted(out.values(),key=lambda x:x['gid'])

def good_record(r,g):
    try:return r['gid']==g and r['z0_tick']==g and r['hash']==digest({k:v for k,v in r.items() if k!='hash'})
    except (KeyError,TypeError):return False

def repair_inputs(path):
    # Checkpoint is the historical trust anchor. Never guess an original hash.
    receipt=read_receipt(path+'.head.json')
    n=receipt['count']
    if receipt['version']!=VERSION or type(n) is not int or not 1<=n<=2000000:raise ValueError('Invalid repair receipt')
    try:
        with open(path,encoding='utf8') as f:obj=json.load(f)
        raw=obj['records']
        if obj['count']!=n or obj['head']!=receipt['head']:raise ValueError('Archive and checkpoint differ; select a matching trusted receipt before repair')
    except (OSError,json.JSONDecodeError):raw=[]
    survivors={};duplicates=set()
    for r in raw:
        g=r.get('gid') if isinstance(r,dict) else None
        if type(g) is int and 1<=g<=n and good_record(r,g):
            if g in survivors:duplicates.add(g)
            survivors[g]=r
    for g in duplicates:survivors.pop(g,None)
    return receipt,survivors

def repair_scan(path):
    receipt,survivors=repair_inputs(path); qfile=path+'.z0-repair.json'
    if os.path.exists(qfile):
        q=read_receipt(qfile)
        if q['receipt']!=receipt:raise ValueError('Repair queue belongs to a different archive head')
    else:q={'receipt':receipt,'errors':[],'repair_scope':'Separate Z0 maintenance lane; no targets in ordinary emergence.'}
    known={x['gid'] for x in q['errors']}; depend={}
    for r in survivors.values():
        for g in references(r):depend[g]=depend.get(g,0)+1
    for g in range(1,receipt['count']+1):
        if g not in survivors and g not in known:
            q['errors'].append({'gid':g,'logged_ns':time.time_ns(),'dependents':depend.get(g,0),'status':'pending','cursor':0,'attempts':[]})
    q['errors'].sort(key=lambda x:(-x['dependents'],x['gid']))
    write_atomic(qfile,q);return q

def witness_candidates(path,g):
    out=[]
    for kind in ('characters','discoveries'):
        db=None
        try:
            db=witness_db(path,kind)
            if db:
                row=db.execute('SELECT payload FROM witness WHERE gid=?',(g,)).fetchone()
                if row:
                    r=json.loads(row[0])
                    if good_record(r,g):out.append((kind,r))
        except (sqlite3.Error,ValueError,KeyError):pass
        finally:
            if db:db.close()
    return out

def surviving_stamp(path,g):
    found={}
    for kind in ('characters','discoveries'):
        db=None
        try:
            db=witness_db(path,kind)
            if db:
                for (payload,) in db.execute('SELECT DISTINCT snapshot FROM imprint WHERE peer=?',(g,)):
                    x=json.loads(payload)
                    if x.get('gid')==g and isinstance(x.get('birth_stamp'),dict):found.setdefault(canonical(x),[]).append(kind)
        except (sqlite3.Error,ValueError,KeyError):pass
        finally:
            if db:db.close()
    if len(found)==1:
        payload,sources=next(iter(found.items()));return {'stamped_identity':json.loads(payload),'sources':sorted(set(sources)),'verification':'matching surviving imprint; original full record not yet hash-chain verified'}
    return None

def repair_state(recipe):
    state=ROOT
    for a in recipe:
        if a=='S':state=S(state)[0]
        elif a=='I':state=I(state)
        else:raise ValueError('Invalid recovery recipe')
    return list(state)

def path_evidence(survivors,g):
    recipes=[]; states=[]
    for r in survivors.values():
        d=r['data']; f=r['family']; recipe=None; state=None
        if f in ('path_index','compressions','plane') and d.get('path')==g:
            recipe=d.get('recipe',d.get('expanded_recipe'));state=d.get('state')
        elif f=='relations' and d.get('result_path')==g:
            recipe=d.get('result_recipe');state=d.get('result_state')
        if isinstance(state,list) and len(state)==5:
            states.append((r['gid'],state))
            if isinstance(recipe,str) and len(recipe)<=4096 and not set(recipe)-{'S','I'} and repair_state(recipe)==state:recipes.append((r['gid'],recipe,state))
    return recipes,states

def repair_work(path,budget=64,retry=False):
    if not 1<=budget<=4096:raise ValueError('Repair budget 1..4096')
    q=repair_scan(path);receipt,survivors=repair_inputs(path)
    if retry:
        for task in q['errors']:
            if task['status']!='exact-candidate':
                task['status']='pending';task['cursor']=0
                for key in ('historical_stamp_candidate','reason','original_stamp','recipe','state','sources','neighbour_stamps','time_scope'):task.pop(key,None)
    for task in q['errors']:
        g=task['gid']
        if task['status']=='exact-candidate':
            if good_record(task.get('record',{}),g):survivors[g]=task['record'];continue
            task['status']='pending'
    for task in q['errors']:
        if budget<=0:break
        if task['status'] in ('exact-candidate','structural','equivalent','unresolved','conflict'):continue
        g=task['gid'];budget-=1; t=time.time_ns()
        candidates=witness_candidates(path,g)
        distinct={r['hash'] for _,r in candidates}
        if len(distinct)==1:
            r=candidates[0][1];task.update(status='exact-candidate',record=r,original_stamp=r['stamp'],sources=[k for k,_ in candidates]);survivors[g]=r
        elif len(distinct)>1:task.update(status='conflict',reason='Witness copies disagree; not selecting either')
        else:
            recipes,states=path_evidence(survivors,g)
            if len({canonical(s) for _,s in states})>1 or len({r for _,r,_ in recipes})>1:task.update(status='conflict',reason='Surviving path evidence disagrees')
            elif recipes:
                _,recipe,state=recipes[0];task.update(status='structural',recipe=recipe,state=state,sources=[x for x,_,_ in recipes],original_stamp=None)
            elif states:
                state=states[0][1];task['state']=state;task['sources']=[x for x,_ in states]
                # Bounded resumable enumeration; this is an equivalent route, not original history.
                while budget>0 and task['cursor']<8191:
                    k=task['cursor'];bits=bin(k+1)[3:];recipe=''.join('I' if b=='1' else 'S' for b in bits)
                    task['cursor']+=1;budget-=1
                    if repair_state(recipe)==state:
                        task.update(status='equivalent',recipe=recipe,original_stamp=None);break
                else:
                    if task['cursor']>=8191:task['status']='unresolved'
            else:task['status']='unresolved'
        if task.get('original_stamp') is None:
            imprint=surviving_stamp(path,g)
            if imprint:task['historical_stamp_candidate']=imprint
            before=next((survivors[k] for k in range(g-1,0,-1) if k in survivors),None)
            after=next((survivors[k] for k in range(g+1,receipt['count']+1) if k in survivors),None)
            task['neighbour_stamps']=[x['stamp'] if x else None for x in (before,after)]
            task['time_scope']='Neighbour observations only; wall clock may jump. Exact original time unknown.'
        task['attempts'].append({'attempt_ns':t,'finished_ns':time.time_ns(),'status':task['status']})
    q['exact_archive_verified']=False
    q.pop('verification_error',None)
    if len(survivors)==receipt['count']:
        try:
            records=[survivors[g] for g in range(1,receipt['count']+1)];verify_checkpoint(records,receipt);replay(records);q['exact_archive_verified']=True
        except (ValueError,KeyError) as ex:q['verification_error']=str(ex)
    write_atomic(path+'.z0-repair.json',q);return q

def repair_export(path,destination):
    if os.path.abspath(path)==os.path.abspath(destination) or any(os.path.exists(destination+s) for s in ('','.head.json','.characters.sqlite','.discoveries.sqlite','.restorations.json')):raise ValueError('Repair requires a new destination')
    q=read_receipt(path+'.z0-repair.json');receipt,survivors=repair_inputs(path)
    if q['receipt']!=receipt:raise ValueError('Repair receipt changed')
    restored=[]
    for task in q['errors']:
        g=task['gid']
        if g not in survivors and task['status']=='exact-candidate':
            r=task['record'];survivors[g]=r
            restored.append({'gid':g,'original_stamp':r['stamp'],'restored_ns':time.time_ns(),'sources':task['sources'],'state':'exact recovered'})
    records=[survivors[g] for g in range(1,receipt['count']+1)] if len(survivors)==receipt['count'] else None
    if records is None:raise ValueError('Incomplete original archive; structural/equivalent reports remain separate')
    verify_checkpoint(records,receipt);e=replay(records)
    e.records=records;e.archives={f:[] for f in FAMILIES}
    for r in records:e.archives[r['family']].append(r)
    e.replaying=False;e.session=records[-1]['stamp']['session']+1
    save(e,destination);write_atomic(destination+'.restorations.json',restored)
    return restored


# --- Stage 5: earned role application (explicit structural interpreter) ---
# This is a supplied execution policy, NOT a claim that general laws emerged.
# Numeric placement is still produced only by S/I walks. Observation roles
# are not promoted to executable arithmetic simply because they have a name.
Stage4Engine = Engine
stage4_validate = validate_event
STAGE4_ARCHIVE = ARCHIVE
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage5_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage5 (earned role applications)'
FAMILIES += ('role_values','role_applications','role_attempts')
REF_FIELDS.update(('applied_role','application_inputs','application_outputs','role_context','output_context','application_source','composition_parent'))
# Ordered list is infrastructure for fair enumeration, not a mathematical target.
ROLE_MODES = {'full_turn':'unary','add':'binary','subtract':'binary','group':'binary',
              'slot_relation':'binary','multiply':'binary','split':'split','merge':'merge',
              'divide':'witness','remainder':'witness','difference':'witness'}
OBSERVATION_ROLES = ('negative','plane','limit_candidate','variable')
ROLE_RELATION = {'divide':'division','remainder':'remainder','difference':'difference'}

class Engine(Stage4Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.role_enabled=False
        self.role_cursor=0
        self.role_positions={}
        self.role_rel_cursors={}
        self.role_seen=set()
        self.role_active=None
        self.role_credit=0
        self.role_symbols=[]
        self.role_groups=[]
        self.role_value_seen=set()
        self.role_seed_cursor=0

    def _role_value(self,kind,value):
        key=canonical([kind,value])
        gid=self.emit('role_values',key,{'kind':kind,'value':value,'zero_origin':self.paths['']})
        if gid not in self.role_value_seen:
            self.role_value_seen.add(gid)
            (self.role_symbols if kind=='symbols' else self.role_groups).append(gid)
        return gid

    def _role_pair(self,name,pool):
        # Diagonal enumeration over a growing append-only pool; no pair list.
        n,k=self.role_positions.get(name,(0,0))
        if n>=len(pool):return None
        if k<n:a,b=k,n
        elif k<n+n:a,b=n,k-n
        else:a=b=n
        self.role_positions[name]=(n+1,0) if k==n+n else (n,k+1)
        return [pool[a],pool[b]]

    def _role_next(self,name):
        pool=self.operand_recipes
        mode=ROLE_MODES[name]
        if mode=='binary':
            pair=self._role_pair(name,pool)
            return None if pair is None else [self.paths[r] for r in pair]
        if mode=='unary':
            n=self.role_positions.get(name,0)
            if n>=len(pool):return None
            self.role_positions[name]=n+1
            return [self.paths[pool[n]]]
        if mode=='witness':
            # Replay exact witnessed relations, including remainder as a second
            # output. No unsupported quotient or symbolic solver is invented.
            rows=self.archives['relations'];n=self.role_rel_cursors.get(name,0)
            if n>=len(rows):return None
            r=rows[n];self.role_rel_cursors[name]=n+1
            if r['data']['kind']==ROLE_RELATION[name] and r['data']['result_path'] is not None:return [r['gid']]
            return None
        if mode=='split':
            n=self.role_positions.get(name,0)
            if n<len(self.role_symbols):
                self.role_positions[name]=n+1
                return [self.role_symbols[n]]
            # Explore independent, already earned positive unit blocks with a
            # zero separator. This supplied framing preserves all empty groups.
            rays=[self.paths[r] for (d,u),r in self.rays.items() if d=='0+']
            pair=self._role_pair('split-seed',rays)
            if pair is None:return None
            a,b=[self._existing(x)['data']['state'][1] for x in pair]
            v=self._role_value('symbols',a+'0'+b)
            self.emit('role_attempts',canonical(['seed',pair]),{'kind':'stream-framing','application_inputs':pair,'application_outputs':[v], 'applied_role':self.roles[name]})
            return [v]
        n=self.role_positions.get(name,0)
        if n>=len(self.role_groups):return None
        self.role_positions[name]=n+1
        return [self.role_groups[n]]

    def _role_recipe(self,name,inputs):
        rows=[self._existing(g) for g in inputs]
        if any(r['family']!='paths' for r in rows):raise ValueError('Path operands required')
        a=rows[0]['data'];left=a['recipe'];heading=a['state'][0]
        if name=='full_turn':return left+'IIII',[]
        b=rows[1]['data'];right=b['recipe'];evidence=[]
        if name in ('add','group','slot_relation'):
            if name=='group' and (not any(a['state'][1:]) or not any(b['state'][1:])):return None,[]
            turns,w=self._turn_chain(heading,'0+');return left+turns+right,w
        if name=='subtract':
            # Reverse each directional unit bank using the learned two-turn
            # opposite, not native subtraction or an imported numeric result.
            recipe=left
            for d,units in zip(DIRECTIONS,b['state'][1:]):
                if not units:continue
                opposite,w=self._compose_directions(d,'-0');evidence.extend(w)
                turns,w=self._turn_chain(heading,opposite);evidence.extend(w)
                recipe+=turns+units.replace('1','S');heading=opposite
            return recipe,evidence
        if name=='multiply':
            # Supplied generalization of witnessed ray repetition: expand
            # every ordered pair of directional units, compose its I turns,
            # and concatenate the resulting unit placements. S handles all
            # cancellation. This is a distributive construction policy, not
            # a claim that the engine independently discovered distributivity.
            recipe='';heading='0+'
            for da,ua in zip(DIRECTIONS,a['state'][1:]):
                for db,ub in zip(DIRECTIONS,b['state'][1:]):
                    if not ua or not ub:continue
                    direction,w=self._compose_directions(da,db);evidence.extend(w)
                    turns,w=self._turn_chain(heading,direction);evidence.extend(w)
                    recipe+=turns;heading=direction
                    for _ in ua:
                        for _ in ub:recipe+='S'
            if not recipe:
                direction,w=self._compose_directions(a['state'][0],b['state'][0]);evidence.extend(w)
                recipe,w=self._turn_chain('0+',direction);evidence.extend(w)
            return recipe,evidence
        raise ValueError('No structural recipe for role')

    def _role_check(self,name,inputs):
        if name not in ROLE_MODES or name not in self.roles:raise ValueError('Role is not an earned executable role')
        mode=ROLE_MODES[name];rows=[self._existing(x) for x in inputs]
        if len(rows)!=(2 if mode=='binary' else 1):raise ValueError('Wrong role arity')
        if mode in ('unary','binary') and any(r['family']!='paths' for r in rows):raise ValueError('Path IDs required')
        if mode=='witness' and (rows[0]['family']!='relations' or rows[0]['data']['kind']!=ROLE_RELATION[name] or rows[0]['data']['result_path'] is None):raise ValueError('Completed compatible relation witness required')
        if mode=='split' and not (rows[0]['family']=='splitters' or (rows[0]['family']=='role_values' and rows[0]['data']['kind']=='symbols')):raise ValueError('Split requires witnessed symbols')
        if mode=='merge' and not (rows[0]['family']=='splitters' or (rows[0]['family']=='role_values' and rows[0]['data']['kind']=='groups')):raise ValueError('Merge requires witnessed groups')

    def _role_start(self,name,inputs):
        self._role_check(name,inputs)
        key=canonical([name,inputs]);mode=ROLE_MODES[name]
        if key in self.role_seen:return False
        self.role_seen.add(key)
        role=self.roles[name]
        origin=self._plane_for_state(ROOT)
        for x in inputs:
            if self._existing(x)['family']=='paths':origin=self._origin_plane(x);break
        ctx=self._open_zero(canonical(['role-context',key]),mode='role-application',origin_plane=origin,applied_role=role,application_inputs=inputs)
        out=self._open_zero(canonical(['role-output',key]),mode='role-output',origin_plane=origin,applied_role=role,application_inputs=inputs,role_context=ctx)
        binding=self._associate(ctx,role,association_family='roles',application_inputs=inputs)
        self._return_zero(ctx,binding,role,[],'operational role association')
        recipe=None;turns=[]
        if mode in ('unary','binary'):recipe,turns=self._role_recipe(name,inputs)
        self.role_active={'name':name,'inputs':inputs,'key':key,'mode':mode,'role':role,'ctx':ctx,'out':out,'recipe':recipe,'turns':turns}
        return True

    def _role_finish(self):
        a=self.role_active;name=a['name'];mode=a['mode'];inputs=a['inputs'];outputs=[];relation=None
        if mode in ('unary','binary'):
            recipe=a['recipe']
            if recipe is not None:
                if not self._one_path(recipe):return
                p=self.paths[recipe];outputs=[p]
                kind={'add':'addition','subtract':'subtraction','group':'group','slot_relation':'slot','multiply':'multiplication','full_turn':'full_turn'}[name]
                relation=self.record_relation(kind,['role-application',a['key']],inputs,p,applied_role=a['role'],turn_evidence=a['turns'],expanded_recipe=recipe,method='supplied role interpreter; executed through S/I')
                if name=='multiply':
                    # Return inverse witnesses from the executed product, not a
                    # quotient generator. A zero divisor remains unresolved.
                    for divisor,quotient in (inputs,inputs[::-1]):
                        if not any(self._existing(divisor)['data']['state'][1:]):
                            self.record_relation('deadlock',['role-product',relation,divisor],[p,divisor],None,product_witness=relation,rule='Zero divisor has no unique inverse')
                        elif 'divide' in self.roles:
                            self.record_relation('division',['role-product',relation,divisor,quotient],[p,divisor],quotient,product_witness=relation,applied_role=self.roles['divide'],method='inverse of executed product')
            else:
                self.emit('role_attempts',a['key'],{'kind':'unresolved','applied_role':a['role'],'application_inputs':inputs,'role_context':a['ctx'],'output_context':a['out'],'reason':'group requires nonempty witnessed blocks'})
        elif mode=='witness':
            r=self._existing(inputs[0]);d=r['data'];relation=r['gid']
            outputs=[d['result_path']]
            if d.get('remainder_path') is not None:outputs.append(d['remainder_path'])
            for p in outputs:
                rr=self._existing(p)['data'];state=ROOT
                for c in rr['recipe']:state=I(state) if c=='I' else S(state)[0]
                if list(state)!=rr['state']:raise ValueError('Witness path failed S/I replay')
        elif mode=='split':
            r=self._existing(inputs[0]);symbols=r['data']['expanded'] if r['family']=='splitters' else r['data']['value']
            outputs=[self._role_value('groups',symbols.split('0'))]
        else:
            r=self._existing(inputs[0]);groups=r['data']['groups'] if r['family']=='splitters' else r['data']['value']
            # All keep/join choices, including leading/trailing empty groups.
            # One typed output per resulting stream; association history records
            # every distinct mask, even when streams coincide.
            choices=[]
            for mask in itertools.product(('0',''),repeat=len(groups)-1):
                symbols=groups[0]+''.join(mark+g for mark,g in zip(mask,groups[1:]))
                v=self._role_value('symbols',symbols);outputs.append(v);choices.append({'mask':list(mask),'output':v})
            a['choices']=choices
        if outputs:
            for index,p in enumerate(outputs):
                binding=self._associate(a['out'],p,association_family=self._existing(p)['family'],applied_role=a['role'],application_inputs=inputs)
                self._return_zero(a['out'],binding,p,[p] if self._existing(p)['family']=='paths' else [],'operational role result')
                self._release_zero(a['out'])
            self.emit('role_applications',a['key'],{'applied_role':a['role'],'role_context':a['ctx'],'output_context':a['out'],'application_inputs':inputs,'application_outputs':outputs,'relation_witness':relation,'mode':mode,'recipe':a['recipe'],'choices':a.get('choices',[]),'scope':'supplied structural interpretation or exact witnessed replay'})
        self._release_zero(a['ctx']);self.role_active=None

    def role_work(self,budget):
        if not self.ordered_ready:self._init_ordered()
        for _ in range(budget):
            if self.role_active is not None:self._role_finish();continue
            names=tuple(ROLE_MODES)
            name=names[self.role_cursor];self.role_cursor=(self.role_cursor+1)%len(names)
            if name not in self.roles:continue
            inputs=self._role_next(name)
            if inputs is not None and self._role_start(name,inputs):self._role_finish()

    def event(self,command,args):
        validate_event(command,args)
        if command not in ('role-enable','role-work','role-apply'):
            super().event(command,args)
            if self.role_enabled and command=='ordered':
                # Add a bounded separate lane, without changing the existing I/S
                # cycle, branch, pair or Z0 scheduling code. Host work quota.
                self.role_credit+=args[0]
                budget,self.role_credit=divmod(self.role_credit,8)
                self.role_work(budget)
            return
        if command=='role-enable':
            if self.role_enabled or not self.zn_enabled:raise ValueError('Enable ZN first; role lane only once')
        elif not self.role_enabled:raise ValueError('Enable role lane first')
        if command=='role-apply':
            if self.role_active is not None:raise ValueError('Finish active role work first')
            r=self._existing(args[0])
            if r['family']!='roles':raise ValueError('Role record ID required')
            self._role_check(r['data']['name'],args[1:])
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        if command=='role-enable':self.role_enabled=True
        elif command=='role-work':self.role_work(args[0])
        else:
            if not self.ordered_ready:self._init_ordered()
            if self._role_start(r['data']['name'],args[1:]):self._role_finish()


def validate_event(command,args):
    if command=='role-enable':
        if args:raise ValueError('Use role-enable')
    elif command=='role-work':
        if len(args)!=1 or type(args[0]) is not int or not 1<=args[0]<=256:raise ValueError('Use role-work 1..256')
    elif command=='role-apply':
        if len(args) not in (2,3) or any(type(x) is not int or x<1 for x in args):raise ValueError('Use role-apply ROLE_ID INPUT_ID [INPUT_ID]')
    else:stage4_validate(command,args)


def role_status(e):
    return {'enabled':e.role_enabled,'earned_executable':[n for n in ROLE_MODES if n in e.roles],
            'observation_only':[n for n in e.roles if n not in ROLE_MODES],
            'applications':len(e.archives['role_applications']),'typed_values':len(e.archives['role_values']),
            'pending_context':e.role_active,'schedule':'one role work tick per eight ordinary ticks, or explicit work; supplied quota, no target'}

stage4_sheet_base=stage3_zn_sheet
def stage3_zn_sheet(e,gid):
    base=stage4_sheet_base(e,gid);gid=base['gid']
    rows=[r for r in e.archives['role_applications'] if gid in (r['data']['role_context'],r['data']['output_context'])]
    base['role_application_history']=[r['gid'] for r in rows]
    if rows:
        base['clocks']['transformation']=max(base['clocks']['transformation'] or 0,rows[-1]['z0_tick'])
        for r in rows:
            if any(p>gid for p in r['data']['application_outputs']):base['clocks']['discovery']=max(base['clocks']['discovery'] or 0,r['z0_tick'])
        if rows[-1]['stamp']['monotonic_ns']>base['clocks']['physical']['latest_activity']['monotonic_ns'] and rows[-1]['stamp']['session']==base['clocks']['physical']['latest_activity']['session']:
            base['clocks']['physical']['latest_activity']=rows[-1]['stamp']
    base['capability_scope']='Typed role application for supported earned roles; observation roles and universal composition remain distinct.'
    return base


# --- Stage 6: inherited local exploration, not a supplied mixed-product law ---
Stage5Engine = Engine
stage5_validate = validate_event
STAGE5_ARCHIVE = ARCHIVE
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage6_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage6 (inherited expression exploration experiment)'
FAMILIES += ('expression_visits','expression_cycles','expression_links')
REF_FIELDS.update(('expression_parent','expression_context','expression_anchor','expression_visit','expression_visits','expression_application'))

class Engine(Stage5Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.expression_enabled=False
        self.expression_credit=0
        self.expression_scan=0
        self.expression_attempt_scan=0
        self.expression_seed_turn=False
        self.expression_queue=deque()
        self.expression_seen=set()
        self.expression_sources={}
        self.expression_pool=[]
        self.expression_pool_seen=set()
        self.expression_pending_products={}
        self.expression_retry_cursor=0
        self.expression_retry_turn=False

    def _expression_add_path(self,gid):
        if gid not in self.expression_pool_seen:
            self.expression_pool_seen.add(gid);self.expression_pool.append(gid)

    def _expression_seed(self):
        # Finished AND unresolved expressions supply their own operand contexts.
        # A missing result is not bound merely because its inputs were explored.
        self.expression_seed_turn=not self.expression_seed_turn
        sources=[('role_applications','expression_scan'),('role_attempts','expression_attempt_scan')]
        if self.expression_seed_turn:sources.reverse()
        for family,cursor in sources:
            rows=self.archives[family];n=getattr(self,cursor)
            if n>=len(rows):continue
            app=rows[n];setattr(self,cursor,n+1);break
        else:return
        d=app['data']
        if 'role_context' not in d or 'applied_role' not in d:return
        for pos,g in enumerate(d.get('application_inputs',[])+d.get('application_outputs',[])):
            if self._existing(g)['family']!='paths':continue
            key=(app['gid'],pos)
            if key in self.expression_seen:continue
            self.expression_seen.add(key)
            slot=self._open_zero(canonical(['expression-context',*key]),mode='expression-exploration',
                origin_plane=self._origin_plane(g),expression_parent=app['gid'],expression_anchor=g,
                applied_role=d['applied_role'],parent_zn=d['role_context'],position=pos)
            b=self._associate(slot,d['applied_role'],association_family='roles',expression_parent=app['gid'])
            self._return_zero(slot,b,d['applied_role'],[],'inherited role exploration');self._release_zero(slot)
            self.expression_queue.append({'slot':slot,'app':app['gid'],'anchor':g,'spine':self._existing(g)['data']['recipe'],'turn':'','visits':[]})

    def expression_work(self,budget):
        if not self.ordered_ready:self._init_ordered()
        for _ in range(budget):
            self._expression_seed()
            if not self.expression_queue:continue
            c=self.expression_queue.popleft();recipe=c['spine']+c['turn']
            if not self._one_path(recipe):
                self.expression_queue.append(c);continue
            g=self.paths[recipe];slot=c['slot'];self._expression_add_path(g)
            visit=self.emit('expression_visits',canonical([slot,recipe]),{'expression_context':slot,'expression_parent':c['app'],'expression_anchor':c['anchor'],'path':g,'state':list(self.states[recipe]),'expanded_recipe':recipe,'local_turn':c['turn']})
            self.expression_sources.setdefault(g,visit)
            b=self._associate(slot,g,association_family='paths',expression_visit=visit)
            self._return_zero(slot,b,g,[g],'inherited expression orientation',expression_visit=visit);self._release_zero(slot)
            c['visits'].append(visit)
            if c['turn']=='IIII':
                self.emit('expression_cycles',canonical([slot,c['spine']]),{'expression_context':slot,'expression_parent':c['app'],'expression_visits':list(c['visits']),'path':g,'expanded_recipe':recipe})
                c['spine']=recipe+'S';c['turn']='';c['visits']=[]
            else:c['turn']+='I'
            self.expression_queue.append(c)

    def _role_next(self,name):
        if not self.expression_enabled:return super()._role_next(name)
        mode=ROLE_MODES[name]
        if mode not in ('binary','unary'):return super()._role_next(name)
        # Newly explored contextual paths join the same generic role pool;
        # also admit canonical paths. Stable insertion order preserves cursors.
        for recipe in self.operand_recipes:self._expression_add_path(self.paths[recipe])
        if name=='multiply' and self.expression_pending_products:
            self.expression_retry_turn=not self.expression_retry_turn
            if self.expression_retry_turn:
                keys=list(self.expression_pending_products)
                key=keys[self.expression_retry_cursor%len(keys)];self.expression_retry_cursor+=1
                pair=self.expression_pending_products[key]
                if self._product_witness(pair) is not None:return pair
        if mode=='binary':return self._role_pair('expression:'+name,self.expression_pool)
        key='expression:'+name;n=self.role_positions.get(key,0)
        if n>=len(self.expression_pool):return None
        self.role_positions[key]=n+1;return [self.expression_pool[n]]

    def _product_witness(self,inputs):
        # Only the original observer's ray products (not Stage 5 products).
        # Equivalent nonzero numerical unit banks are allowed; zero keeps its
        # orientation. This is witness reuse, not a new multiplication rule.
        def sig(g):
            s=self._existing(g)['data']['state'];return tuple(s[1:]) if any(s[1:]) else tuple(s)
        wanted=tuple(sig(g) for g in inputs)
        for (a,b),r in self.relation_products.items():
            if (sig(a),sig(b))!=wanted:continue
            d=self._existing(r)['data']
            if d.get('method') in ('observed repeated blocks + learned turn composition','structural empty repetition'):
                return r
        return None

    def _role_start(self,name,inputs):
        if not self.expression_enabled:return super()._role_start(name,inputs)
        self._role_check(name,inputs)
        key=canonical([name,inputs])
        if key in self.role_seen:return False
        if name=='multiply':
            witness=self._product_witness(inputs)
            if witness is None:
                if key not in self.expression_pending_products:
                    self.expression_pending_products[key]=list(inputs)
                    role=self.roles[name];origin=self._origin_plane(inputs[0])
                    ctx=self._open_zero(canonical(['role-context',key]),mode='role-application',origin_plane=origin,applied_role=role,application_inputs=inputs)
                    out=self._open_zero(canonical(['role-output',key]),mode='role-output',origin_plane=origin,applied_role=role,application_inputs=inputs,role_context=ctx)
                    b=self._associate(ctx,role,association_family='roles',application_inputs=inputs)
                    self._return_zero(ctx,b,role,[],'unresolved operational role association');self._release_zero(ctx)
                    self.emit('role_attempts',canonical(['unwitnessed-product',key]),{'kind':'unresolved','applied_role':role,'application_inputs':inputs,'role_context':ctx,'output_context':out,'reason':'No independent product witness; no distributive rule supplied'})
                return False
            self.expression_pending_products.pop(key,None);self.role_seen.add(key)
            role=self.roles[name];origin=self._origin_plane(inputs[0]);ctx=self._open_zero(canonical(['role-context',key]),mode='role-application',origin_plane=origin,applied_role=role,application_inputs=inputs)
            out=self._open_zero(canonical(['role-output',key]),mode='role-output',origin_plane=origin,applied_role=role,application_inputs=inputs,role_context=ctx)
            b=self._associate(ctx,role,association_family='roles',application_inputs=inputs)
            self._return_zero(ctx,b,role,[],'operational role association')
            self.role_active={'name':name,'inputs':inputs,'key':key,'mode':'independent-product-witness','role':role,'ctx':ctx,'out':out,'witness':witness}
            return True
        return super()._role_start(name,inputs)

    def _role_finish(self):
        a=self.role_active;before=len(self.archives['role_applications'])
        if a['mode']=='independent-product-witness':
            witness=a['witness'];p=self._existing(witness)['data']['result_path'];d=self._existing(p)['data'];recipe=d['recipe']
            state=ROOT
            for c in recipe:state=I(state) if c=='I' else S(state)[0]
            if list(state)!=d['state']:raise ValueError('Independent product witness failed replay')
            b=self._associate(a['out'],p,association_family='paths',applied_role=a['role'],application_inputs=a['inputs'],relation_witness=witness)
            self._return_zero(a['out'],b,p,[p],'independent product witness',relation_witness=witness);self._release_zero(a['out'])
            self.emit('role_applications',a['key'],{'applied_role':a['role'],'role_context':a['ctx'],'output_context':a['out'],'application_inputs':a['inputs'],'application_outputs':[p],'relation_witness':witness,'mode':a['mode'],'recipe':recipe,'choices':[],'scope':'existing ray product witness only; no mixed-product procedure'})
            self._release_zero(a['ctx']);self.role_active=None
        else:super()._role_finish()
        if self.expression_enabled and len(self.archives['role_applications'])>before:
            r=self.archives['role_applications'][-1];d=r['data']
            refs=[self.expression_sources[g] for g in d['application_inputs'] if g in self.expression_sources]
            if refs:self.emit('expression_links',str(r['gid']),{'expression_application':r['gid'],'expression_visits':refs,'application_inputs':d['application_inputs'],'application_outputs':d['application_outputs']})

    def event(self,command,args):
        validate_event(command,args)
        if command=='expression-enable':
            if self.expression_enabled or not self.role_enabled or self.role_active is not None:raise ValueError('Enable idle role lane first; expression lane only once')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args});self.expression_enabled=True;return
        if command=='expression-work':
            if not self.expression_enabled:raise ValueError('Enable expression exploration first')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args});self.expression_work(args[0]);return
        super().event(command,args)
        if self.expression_enabled and command=='ordered':
            self.expression_credit+=args[0];budget,self.expression_credit=divmod(self.expression_credit,8)
            self.expression_work(budget)

def validate_event(command,args):
    if command=='expression-enable':
        if args:raise ValueError('Use expression-enable')
    elif command=='expression-work':
        if len(args)!=1 or type(args[0]) is not int or not 1<=args[0]<=256:raise ValueError('Use expression-work 1..256')
    else:stage5_validate(command,args)

stage5_role_status=role_status
def role_status(e):
    d=stage5_role_status(e);d.update({'expression_enabled':e.expression_enabled,'expression_contexts':len(e.expression_seen),'expression_visits':len(e.archives['expression_visits']),'expression_cycles':len(e.archives['expression_cycles']),'nested_role_links':len(e.archives['expression_links']),'unresolved_product_pairs':len(e.expression_pending_products),'mixed_product_policy':'independent witness only when expression enabled','expression_schedule':'one local tick per eight ordinary ticks; explicit work available'});return d


def main():
    if "--recover-preview" in sys.argv:
        with open(sys.argv[sys.argv.index("--recover-preview")+1],encoding="utf-8") as f: print(json.dumps(recover_preview(json.load(f)),indent=2))
        return
    path=ARCHIVE
    if '--archive' in sys.argv:
        path=sys.argv[sys.argv.index('--archive')+1]
    if '--repair-scan' in sys.argv:
        print(json.dumps(repair_scan(path),indent=2));return
    if '--repair-work' in sys.argv:
        print(json.dumps(repair_work(path,int(sys.argv[sys.argv.index('--repair-work')+1]),'--retry' in sys.argv),indent=2));return
    if '--repair-export' in sys.argv:
        print(json.dumps(repair_export(path,sys.argv[sys.argv.index('--repair-export')+1]),indent=2));return
    initial_exists=os.path.exists(path)
    if '--import-archive' in sys.argv:
        source=sys.argv[sys.argv.index('--import-archive')+1]
        if os.path.abspath(source)==os.path.abspath(path) or os.path.exists(path) or os.path.exists(path+'.head.json'):
            raise ValueError('Import requires a new destination archive')
        e=load(source);save(e,path)
    elif not os.path.exists(path) and os.path.exists(path+'.head.json'):
        raise ValueError('Archive missing; checkpoint retained')
    elif not os.path.exists(path) and path==ARCHIVE and any(os.path.exists(p) for p in (STAGE4_ARCHIVE,STAGE3_ARCHIVE,STAGE2_ARCHIVE,STAGE1_ARCHIVE,LEGACY_V4,LEGACY_ARCHIVE)):
        e=load(next(p for p in (STAGE4_ARCHIVE,STAGE3_ARCHIVE,STAGE2_ARCHIVE,STAGE1_ARCHIVE,LEGACY_V4,LEGACY_ARCHIVE) if os.path.exists(p))); save(e,path)
        print('Imported verified earlier history into separate v0.6 Stage 6 archive; original untouched.')
    else:
        e=load(path) if os.path.exists(path) else Engine()
    if not e.zero_enabled:
        if path!=ARCHIVE and initial_exists and '--import-archive' not in sys.argv:
            raise ValueError('Preserve old archive: use --archive NEW --import-archive OLD')
        e.event('zero-enable',[]);save(e,path)
    if not e.zn_enabled:
        if path!=ARCHIVE and initial_exists and '--import-archive' not in sys.argv:
            raise ValueError('Preserve old archive: use --archive NEW --import-archive OLD')
        e.event('zn-enable',[]);save(e,path)
    if not e.role_enabled:
        if path!=ARCHIVE and initial_exists and '--import-archive' not in sys.argv:
            raise ValueError('Preserve old archive: use --archive NEW --import-archive OLD')
        e.event('role-enable',[]);save(e,path)
    if not e.expression_enabled:
        if path!=ARCHIVE and initial_exists and '--import-archive' not in sys.argv:
            raise ValueError('Preserve old archive: use --archive NEW --import-archive OLD')
        if e.role_active is not None:raise ValueError('Finish earlier active role before migration; use clean Stage 4 archive for experiment')
        e.event('expression-enable',[]);save(e,path)
    witness_sync(e,path)
    print(UI_VERSION,'| archive:',path)
    if not any(r['data']['command']=='ordered' for r in e.archives['events']):
        e.event('ordered',[64]); save(e,path)
    compact_status(e);zero_status(e);zn_status(e)
    if '--once' in sys.argv: return
    while True:
        try:
            parts=input('EIE> ').strip().split()
            if not parts: continue
            cmd=parts[0].lower()
            if cmd in ('quit','exit'): return
            if cmd in ('help','?'): help_text(); print('zero ID | recover-preview FILE (read-only)');zero_status(e);print('role-status | role-work N | expression-work N | role-apply ROLE_ID INPUT_ID [INPUT_ID]');print('discovery ID | first-discoveries | offline: --archive FILE --repair-scan / --repair-work N / --repair-export NEW');continue
            if cmd=='zero':
                if len(parts)!=2: raise ValueError('Use zero ID')
                print(json.dumps(zero_out(e,int(parts[1].lstrip('#'))),indent=2)); continue
            if cmd=='recover-preview':
                if len(parts)<2: raise ValueError('Use recover-preview FILE')
                with open(' '.join(parts[1:]),encoding='utf-8') as f: print(json.dumps(recover_preview(json.load(f)),indent=2))
                continue
            if cmd=='status': compact_status(e);zero_status(e);zn_status(e); print(json.dumps(role_status(e),indent=2)); continue
            if cmd=='role-status':print(json.dumps(role_status(e),indent=2));continue
            if cmd=='zero-status':zero_status(e);zn_status(e);continue
            if cmd=='zn':
                if len(parts)!=2:raise ValueError('Use zn ID')
                print(json.dumps(historical_sheet(e,path,int(parts[1].lstrip('#')),True),indent=2));continue
            if cmd=='discovery':
                print(json.dumps(historical_sheet(e,path,int(parts[1].lstrip('#'))),indent=2));continue
            if cmd=='first-discoveries':
                print(json.dumps(first_discoveries(e),indent=2));continue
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
            if cmd in ('role-work','expression-work'):
                args=[int(x) for x in parts[1:]] or [64]
            elif cmd=='role-apply':
                args=[int(x.lstrip('#')) for x in parts[1:]]
            elif cmd=='zn-open':
                if len(parts) not in (2,3):raise ValueError('Use zn-open ORIGIN_ID [family]')
                args=[int(parts[1].lstrip('#')),parts[2] if len(parts)==3 else '*']
            elif cmd=='zero-open':
                args=parts[1:] or ['*']
            elif cmd=='zero-work':
                args=[int(x) for x in parts[1:]] or [64]
            elif cmd in ('zero-bind','zero-release','zero-reuse'):
                args=[int(x.lstrip('#')) for x in parts[1:]]
            elif cmd in ('run','explore'):
                cmd='ordered'; args=[int(x) for x in parts[1:]] or [64]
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
            compact_status(e);zero_status(e);zn_status(e)
            if cmd in ('zero-open','zn-open'):print('Unassociated ZN #'+str(e.archives['zn'][-1]['gid']))
        except (ValueError,KeyError,IndexError) as ex: print('ERROR:',ex)
        except (EOFError,KeyboardInterrupt): print('\nExiting; last completed saved event retained.'); return

if __name__=='__main__':
    main()
