#!/usr/bin/env python3
"""EIE foundation v0.3 — separate experimental rebuild of Luke's rules.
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
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_3_archive.json')
DIRECTIONS = ('0+', 'i0', '-0', '-i0')
# Background rule: I moves to the next orientation in this ordered cycle.
NEXT = dict(zip(DIRECTIONS, ('i0', '-0', '-i0', '0+')))
OPPOSITE = dict(zip(DIRECTIONS, ('-0', '-i0', '0+', 'i0')))
ROOT = ('0+', '', '', '', '')
FAMILIES = ('events','paths','orientations','counter','plane','roles','slots',
            'splitters','mergers','products','divisions','tangents','deadlocks',
            'approaches','differences','groups','wanted','primitives',
            'path_index','compressions','addition_routes','repeat_observations','operators','expression_slots')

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


def main():
    path=ARCHIVE
    if '--archive' in sys.argv:
        path=sys.argv[sys.argv.index('--archive')+1]
    e=load(path) if os.path.exists(path) else Engine()
    if not os.path.exists(path) and os.path.exists(path+'.head.json'): raise ValueError('Archive missing; checkpoint retained')
    print(VERSION,'| S/I structural discovery | separate archive:',path)
    if not e.archives['events']:
        e.event('run',[4,64,7]); save(e,path)
    e.summary()
    if '--once' in sys.argv: return
    print('Commands: run [extent budget gap-depth 0..8] | slot LEFT RIGHT [depth] | want RECIPE | routes RECIPE | receipt | verify-receipt PATH | replay | show FAMILY | who ID | save | quit. Use Z for empty recipe.')
    while True:
        try:
            parts=input('EIE> ').strip().split()
            if not parts: continue
            cmd=parts[0].lower()
            if cmd in ('quit','exit'): return
            if cmd=='replay': replay(e.records); print('PASS: full deterministic rebuild and hash/clock checks'); continue
            if cmd=='save': save(e,path); print('Saved'); continue
            if cmd=='receipt': print(json.dumps(checkpoint(e.records),indent=2)); continue
            if cmd=='verify-receipt': verify_checkpoint(e.records,read_receipt(' '.join(parts[1:]))); print('PASS: checkpoint matches archive prefix'); continue
            if cmd=='show':
                for record in e.archives[parts[1]]: print(json.dumps(record,ensure_ascii=False))
                continue
            if cmd=='who':
                gid=int(parts[1])
                if not 1<=gid<=len(e.records): raise ValueError('Unknown global ID')
                print(json.dumps(e.records[gid-1],indent=2)); continue
            if cmd=='run': args=[int(x) for x in parts[1:]] or [5,64,7]
            elif cmd=='slot': args=[x.upper().replace('Z','') for x in parts[1:3]]+[int(parts[3]) if len(parts)>3 else 7]
            elif cmd=='routes':
                recipe=parts[1].upper().replace('Z','')
                if recipe not in e.paths: print('Path not yet discovered'); continue
                state=e.states[recipe]
                print('Target:',display(state))
                for record in e.archives['path_index']:
                    if record['data']['state']==list(state): print('PATH',record['data']['recipe'] or 'Z0', 'ID',record['data']['path'])
                for record in e.archives['expression_slots']:
                    if e.records[record['data']['target_path']-1]['data']['state']==list(state):
                        d=record['data']; locks=[str(len(e.records[k-1]['data']['units'])) for k in d['locks']]
                        print('EXPRESSION',d['operator'].join(locks),'ID',record['gid'],'PATH',d['target_path'])
                continue
            elif cmd=='want': args=[parts[1].upper().replace('Z','')]
            else: print('Unknown command'); continue
            validate_event(cmd,args)
            try:
                e.event(cmd,args); save(e,path)
            except Exception:
                e=load(path)
                raise
            e.summary()
        except (ValueError,KeyError,IndexError) as ex: print('ERROR:',ex)
        except (EOFError,KeyboardInterrupt): print('\nExiting; last completed saved event retained.'); return

if __name__=='__main__':
    main()
