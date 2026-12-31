#!/usr/bin/env python3
"""EIE Foundation v0.6 — Stage 89: unified archive and explored-state navigation.
Build identity: EIE-foundation-v0.6-stage89-unified-archive.
Parent build: Stage 88 — Result Lookup.
Fix 1 is mandatory for every subsequent release: update this header, BUILD_VERSION,
UI_VERSION, default ARCHIVE and append BUILD_HISTORY. Archive format identity is
separate; do not change historical VERSION values or replayed record metadata.
Archive-first discovery; mathematical kernel remains structural S and I only.
Host Python provides storage, scheduling, witness validation and indexing.
No third-party packages. No new mathematical answer or operation is supplied.
"""
BUILD_VERSION = 'EIE-foundation-v0.6-stage89-unified-archive'
BUILD_HISTORY = (
    ('49', 'directional spring / pre-return continuation'),
    ('50', 'shared I/S location witnesses'),
    ('51', 'typed execution witness links'),
    ('52', 'Fix 2: Z0 core definition connectivity; permanent Fix 1 headers'),
    ('53', 'Fix 3: earned role reuse and live I/S workspace execution'),
    ('54', 'Fix 4: recursive witnessed path splitter execution'),
    ('55', 'Fix 5: recursive witnessed merger execution and cumulative limitations log'),
    ('56', 'Fix 6: operation result continuation before explicit local return'),
    ('57', 'Fix 7: explicit master handover of same-binding local discoveries'),
    ('58', 'Fix 8: operational inheritance of explicit handover paths'),
    ('59', 'Fix 9: unresolved execution recovery through existing learning slots'),
    ('60', 'Fix 10: repeated ordinary exploration verification; no discovery rule changes'),
    ('61', 'Fix 11: read-only mathematical path, relation and execution frontier audit'),
    ('62', 'Fix 12: full save lock, sidecar prefix checks and interrupted-save testing'),
    ('63', 'Fix 13: read-only coordinate readiness and execution admission trace'),
    ('64', 'Fix 13B: witnessed role/path alternatives in existing workspace routes'),
    ('65', 'Fix 14: explicit unassigned state on existing earned slot lifecycle'),
    ('66', 'Fix 14 correction: 0u rooted in original ZN zero origin; u display only'),
    ('67', 'Fix 15: first-use symbolic imprints on existing earned Wabbit sheets'),
    ('68', 'Fix 16: witnessed expression demand and existing master resource import'),
    ('69', 'Fix 17: recursive symbolic workspace, counter expansion and continued character participation'),
    ('70', 'Fix 18: four-plane expression operand admission and existing execution reuse'),
    ('71', 'Fix 19 prerequisite: generic witnessed function admission instead of named core-only offers'),
    ('72', 'Restore Z0 live workspace admission alongside generic earned witness reuse'),
    ('73', 'Fix 19 partial: early exact shortcut admission and witnessed unknown-slot continuation'),
    ('74', 'Fix 19A: reciprocal witness preservation and upgrade-aware continuation'),
    ('75', 'Fixes 19B/19C: reopen partial trials and reuse witnessed shortcut roles'),
    ('76', 'Fix 19D partial: execute pending ordered joins using witnessed component I/S workspaces'),
    ('77', 'Fix 19D continuation: share ordered merger proofs among original requesting workspaces'),
    ('78', 'Fix 19D: witnessed directional shortcut roles in existing live workspaces'),
    ('79', 'Fix 19D.1: compatible request continuation and broader witnessed path admission'),
    ('80', 'Fix 19: local Wabbit shortcut missions and explicit peer return links'),
    ('81', 'Fix 19: witnessed ordered path shapes, orientation relationships and symbolic slot references'),
    ('82', 'Fix 20: resume idle learning owners from verified returns and service ready recovery'),
    ('83', 'Fix 20 correction: preserve closed expression identity and typed equivalent returns'),
    ('84', 'Core connectivity: shared witnessed-resource return and recorded context origin resolution'),
    ('85', 'Recall-first Wabbit continuation, shared earned capacity references and paged archive navigation'),
    ('86', 'Early witnessed S capacity, independent local scheduling and direct publication'),
    ('87', 'Permanent directional primitive progress, counter owner distinction and phone paging'),
    ('88', 'Result-only number navigation; operand and reference views separated'),
    ('89', 'Unified numeric and plane archives, specialist indexes and explored-state snapshot'),
)

import json
import os
import time
import hashlib
import sys
from collections import deque

# Historical archive/replay identifier, NOT the current executable build.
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
                self.recognise_first_split(prefix,action,next_recipe)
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



    def recognise_first_split(self, prefix, action, whole):
        # A literal split needs two independently witnessed nonempty parts.
        # Observe the original path execution; never generate a missing path.
        if 'split' in self.roles or not prefix or action not in self.paths:
            return
        left,right,target=(self.paths[q] for q in (prefix,action,whole))
        if prefix+action != whole:
            raise ValueError('Nonliteral split')
        witness=self.record_relation('slot',['literal',left,right,target],
            [left,right],target,root_gap=right,expanded_recipe=whole,
            method='observed literal prefix/suffix; no inserted orientation')
        g=self.emit('splitters',canonical(['literal',witness]),{
            'template':whole,'expanded':whole,'groups':[prefix,action],
            'evidence':[left,right,target,witness],'path':target,
            'kind':'observed literal split of existing path'})
        self.role('split',g,'Two independently witnessed nonempty action paths occur as an exact literal split')
        # The original executed whole is the merger witness. No reset or extra turn.
        m=self.emit('mergers',canonical(['literal',witness]),{
            'splitter':g,'symbols':whole,'evidence':[left,right,target,witness],
            'path':target,'kind':'original executed path witnesses inverse literal merger'})
        self.role('merge',m,'Original executed whole matches the ordered literal parts')

    def operator(self, symbol, role):
        # A symbol is a host notation for an earned role, never a kernel action.
        if role not in self.roles:
            raise ValueError('Operator not earned')
        evidence = self.roles[role]
        return self.emit('operators',symbol,{'symbol':symbol,'role':evidence,
            'witness':self.records[evidence-1]['data']['evidence']})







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


    def event(self, command, args):
        raise ValueError('Legacy targeted execution retired; use ordered or catchup')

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
    # Compare one original record at a time. This preserves the complete
    # independent rebuild and exact comparison without a second projected list.
    for original,rebuilt in zip(records,fresh.records):
        actual={k:original[k] for k in ('gid','z0_tick','family','key','data')}
        if actual!=rebuilt:raise ValueError('Rebuilt record differs at ID '+str(actual['gid']))
    if len(records)!=len(fresh.records):raise ValueError('Rebuilt archive length differs')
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


def _save_json_locked(e,path):
    """Caller owns the archive-wide lock."""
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
            while True:
                chunk=old.read(1024*1024)
                if not chunk:break
                backup.write(chunk)
            backup.flush(); os.fsync(backup.fileno())
        os.replace(path+'.bak.tmp',path+'.bak')
    obj={'version':VERSION,'count':len(e.records),'head':e.records[-1]['hash'],'records':e.records}
    write_atomic(path,obj)
    # Archive first: if interrupted before checkpoint write, the old receipt
    # remains a valid prefix of the new archive. Next save advances it.
    write_atomic(head_path,checkpoint(e.records))


def save(e,path):
    path=os.path.abspath(path)
    lock=path+'.lock'
    try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError:raise ValueError('Archive locked by another writer or interrupted save; inspect lock before manual removal')
    try:
        os.close(fd)
        _save_json_locked(e,path)
    finally:os.unlink(lock)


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
                'expanded':units.replace('1',action),'notation':('C#'+str(counter)+':'+action) if counter is not None else units.replace('1',action)})
            if action=='I' and units.replace('1','I')==recipe and counter is None:
                tokens[-1]['turn_witness']=path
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
        if changed:
            self._observe_rays()





    def _drain_arrivals(self):
        paths=self.archives['paths']
        while self.ordered_observed<len(paths):
            recipe=paths[self.ordered_observed]['data']['recipe'];self.ordered_observed+=1
            self._observe_arrival(recipe)
        self.queue_arrivals()



    def _observe_rays(self):
        # Retain observed ray partitions and repetitions only.
        # No cross-direction products, empty products, inferred inverses,
        # quotient/remainder or limit candidates are supplied here.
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
                    expanded_recipe=recipe,blocks=partitions,operator_record=self.operator('+','add'),
                    factor_paths=[self.paths[br],self.paths[rays['0+',count]]])
                if count.startswith('11') and 'multiply' not in self.roles:
                    self.role('multiply',witness,'Identical observed directional S blocks partition an already reached ray')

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
            self.emit('work',canonical(['orientation',self.ordered_units,self.ordered_turn]),{'kind':'orientation_visit','path':self.paths[recipe],
                'source_paths':[self.paths[spine+self.ordered_turn],self.paths[recipe]],'state':list(self.states[recipe])})
            self.ordered_turn+='I';self.ordered_stage='spine';self.ordered_lane='branch'

    def _branch_tick(self):
        while self.visit_queue and self.visit_queue[0] in self.paths:self.visit_queue.popleft()
        if self.visit_queue:
            recipe=self.visit_queue[0]
            if self._one_path(recipe):self.visit_queue.popleft()
        self.ordered_lane='pair'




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
        if section=='expressions' and kind not in symbols:continue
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
                    if old and r['family']!='zero_returns':continue
                    if not old:db.execute('INSERT INTO witness VALUES(?,?)',(g,payload))
                    refs={x for x in references(r) if 0<x<g}
                    # Existing returns may predate explicit participant links.
                    # Reuse the original source's typed evidence on both sheets.
                    if r['family']=='zero_returns':
                        source=r['data']['source_record']
                        refs.update(x for x in references(e._existing(source)) if 0<x<g)
                    owners={g,*refs}
                    # The archived master Z0 participates in every record after its birth.
                    # Genesis is already linked by the master plane record itself.
                    if e.master_identity <= g:owners.add(e.master_identity)
                    # Recognition records also imprint the participants of their direct evidence.
                    if r['family']=='roles':
                        for ref in refs:owners.update(x for x in references(e.records[ref-1]) if 0<x<g)
                    # Event args are not general references: decode only ID-taking commands.
                    if r['family']=='events':
                        d=r['data']; cmd=d['command']; args=d['args']
                        if cmd in ('zero-bind','zero-release','zero-reuse','zn-open','role-apply','shape-split','shape-merge','shape-apply','shape-join','shape-evaluate'):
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
        if command=='role-apply':raise ValueError('Legacy role interpreter retired')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        if command=='role-enable':self.role_enabled=True
        elif command=='role-work':self.role_work(args[0])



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
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage6_strict_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage6-strict (witness-only multiplication)'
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
            if c['slot'] in self.zero_active:
                self.expression_queue.append(c);continue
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
    d=stage5_role_status(e);d.update({'expression_enabled':e.expression_enabled,'expression_contexts':len(e.expression_seen),'expression_visits':len(e.archives['expression_visits']),'expression_cycles':len(e.archives['expression_cycles']),'nested_role_links':len(e.archives['expression_links']),'unresolved_product_pairs':len(e.expression_pending_products),'mixed_product_policy':'independent product witness only, in all modes; no multiplication recipe generator','expression_schedule':'one local tick per eight ordinary ticks; explicit work available'});return d


# Historical archives containing the deleted policy belong to the original
# Stage 5/6 executables. Never silently reinterpret or erase those records.
_strict_replay_base = replay
def replay(records):
    for r in records:
        d = r.get('data', {})
        if (r.get('family') == 'relations' and d.get('kind') == 'multiplication'
                and d.get('method') == 'supplied role interpreter; executed through S/I'):
            raise ValueError('Legacy supplied multiplication found. Preserve and replay that archive with its original Stage 5/6 engine; start a clean strict archive.')
    return _strict_replay_base(records)


# Stage 7: evidence-backed expandable expressions. Host queues/indices are not
# mathematical primitives. No multiplication implementation is added.
Stage6StrictEngine = Engine
stage6_strict_validate = validate_event
stage6_strict_status = role_status
VERSION = 'EIE-foundation-v0.6-stage15'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage15_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage15 (provisional witnessed-pattern reuse)'
FAMILIES += ('shape_splits','shape_merges','shape_trials','shape_composites','shape_applications','shape_composite_reuses','association_addresses')
REF_FIELDS.update(('shape_witness','shape_record','shape_slots','shape_components','shape_parent',
                   'shape_application','shape_steps','shape_sources','shape_role_slot','shape_operand_slots','binding_records','association_addresses','previous_address','orientation_visit','counter_path','advanced_slot','parent_trial'))

class Engine(Stage6StrictEngine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.shape_enabled=False
        self.shape_scan={'relations':0,'compressions':0,'role_applications':0}
        self.shape_slot_pool=[]
        self.shape_source_seen={None};self.shape_source_queue=deque([None]);self.shape_trials_queue=deque();self.shape_owner={}
        self.address_visits=deque();self.address_successor={};self.address_source={};self.address_first=None;self.address_last=None
        self.shape_frontiers={};self.shape_config_seen={};self.shape_waiting={}
        self.literal_pair_queue=deque();self.literal_pair_waiting={};self.literal_pair_seen=set()
        self.witnessed_slots={};self.returned_path_records={};self.return_reuse_seen=set()
        self.shape_unseen_joins={};self.shape_pending_trials={};self.shape_known={};self.shape_known_all={};self.shape_role_pending={};self.shape_by_witness={};self.shape_deferred_witnesses={}
        self.shape_join_seen=set()
        self.shape_record_cursor=0;self.shape_role_cursor=0
        self.shape_consumers={};self.shape_producers={}

    def _shape_spec(self,g):
        r=self._existing(g);d=r['data'];family=r['family']
        if family=='relations' and d.get('kind')=='slot' and d.get('method')=='observed literal prefix/suffix; no inserted orientation':
            a,b=d['operand_paths'];target=d['result_path']
            left=self._existing(a)['data']['recipe'];right=self._existing(b)['data']['recipe'];whole=self._existing(target)['data']['recipe']
            if not left or not right or left+right!=whole:return None
            return target,[a,b],[left,right],'literal witnessed prefix/suffix'
        if family=='compressions':
            tokens=d.get('tokens',[]);whole=d.get('expanded_recipe','')
            if len(tokens)!=1 or len(whole)<2:return None
            t=tokens[0];action=t.get('action');counter=t.get('counter');turn=t.get('turn_witness')
            if action not in ('S','I') or any(c!=action for c in whole):return None
            if counter is None and turn is None:return None
            if counter is not None:
                cr=self._existing(counter)
                if cr['family']!='counter' or t.get('units')!=cr['data']['units'] or t.get('units','').replace('1',action)!=whole:return None
            elif self._existing(turn)['data']['recipe']!=whole:return None
            if action not in self.paths:return None
            return d['path'],[self.paths[action] for _ in whole],list(whole),'earned action expansion'
        return None

    def _shape_split(self,g):
        if 'split' not in self.roles:return None
        spec=self._shape_spec(g)
        if spec is None:return None
        target,components,segments,mode=spec
        key=canonical([target,components,segments,mode]);old=self.keys.get(('shape_splits',key))
        if old is not None:return old
        # All slots are genuinely unassociated at birth. The witness is retained
        # separately; initial trial bindings are released rather than baked in.
        slots=[]
        for i,p in enumerate(components):
            slot=self._open_zero(canonical(['shape-slot',key,i]),mode='general',accept_family='*',origin_plane=self._origin_plane(p),parent_zn=self._origin_plane(target),shape_witness=g,position=i)
            slots.append(slot)
        shape=self.emit('shape_splits',key,{'shape_witness':g,'applied_role':self.roles['split'],'path':target,'shape_components':components,'shape_slots':slots,'segments':segments,'kind':mode})
        for slot,p in zip(slots,components):
            self.shape_slot_pool.append(slot);self.shape_owner[slot]=shape
            b=self._associate(slot,p,association_family='paths',shape_record=shape,shape_witness=g)
            self._return_zero(slot,b,p,[p],'witnessed splitter association');self._release_zero(slot)
            self.expression_queue.append({'slot':slot,'app':shape,'anchor':p,'spine':self._existing(p)['data']['recipe'],'turn':'','visits':[]})
        self.shape_trials_queue.append(shape)
        return shape

    def _shape_merge(self,g):
        if 'merge' not in self.roles:return None
        r=self._existing(g);d=r['data'];assert r['family']=='shape_splits'
        # Restore the literal witnessed action sequence, not a sum of displayed
        # coordinates. The rooted suffix includes framing turns not in the cut.
        recipe=''.join(d['segments']);target=d['path'];p=self._existing(target)['data']
        st=ROOT
        for c in recipe:st=I(st) if c=='I' else S(st)[0]
        if recipe!=p['recipe'] or list(st)!=p['state']:raise ValueError('Split witness failed inverse replay')
        key=canonical([g,target]);old=self.keys.get(('shape_merges',key))
        if old is not None:return old
        out=self._open_zero(canonical(['shape-merge-output',g]),mode='general',accept_family='*',origin_plane=self._origin_plane(target),shape_parent=g)
        b=self._associate(out,target,association_family='paths',shape_record=g)
        self._return_zero(out,b,target,[target],'verified inverse structural merger');self._release_zero(out)
        return self.emit('shape_merges',key,{'shape_record':g,'shape_slots':d['shape_slots'],'shape_components':d['shape_components'],'applied_role':self.roles['merge'],'output_context':out,'result_path':target,'expanded_recipe':recipe,'kind':'literal inverse of witnessed split'})



    def _shape_enqueue(self,shape,config,parent=None,slot=None):
        seen=self.shape_config_seen.setdefault(shape,set())
        if config in seen:return
        seen.add(config);self.shape_frontiers.setdefault(shape,deque()).append((config,parent,slot))

    def _shape_successor(self,shape,config,slot,successor,parent):
        slots=self._existing(shape)['data']['shape_slots']
        self._shape_enqueue(shape,tuple(successor if q==slot else a for q,a in zip(slots,config)),parent,slot)


    def _shape_candidate(self,shape,sources,**progress):
        d=self._existing(shape)['data'];slots=d['shape_slots']
        if len(sources)!=len(slots):raise ValueError('Earned capacity required')
        key=canonical([shape,sources]);old=self.keys.get(('shape_trials',key))
        if old is not None:return old
        bindings=[]
        for slot,source in zip(slots,sources):
            if source is None:continue
            r=self._existing(source)
            b=self._associate(slot,source,association_family=r['family'],shape_record=shape)
            paths=[source] if r['family']=='paths' else []
            self._return_zero(slot,b,source,paths,'counter-witnessed expression association');bindings.append((slot,b))
        trial=self.emit('shape_trials',key,{'shape_record':shape,'shape_slots':slots,'shape_sources':sources,'binding_records':[b for _,b in bindings],'kind':'ordered association candidate; not a mathematical law',**progress})
        for slot,b in bindings:self._release_zero(slot)
        if getattr(self,'closed_expression_enabled',False):self._shape_merge(shape,trial=trial)
        if all(q is not None and self._existing(q)['family']=='paths' for q in sources):self._shape_queue_join(shape,sources)
        else:self._shape_witness_trial(shape,sources,trial)
        return trial

    def _shape_queue_join(self,shape,sources):
        key=canonical([shape,sources]);d=self._existing(shape)['data']
        if len(sources)!=len(d['shape_slots']) or any(self._existing(q)['family']!='paths' for q in sources):raise ValueError('One earned path per slot required')
        if key in self.shape_join_seen:return
        self.shape_join_seen.add(key)
        # Only literal action association; no implicit orientation reset.
        recipe=''.join(self._existing(q)['data']['recipe'] for q in sources)
        if recipe in self.paths:self._shape_observed_join(shape,sources,key,recipe)
        else:
            self.shape_unseen_joins.setdefault(recipe,[]).append((shape,list(sources),key))
            return recipe

    def _shape_observed_join(self,shape,sources,key,recipe):
        target=self.paths[recipe]
        out=self._open_zero(canonical(['shape-join-output',key]),mode='general',accept_family='*',origin_plane=self._origin_plane(target),shape_parent=shape)
        b=self._associate(out,target,association_family='paths',shape_record=shape)
        self._return_zero(out,b,target,[target],'observed literal action association');self._release_zero(out)
        self.emit('shape_merges',canonical(['substitution',key]),{'shape_record':shape,'shape_slots':self._existing(shape)['data']['shape_slots'],'shape_components':sources,'applied_role':self.roles['merge'],'output_context':out,'result_path':target,'expanded_recipe':recipe,'turn_evidence':[],'kind':'observed literal action join; no inserted turns or mathematical equivalence claimed'})

    def _queue_literal_pair(self,left,right,whole):
        key=(left,right,whole)
        if key in self.literal_pair_seen:return
        self.literal_pair_seen.add(key)
        if right in self.paths:self.literal_pair_queue.append(key)
        else:self.literal_pair_waiting.setdefault(right,[]).append(key)

    def _observe_arrival(self,recipe):
        super()._observe_arrival(recipe)
        # Literal prefix/suffix witnesses, not aligned gap generation.
        left=''
        for action in recipe:
            left+=action
            if left!=recipe:self._queue_literal_pair(left,recipe[len(left):],recipe)
        for key in self.literal_pair_waiting.pop(recipe,[]):self.literal_pair_queue.append(key)
        for shape,sources,key in self.shape_unseen_joins.pop(recipe,[]):
            self._shape_observed_join(shape,sources,key,recipe)

    def _next_pair(self):
        raise RuntimeError('Independent host pair counter retired; use witnessed literal pairs')

    def pending_pairs(self):
        return len(self.literal_pair_queue)+sum(map(len,self.literal_pair_waiting.values()))

    def _pair_tick(self):
        if self.literal_pair_queue:
            left,right,whole=self.literal_pair_queue.popleft()
            lp,rp,tp=(self.paths[p] for p in (left,right,whole))
            witness=self.record_relation('slot',['literal',lp,rp,tp],[lp,rp],tp,root_gap=rp,
                expanded_recipe=whole,method='observed literal prefix/suffix; no inserted orientation')
            if 'slot_relation' not in self.roles:self.role('slot_relation',witness,'Observed literal path split with independently reached suffix')
            for p in dict.fromkeys((lp,rp)):
                self.witnessed_slots.setdefault(p,[]).append(witness)
                for ret in self.returned_path_records.get(p,[]):self._queue_return_reuse(ret,witness)
        self.ordered_lane='cycle'

    def _queue_return_reuse(self,ret,witness):
        key=(ret,witness)
        if key not in self.return_reuse_seen:
            self.return_reuse_seen.add(key);self.zero_return_queue.append(key)

    def _return_witnessed_resource(self,slot,source,mode,*,binding_details=None,return_details=None):
        # Generic identity return only. Specialised callers with independently
        # witnessed path outputs still use their existing explicit return API.
        family=self._existing(source)['family']
        binding=self._associate(slot,source,association_family=family,**(binding_details or {}))
        ret=self._return_zero(slot,binding,source,[source] if family=='paths' else [],mode,**(return_details or {}))
        self._release_zero(slot)
        return ret

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        ret=self.emit('zero_returns',str(binding),{'slot_record':slot,'binding_record':binding,
                      'source_record':source,'returned_paths':paths,'mode':mode,**details})
        for path in paths:
            # A first return can reuse a witness in either operand position.
            # Subsequent copies retain their provenance but cannot recursively
            # create an infinite queue of identical applications.
            if path not in self.zero_return_seen:
                self.zero_return_seen.add(path);self.returned_path_records.setdefault(path,[]).append(ret)
                for w in self.witnessed_slots.get(path,[]):self._queue_return_reuse(ret,w)
        return ret

    def _reuse_tick(self):
        if not self.ordered_ready or not self.zero_return_queue:return False
        ret,witness=self.zero_return_queue.popleft();d=self._existing(witness)['data'];lp,rp=d['operand_paths'];tp=d['result_path']
        slot=self._open_zero(canonical(['witnessed-application',ret,witness]),mode='application',relation_kind='slot',
            positions=['operand:0','operand:1','result'],unresolved_position='result',anchor_paths=[lp,rp],
            anchor_states=[self._existing(lp)['data']['state'],self._existing(rp)['data']['state'],None],return_record=ret)
        binding=self._associate(slot,tp,association_family='paths',candidate_path=tp,
            candidate_state=self._existing(tp)['data']['state'],relation_witness=witness,anchor_paths=[lp,rp],
            verification='existing literal split witness; no generated gap')
        self.emit('zero_applications',str(slot),{'slot_record':slot,'return_record':ret,'binding_record':binding,
            'operand_paths':[lp,rp],'result_path':tp,'root_gap':rp,'relation_witness':witness})
        self._return_zero(slot,binding,tp,[tp],'witnessed application result',relation_witness=witness);self._release_zero(slot)
        return True


    def _shape_resolve(self,key):
        if key not in self.shape_known:return
        for shape,trial,role,inputs in self.shape_pending_trials.get(key,[]):
            for witness,outputs in self.shape_known_all[key]:
                self._shape_return_witness(shape,trial,role,inputs,witness,outputs)

    def _shape_return_witness(self,shape,trial,role,inputs,witness,outputs):
        key=canonical([shape,trial,witness])
        if ('shape_applications',key) in self.keys:return
        out=self._open_zero(canonical(['shape-witness-output',key]),mode='general',accept_family='*',origin_plane=self._plane_for_state(ROOT),shape_parent=shape)
        for p in outputs:
            self._return_witnessed_resource(out,p,'exact existing transformation witness',binding_details={'shape_record':shape})
        self.emit('shape_applications',key,{'shape_record':shape,'shape_application':trial,'applied_role':role,'application_inputs':inputs,'application_outputs':outputs,'relation_witness':witness,'output_context':out,'kind':'exact witnessed reuse; no supplied interpreter'})

    def _shape_index_witness(self,r):
        d=r['data'];f=r['family']
        if f=='relations':
            # Reuse the existing observer's role labels; do not infer a new law.
            name={'addition':'add','subtraction':'subtract','multiplication':'multiply','repeat':'multiply','division':'divide','remainder':'remainder','difference':'difference','slot':'slot_relation','group':'group','full_turn':'full_turn'}.get(d.get('kind'))
            if name is None or d.get('result_path') is None:return
            if name not in self.roles:
                self.shape_deferred_witnesses.setdefault(name,[]).append(r['gid']);return
            role=self.roles[name];inputs=d['operand_paths'];outputs=[d['result_path']]
            if d.get('kind')=='repeat':
                # Exact witnessed block and positive count only; preserve original repeated operands.
                inputs=d.get('factor_paths')
                if not inputs or len(inputs)!=2:return
                block=self._existing(inputs[0])['data'];count=self._existing(inputs[1])['data']
                target=self._existing(d['result_path'])['data']
                if count['state'][0]!='0+' or any(count['state'][2:]) or not count['state'][1]:return
                if not d.get('blocks') or any(b!=d['blocks'][0] for b in d['blocks']):return
                if ''.join('1' for b in d['blocks'])!=count['state'][1]:return
                if d['operand_paths']!=[inputs[0] for b in d['blocks']]:return
                # Existing observer records the ray partitions; check the actual oriented unit banks.
                if block['state'][0]!=target['state'][0]:return
                bank=next((u for u in block['state'][1:] if u), '')
                if bank!=d['blocks'][0] or ''.join(d['blocks']) not in target['state'][1:]:return
            if d.get('remainder_path') is not None:outputs.append(d['remainder_path'])
        elif f=='role_applications':
            return  # applications are copies of their independent witness, not additional independent evidence
        elif f=='shape_composites':return  # observed link only; composition interface has not been earned
        else:return
        if not outputs:return
        key=canonical([role,inputs]);self.shape_known.setdefault(key,(r['gid'],outputs));self.shape_known_all.setdefault(key,[]).append((r['gid'],outputs));self.shape_by_witness[r['gid']]=(role,inputs,outputs);self._shape_resolve(key)
        if key in self.shape_role_pending:self._strict_role_return(role,inputs,*self.shape_known[key]);self.shape_role_pending.pop(key,None)

    def _shape_compose(self):
        rows=self.archives['role_applications'];n=self.shape_scan['role_applications']
        if n>=len(rows):return
        r=rows[n];self.shape_scan['role_applications']=n+1;d=r['data'];g=r['gid']
        ins=d['application_inputs'];outs=d['application_outputs']
        # Exact record identity links only. No inferred algebraic equivalence.
        pairs=[]
        for p in ins:
            for prev in self.shape_producers.get(p,[]):pairs.append((prev,g,p))
        for p in outs:
            for nxt in self.shape_consumers.get(p,[]):pairs.append((g,nxt,p))
        for p in set(ins):self.shape_consumers.setdefault(p,[]).append(g)
        for p in set(outs):self.shape_producers.setdefault(p,[]).append(g)
        for first,second,link in pairs:
            if first==second:continue
            key=canonical([first,second,link])
            if ('shape_composites',key) in self.keys:continue
            self.emit('shape_composites',key,{'shape_steps':[first,second],'source_record':link,'kind':'observed producer-consumer link; no executable interface inferred'})


    def _zero_relation(self,record):
        super()._zero_relation(record)
        if self.shape_enabled and 'split' in self.roles and 'merge' in self.roles:
            g=self._shape_split(record['gid'])
            if g is not None:self._shape_merge(g)

    def _shape_index_arrivals(self):
        for name in tuple(self.shape_deferred_witnesses):
            if name in self.roles:
                for g in self.shape_deferred_witnesses.pop(name):self._shape_index_witness(self._existing(g))
        stop=len(self.records)
        for r in self.records[self.shape_record_cursor:stop]:
            if r['family'] in ('paths','roles','shape_splits','shape_merges','shape_composites','role_applications','relations','traversals','traversal_patterns','compressions','counter','feedback','splitters','mergers','path_index','operators','plane','orientations'):
                self._shape_source(r['gid'])
            self._shape_index_witness(r)
        self.shape_record_cursor=stop

    def _strict_role_return(self,role,inputs,witness,outputs):
        key=canonical(['strict-witness',role,inputs,witness])
        if ('role_applications',key) in self.keys:return
        ctx=self._open_zero(canonical(['strict-role',key]),mode='role-application',applied_role=role,application_inputs=inputs)
        out=self._open_zero(canonical(['strict-output',key]),mode='role-output',applied_role=role,application_inputs=inputs,role_context=ctx)
        self._return_witnessed_resource(ctx,role,'existing role witness')
        for p in outputs:
            self._return_witnessed_resource(out,p,'existing role witness',
                binding_details={'relation_witness':witness},return_details={'relation_witness':witness})
        self.emit('role_applications',key,{'applied_role':role,'role_context':ctx,'output_context':out,'application_inputs':inputs,'application_outputs':outputs,'relation_witness':witness,'mode':'exact existing witness','scope':'no supplied interpreter'})

    def _role_recipe(self,name,inputs):
        raise ValueError('Supplied role interpreter is not available in the repaired engine')

    def role_work(self,budget):
        # Existing role work entry point now returns witnessed relations only.
        # No new result or orientation framing is generated by a role.
        if not self.ordered_ready:self._init_ordered()
        self._shape_index_arrivals()
        rows=self.archives['relations']
        for _ in range(budget):
            if self.shape_role_cursor>=len(rows):break
            r=rows[self.shape_role_cursor];self.shape_role_cursor+=1
            if r['gid'] in self.shape_by_witness:
                role,inputs,outputs=self.shape_by_witness[r['gid']];self._strict_role_return(role,inputs,r['gid'],outputs)

    def _cycle_tick(self):
        before=len(self.archives['work'])
        super()._cycle_tick()
        if self.shape_enabled:
            for r in self.archives['work'][before:]:
                if r['data']['kind']=='orientation_visit':self._shape_orientation(r['gid'])

    def shape_work(self,budget):
        # Compatibility command: use ordinary I/S progression, no separate lane.
        self.ordered(budget)

    def _shape_bound_apply(self,shape,role_slot,operand_slots):
        slots=self._existing(shape)['data']['shape_slots']
        if any(q not in slots for q in [role_slot,*operand_slots]) or len(set([role_slot,*operand_slots]))!=1+len(operand_slots):raise ValueError('Independent earned slots required')
        if any(q not in self.zero_active for q in [role_slot,*operand_slots]):raise ValueError('Association required')
        role=self._existing(self.zero_active[role_slot])['data']['source_record']
        inputs=[self._existing(self.zero_active[q])['data']['source_record'] for q in operand_slots]
        if self._existing(role)['family']!='roles':raise ValueError('Earned role required; composite links are observational')
        return role,'exact-witness-only',inputs

    def _shape_invoke(self,shape,rs,ops,role,name,inputs):
        trial=self.emit('shape_trials',canonical(['explicit',shape,rs,ops,role,inputs]),{'shape_record':shape,'shape_role_slot':rs,'shape_operand_slots':ops,'applied_role':role,'application_inputs':inputs,'kind':'explicit inspection; exact witness only'})
        self._shape_index_arrivals();key=canonical([role,inputs]);item=(shape,trial,role,inputs)
        if item not in self.shape_pending_trials.setdefault(key,[]):self.shape_pending_trials[key].append(item)
        self._shape_resolve(key)

    def event(self,command,args):
        validate_event(command,args)
        if command=='shape-work':
            if not self.shape_enabled:raise ValueError('Enable shape exploration first')
            command='ordered'
        if command=='role-apply':
            role,*inputs=args
            if not self.role_enabled or self._existing(role)['family']!='roles':raise ValueError('Earned role required')
            for q in inputs:self._existing(q)
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self._shape_index_arrivals();key=canonical([role,inputs])
            if key in self.shape_known:
                for w,outputs in self.shape_known_all[key]:self._strict_role_return(role,inputs,w,outputs)
            else:
                self.shape_role_pending[key]=True
                self.emit('role_attempts',canonical(['strict-pending',key]),{'applied_role':role,'application_inputs':inputs,'kind':'unresolved; waiting for exact witness'})
            return
        if command not in ('shape-enable','shape-work','shape-split','shape-merge','shape-apply','shape-join'):
            super().event(command,args)
            return
        if command=='shape-enable':
            if self.shape_enabled or not self.expression_enabled:raise ValueError('Enable expression lane first; shape lane only once')
        elif not self.shape_enabled:raise ValueError('Enable shape lane first')
        if command=='shape-split' and ('split' not in self.roles or self._shape_spec(args[0]) is None):raise ValueError('An earned mathematical split or counter expansion witness is required')
        if command=='shape-merge' and ('merge' not in self.roles or self._existing(args[0])['family']!='shape_splits'):raise ValueError('An earned split structure and merger role are required')
        if command=='shape-join':
            d=self._existing(args[0]);
            if d['family']!='shape_splits' or 'merge' not in self.roles:raise ValueError('Earned split shape and merger required')
            slots=d['data']['shape_slots']
            if any(q not in self.zero_active for q in slots):raise ValueError('Bind a path in every slot before joining')
            sources=[self._existing(self.zero_active[q])['data']['source_record'] for q in slots]
            if any(self._existing(q)['family']!='paths' for q in sources):raise ValueError('Path associations required')
        if command=='shape-apply':
            if self.role_active is not None:raise ValueError('Finish active role work first')
            shape,rs,*ops=args
            if self._existing(shape)['family']!='shape_splits':raise ValueError('Shape split ID required')
            role,name,inputs=self._shape_bound_apply(shape,rs,ops)
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        if command=='shape-enable':self.shape_enabled=True
        elif command=='shape-work':self.shape_work(args[0])
        elif command=='shape-split':self._shape_split(args[0])
        elif command=='shape-merge':self._shape_merge(args[0])
        elif command=='shape-join':self._shape_queue_join(args[0],sources)
        else:self._shape_invoke(shape,rs,ops,role,name,inputs)

def validate_event(command,args):
    if command in ('slot','want','explore','run'):
        raise ValueError('Legacy target/gap generation is retired; use ordered exploration and witnessed associations')
    if command=='shape-enable':
        if args:raise ValueError('Use shape-enable')
    elif command=='shape-work':
        if len(args)!=1 or type(args[0]) is not int or not 1<=args[0]<=256:raise ValueError('Use shape-work 1..256')
    elif command in ('shape-split','shape-merge','shape-apply','shape-join'):
        if (len(args)!=1 if command!='shape-apply' else len(args)<3) or any(type(x) is not int or x<1 for x in args):raise ValueError('Use shape-split WITNESS, shape-merge SHAPE, or shape-apply SHAPE ROLE_SLOT OPERAND_SLOT [OPERAND_SLOT]')
    elif command=='role-apply':
        if len(args)<2 or any(type(x) is not int or x<1 for x in args):raise ValueError('Use role-apply ROLE INPUT [INPUT ...]')
    else:stage6_strict_validate(command,args)

def role_status(e):
    d=stage6_strict_status(e);d['earned_executable']=[];d['witness_reusable_roles']=sorted({e._existing(v[0])['data'].get('name','composite') for v in e.shape_by_witness.values()});d.update({'shape_enabled':e.shape_enabled,'earned_shapes':len(e.archives['shape_splits']),'expandable_slots':len(e.shape_slot_pool),'inverse_merges':sum(r['data']['kind']=='literal inverse of witnessed split' for r in e.archives['shape_merges']),'substitution_merges':sum(r['data']['kind']!='literal inverse of witnessed split' for r in e.archives['shape_merges']),'shape_trials':len(e.archives['shape_trials']),'observed_composite_links':len(e.archives['shape_composites']),'shape_applications':len(e.archives['shape_applications']),'composite_reuses':len(e.archives['shape_composite_reuses']),'shape_policy':'earned ZN address successors; observed literal joins; exact role witnesses only','association_addresses':len(e.address_source),'waiting_successors':sum(map(len,e.shape_waiting.values())),'pair_policy':'observed literal splits; no generated gap','return_policy':'exact witnessed slot reuse in either position','pending_literal_joins':sum(map(len,e.shape_unseen_joins.values())),'pending_role_trials':sum(len(v) for k,v in e.shape_pending_trials.items() if k not in e.shape_known),'role_policy':'exact existing witnesses only; no supplied role recipe active'});return d


_stage8_base_replay=replay
def replay(records):
    for r in records:
        d=r.get('data',{})
        if (r.get('family')=='role_applications' and d.get('scope','').startswith('supplied')) or (r.get('family')=='shape_merges' and d.get('kind')=='root-framed ordered path join; supplied generic framing') or (r.get('family')=='shape_trials' and d.get('kind')=='association trial, not proof of executable law'):
            raise ValueError('Prior supplied behavior found; preserve this archive and replay with its original version. Start a clean Stage 8 archive.')
    return _stage8_base_replay(records)


EMERGENCE_RULES = """EIE emergence contract (user-approved design)
1. Z0 is genesis; every ZN inherits association, return, release, recovery and I/S exploration.
2. S and I are the only mathematical primitives. Complete I cycles before advancing the S counter.
3. All four oriented counters are valid. Identity, orientation and numerical value are distinct.
4. Reuse existing witnessed capabilities before proposing any new mathematical rule.
5. No parallel mathematical counters, automatic resets, forced orientation framing or result generators.
6. Earn expression capacity from actual splitter/counter witnesses. Preserve all original pathways.
7. All compatible associations are potential exploration material; unresolved expressions remain unresolved.
8. Ordinary exploration is target-free; repair requests are explicitly separated and identified.
9. Return every discovery to Z0, including provisional discoveries and reciprocal identity/time imprints; no compression of originals.
10. Any new mathematical interpretation, scheduler policy or shortcut requires prior user approval.
11. Distinguish supplied infrastructure, inherited observers, witnessed reuse and independently established laws.
12. Do not claim mathematical emergence from matching a result alone. Preserve uncertainty and evidence.
"""

# Stage 10: direct access to earned records, exact witnessed subexpressions,
# and an explicitly user-controlled no-new-path workspace.
Stage9Engine = Engine
stage9_validate = validate_event
stage9_status = role_status
FAMILIES += ('nested_reuses', 'nested_candidates')
REF_FIELDS.update(('nested_parent','nested_trial','nested_before','nested_after','nested_span','nested_witness','source_visit'))

class Engine(Stage9Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        # IDs are existing record references, not new mathematical counters.
        # 0 is solely a host sentinel for the unassociated state.
        self.shape_source_queue.clear()
        self.address_source={0:None};self.address_first=0;self.address_last=0
        self.source_visit=None
        self.nested_queue=deque();self.nested_seen=set();self.nested_waiting={}
        self.nested_edges=set()

    def _shape_source(self,g):
        if g in self.shape_source_seen:return
        self.shape_source_seen.add(g)
        prev=self.address_last
        self.address_source[g]=g;self.address_successor[prev]=g;self.address_last=g
        for shape,config,slot,parent in self.shape_waiting.pop(prev,[]):
            self._shape_successor(shape,config,slot,g,parent)

    def _address_visit(self,visit):
        # Orientation visits govern ordinary exploration, not access to records.
        self.source_visit=visit

    def _shape_trial(self):
        if not self.shape_trials_queue:return
        shape=self.shape_trials_queue.popleft();self.shape_trials_queue.append(shape)
        slots=self._existing(shape)['data']['shape_slots']
        if any(q in self.zero_active for q in slots):return
        if shape not in self.shape_config_seen:
            self._shape_enqueue(shape,tuple(0 for q in slots))
        queue=self.shape_frontiers[shape]
        if not queue:return
        config,parent,advanced=queue.popleft()
        sources=[self.address_source[a] for a in config]
        trial=self._shape_candidate(shape,sources,source_visit=self.source_visit,parent_trial=parent,advanced_slot=advanced)
        for slot,address in zip(slots,config):
            nxt=self.address_successor.get(address)
            if nxt is None:self.shape_waiting.setdefault(address,[]).append((shape,config,slot,trial))
            else:self._shape_successor(shape,config,slot,nxt,trial)

    def _nested_enqueue(self,shape,trial,seq,parent=None):
        key=(trial,tuple(seq))
        if key in self.nested_seen:return
        self.nested_seen.add(key);self.nested_queue.append((shape,trial,tuple(seq),parent))

    def _shape_witness_trial(self,shape,sources,trial):
        # Preserve the full sequence, including blank slots. Never infer precedence.
        self._nested_enqueue(shape,trial,sources)

    def _nested_tick(self):
        if not self.nested_queue:return False
        shape,trial,seq,parent=self.nested_queue.popleft()
        # Inspect existing contiguous subexpressions; no new arithmetic or result.
        for start in range(len(seq)):
            for stop in range(start+2,len(seq)+1):
                span=seq[start:stop]
                if None in span:break
                roles=[q for q in span if self._existing(q)['family']=='roles']
                if len(roles)>1:break
                if not roles:continue
                role=roles[0];inputs=list(span);inputs.remove(role)
                key=canonical([role,inputs]);item=(shape,trial,seq,parent,start,stop,role,tuple(inputs))
                if item not in self.nested_waiting.setdefault(key,[]):self.nested_waiting[key].append(item)
                for witness,outputs in self.shape_known_all.get(key,[]):self._nested_match(item,witness,outputs)
        return True

    def _nested_match(self,item,witness,outputs):
        shape,trial,seq,parent,start,stop,role,inputs=item
        edge=(trial,seq,start,stop,witness)
        if edge in self.nested_edges:return
        self.nested_edges.add(edge)
        # A multi-output witness is retained as a witnessed application, not
        # silently flattened into a single numerical operand.
        self._shape_return_witness(shape,trial,role,list(inputs),witness,outputs)
        if len(outputs)!=1:return
        new=seq[:start]+tuple(outputs)+seq[stop:]
        g=self.emit('nested_reuses',canonical(edge),{'shape_record':shape,'nested_trial':trial,'nested_parent':parent,'nested_before':list(seq),'nested_after':list(new),'nested_span':list(seq[start:stop]),'nested_witness':witness,'applied_role':role,'application_inputs':list(inputs),'application_outputs':list(outputs),'kind':'exact subexpression witness; candidate grouping, no supplied law'})
        if len(new)==1:
            self.emit('nested_candidates',canonical([trial,new]),{'shape_record':shape,'nested_trial':trial,'nested_parent':g,'application_outputs':list(new),'kind':'complete witnessed reduction candidate; no general law'})
        else:self._nested_enqueue(shape,trial,new,g)

    def _shape_index_witness(self,r):
        super()._shape_index_witness(r)
        w=self.shape_by_witness.get(r['gid'])
        if w:
            role,inputs,outputs=w
            for item in tuple(self.nested_waiting.get(canonical([role,inputs]),())):self._nested_match(item,r['gid'],outputs)

    def _workspace_pass(self,local_paths=False):
        # User-approved workspace: process existing work; no new genesis paths.
        self._shape_index_arrivals()
        if self.zero_enabled:self.zero_work(1)
        if self.role_enabled:self.role_work(1)
        if self.shape_enabled:
            self._shape_compose();self._shape_trial();self._nested_tick()
        self._shape_index_arrivals()
        if local_paths and self.expression_enabled:self.expression_work(1)

    def _shape_orientation(self,visit):
        # Reuse the existing orientation hook. No 1:8 role/expression quota.
        if 'split' in self.roles and 'merge' in self.roles:
            f='compressions';n=self.shape_scan[f];stop=len(self.archives[f])
            for r in self.archives[f][n:stop]:
                g=self._shape_split(r['gid'])
                if g is not None:self._shape_merge(g)
            self.shape_scan[f]=stop
        self._address_visit(visit)
        self._workspace_pass(local_paths=True)

    def catchup(self,budget):
        # No _init_ordered, _cycle_tick, _branch_tick or expression_work here.
        if not self.ordered_ready:return
        for _ in range(budget):
            lane=self.ordered_lane
            if self.literal_pair_queue:self._pair_tick()
            self.ordered_lane=lane
            self._workspace_pass()

    def event(self,command,args):
        validate_event(command,args)
        if command in ('ordered','shape-work','catchup','shape-evaluate'):
            if command=='shape-work':command='ordered'
            if command=='shape-evaluate':
                shape=args[0];r=self._existing(shape)
                if r['family']!='shape_splits':raise ValueError('Earned shape required')
                sources=[self._existing(self.zero_active[q])['data']['source_record'] if q in self.zero_active else None for q in r['data']['shape_slots']]
                self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
                # Do not release manually bound slots; preserve user workspace.
                trial=self.emit('shape_trials',canonical(['manual-workspace',shape,sources]),{'shape_record':shape,'shape_slots':r['data']['shape_slots'],'shape_sources':sources,'kind':'manual witnessed expression candidate'})
                if getattr(self,'closed_expression_enabled',False):self._shape_merge(shape,trial=trial)
                self._shape_witness_trial(shape,sources,trial);return
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            if command=='ordered':self.ordered(args[0])
            else:self.catchup(args[0])
        else:super().event(command,args)
        if self.shape_enabled:self._shape_index_arrivals()

def validate_event(command,args):
    if command in ('run','explore','slot','want'):
        raise ValueError('Legacy targeted execution retired; use ordered, catchup or read-only lookup')
    if command=='catchup':
        if len(args)!=1 or type(args[0]) is not int or not 1<=args[0]<=256:raise ValueError('Use catchup 1..256')
    elif command=='shape-evaluate':
        if len(args)!=1 or type(args[0]) is not int or args[0]<1:raise ValueError('Use shape-evaluate SHAPE_ID')
    else:stage9_validate(command,args)

def backlog_status(e):
    return {'available_sources':len(e.address_source)-1,'unaddressed_sources':0,'unindexed_records':len(e.records)-e.shape_record_cursor,'relation_backlog':len(e.archives['relations'])-e.zero_cursor,'role_scan_backlog':len(e.archives['relations'])-e.shape_role_cursor,'ready_literal_pairs':len(e.literal_pair_queue),'waiting_literal_paths':sum(map(len,e.literal_pair_waiting.values())),'return_queue':len(e.zero_return_queue),'ready_association_trials':sum(map(len,e.shape_frontiers.values())),'nested_queue':len(e.nested_queue),'unresolved_nested_witness_keys':sum(k not in e.shape_known for k in e.nested_waiting),'local_exploration_contexts':len(e.expression_queue),'nested_reuses':len(e.archives['nested_reuses']),'completed_nested_candidates':len(e.archives['nested_candidates'])}

def role_status(e):
    d=stage9_status(e);d.update(backlog_status(e));d['shape_policy']='direct existing IDs; exact witnessed reductions; no supplied precedence';d['expression_schedule']='one existing work pass at each orientation visit; manual catchup does not create paths';return d

# Stage 12: record witnessed activity, without changing the exploration policy.
# Pattern evidence is exact repeated observed routes, NOT an executable optimiser.
Stage11Engine = Engine
FAMILIES += ('traversals', 'traversal_patterns')
REF_FIELDS.update(('traversal_event','traversal_context','traversal_inputs',
                   'traversal_outputs','traversal_participants','traversal_witness',
                   'pattern_first','pattern_repeat','pattern_identity',
                   'relation_witness','return_record','root_gap','anchor_paths'))

class Engine(Stage11Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.traversal_cursor=0
        self.traversal_first={}
        self.traversal_pattern_first={}

    def _traversal_observation(self,r):
        # Only actual recorded transitions; no inferred edges from adjacency.
        d=r['data'];f=r['family'];ctx=None;inputs=[];outputs=[];witness=None
        if f=='paths' and d.get('parent') is not None:
            inputs=[d['parent']];outputs=[r['gid']];kind='primitive:'+d['action'];witness=d.get('execution')
        elif f=='work' and d.get('kind')=='orientation_visit':
            inputs=d['source_paths'];outputs=[d['path']];kind='orientation_visit'
        elif f=='expression_visits':
            ctx=d['expression_context'];inputs=[d['expression_anchor']];outputs=[d['path']];kind='local_orientation:'+d['local_turn'];witness=d['expression_parent']
        elif f=='expression_cycles':
            ctx=d['expression_context'];inputs=d['expression_visits'];outputs=[d['path']];kind='local_cycle';witness=d['expression_parent']
        elif f=='zero_bindings':
            ctx=d['slot_record'];inputs=[d['source_record']];outputs=[];kind='association'
        elif f=='zero_returns':
            ctx=d['slot_record'];inputs=[d['source_record']];outputs=d['returned_paths'];kind='return:'+d['mode'];witness=d['binding_record']
        elif f=='zero_releases':
            ctx=d['slot_record'];inputs=[self._existing(d['binding_record'])['data']['source_record']];outputs=[];kind='release';witness=d['binding_record']
        elif f=='zero_applications':
            ctx=d['slot_record'];inputs=d['operand_paths'];outputs=[d['result_path']];kind='literal_reuse';witness=d.get('relation_witness')
        elif f=='shape_trials' and d.get('parent_trial') is not None:
            ctx=d['shape_record'];inputs=[d['parent_trial']];outputs=[r['gid']];kind='association_advance';witness=d.get('source_visit')
        elif f=='shape_merges':
            ctx=d['shape_record'];inputs=d['shape_components'];outputs=[d['output_context'] if d.get('closed_expression') else d['result_path']];kind=d['kind']
        elif f in ('role_applications','shape_applications','nested_reuses'):
            ctx=d.get('role_context',d.get('shape_record'));inputs=[d['applied_role'],*d['application_inputs']];outputs=d['application_outputs'];kind=f;witness=d.get('relation_witness',d.get('nested_witness'))
        else:return None
        # Preserve input ordering and repeated occurrences. Contexts are
        # individual identities, not part of the exact route comparison.
        participants=sorted(set([r['gid'],*inputs,*outputs]+([ctx] if ctx is not None else [])+([witness] if witness is not None else [])) | references(r))
        participants=[g for g in participants if type(g) is int and 0<g<=r['gid']]
        return {'traversal_event':r['gid'],'traversal_context':ctx,'traversal_inputs':inputs,
                'traversal_outputs':outputs,'traversal_witness':witness,'traversal_participants':participants,
                'kind':kind,'scope':'recorded activity; no inferred mathematical result'}

    def _digest_traversals(self):
        # Snapshot prevents the observer recursively observing itself. Every
        # original record remains. IDs are references, not mathematical counts.
        stop=len(self.records)
        for r in self.records[self.traversal_cursor:stop]:
            data=self._traversal_observation(r)
            if data is None:continue
            g=self.emit('traversals',str(r['gid']),data)
            sig=canonical([data['kind'],data['traversal_inputs'],data['traversal_outputs']])
            first=self.traversal_first.setdefault(sig,g)
            if first==g:continue
            initial=self.traversal_pattern_first.get(sig)
            peers=sorted(set(data['traversal_participants']) | set(self._existing(first)['data']['traversal_participants']))
            p=self.emit('traversal_patterns',canonical([first,g]),{'pattern_first':first,'pattern_repeat':g,
                'pattern_identity':initial,'traversal_participants':peers,'kind':'exact repeated recorded route',
                'scope':'candidate pattern; not a generalised rule or authorised optimiser'})
            if initial is None:self.traversal_pattern_first[sig]=p
        self.traversal_cursor=stop
        if self.shape_enabled:self._shape_index_arrivals()

    def _workspace_pass(self,local_paths=False):
        super()._workspace_pass(local_paths)
        self._digest_traversals()

    def event(self,command,args):
        super().event(command,args)
        self._digest_traversals()

_stage11_historical_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    base=_stage11_historical_sheet(e,path,gid,character)
    owner=base['gid'] if character else gid
    # Read the existing reciprocal witness graph. Also support live unsaved
    # views; the archive, not a duplicate sheet, is the source of truth.
    ids={row['interaction_id'] for row in base['historical_imprints']}
    ids.add(owner);ids.add(gid)
    if character:
        state=base['origin_state']
        if e._existing(owner)['family']=='plane':
            ids.update(r['gid'] for r in e.archives['paths'] if r['data']['state']==state)
    for family,field in (('traversals','traversal_history'),('traversal_patterns','pattern_history')):
        rows=[]
        for r in e.archives[family]:
            if r['gid'] in ids or references(r).intersection(ids):
                d=r['data'];entry={'identity':stamped_id(r),'record':d}
                if family=='traversals':entry['original_activity']=stamped_id(e._existing(d['traversal_event']))
                else:entry['occurrence_identities']=[stamped_id(e._existing(d[k])) for k in ('pattern_first','pattern_repeat')]
                rows.append(entry)
        base[field]=rows
    base['optimisation_authority']='None; exact repeated activity is evidence, not permission to change traversal.'
    return base

_stage11_backlog=backlog_status
def backlog_status(e):
    d=_stage11_backlog(e);d.update({'traversal_witnesses':len(e.archives['traversals']),
        'repeated_route_witnesses':len(e.archives['traversal_patterns'])});return d

EMERGENCE_RULES += "13. Traversal and repeated-route witnesses return to Z0; no original path is discarded and no pattern automatically gains optimisation authority.\n"

# Stage 13: master identity and inherited exploration of witnessed patterns.
# No new primitive, orientation reset, arithmetic evaluator or optimiser.
Stage12Engine = Engine
FAMILIES += ('master_visits','pattern_contexts')
REF_FIELDS.update(('master_identity','master_previous','master_event','master_counter',
                   'master_paths','pattern_source','pattern_anchor','pattern_context',
                   'pattern_occurrences','pattern_parent_context'))

class Engine(Stage12Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.master_identity=self._origin_plane(self.paths[''])
        self.master_previous=None
        self.pattern_seed_cursor=0
        self.pattern_seed_seen=set()
        self.pattern_context_by_slot={}

    def _cycle_tick(self):
        before_work=len(self.archives['work']); before_cycles=len(self.archives['cycles'])
        super()._cycle_tick()
        # Only actual genesis events; the master is the original oriented Z0.
        events=[r for r in self.archives['work'][before_work:] if r['data'].get('kind')=='orientation_visit']
        events+=self.archives['cycles'][before_cycles:]
        for r in events:
            d=r['data'];paths=d.get('cycle_paths',d.get('source_paths',[]))
            g=self.emit('master_visits',str(r['gid']),{'master_identity':self.master_identity,
                'master_previous':self.master_previous,'master_event':r['gid'],
                'master_counter':self.counters.get(d.get('units',self.ordered_units)),
                'master_paths':paths,'units_after':self.ordered_units,'turn_after':self.ordered_turn,
                'spine_after':self.ordered_spine,'stage_after':self.ordered_stage,
                'kind':'completed master cycle' if r['family']=='cycles' else 'master orientation visit'})
            self.master_previous=g

    def _pattern_seed(self):
        # Reuse first observed pattern identities. Repeated occurrences stay
        # available as evidence, not as duplicate exploration contexts.
        rows=self.archives['traversal_patterns']
        while self.pattern_seed_cursor<len(rows):
            r=rows[self.pattern_seed_cursor];self.pattern_seed_cursor+=1
            d=r['data'];identity=d.get('pattern_identity') or r['gid']
            if identity in self.pattern_seed_seen:continue
            self.pattern_seed_seen.add(identity)
            t=self._existing(d['pattern_first'])['data']
            anchors=list(dict.fromkeys(g for g in t['traversal_inputs']+t['traversal_outputs']
                          if self._existing(g)['family']=='paths'))
            parent=t.get('traversal_context')
            # Every direct path endpoint is an existing earned anchor; do not
            # infer paths from a non-path association or invent an executable role.
            if not anchors:
                self.emit('pattern_contexts',canonical([identity,None]),{'master_identity':self.master_identity,
                    'pattern_source':identity,'pattern_occurrences':[d['pattern_first'],d['pattern_repeat']],
                    'pattern_anchor':None,'pattern_context':None,'pattern_parent_context':parent,
                    'kind':'unresolved; no direct path endpoint'})
            for anchor in anchors:
                slot=self._open_zero(canonical(['pattern-exploration',identity,anchor]),
                    mode='expression-exploration',origin_plane=self._origin_plane(anchor),
                    parent_zn=parent if parent is not None and self._existing(parent)['family'] in ('zn','plane') else self.master_identity,
                    expression_parent=identity,expression_anchor=anchor,pattern_source=identity,
                    master_identity=self.master_identity)
                record=self.emit('pattern_contexts',canonical([identity,anchor]),{'master_identity':self.master_identity,
                    'pattern_source':identity,'pattern_occurrences':[d['pattern_first'],d['pattern_repeat']],
                    'pattern_anchor':anchor,'pattern_context':slot,'pattern_parent_context':parent,
                    'kind':'inherited exploration from witnessed endpoint'})
                self.pattern_context_by_slot[slot]=record
                b=self._associate(slot,identity,association_family='traversal_patterns',pattern_context=record)
                self._return_zero(slot,b,identity,[anchor],'witnessed pattern return',pattern_context=record)
                self._release_zero(slot)
                self.expression_queue.append({'slot':slot,'app':identity,'anchor':anchor,
                    'spine':self._existing(anchor)['data']['recipe'],'turn':'','visits':[]})
            # One first pattern per existing seed call, following discovery order.
            return

    def _expression_seed(self):
        super()._expression_seed()
        if self.zn_enabled:self._pattern_seed()

    def _workspace_pass(self,local_paths=False):
        super()._workspace_pass(local_paths)
        # Manual digestion can expose pattern contexts, but never execute S/I.
        if not local_paths and self.zn_enabled and self.expression_enabled:
            self._pattern_seed()
            self._digest_traversals()

    def _shape_index_arrivals(self):
        # Existing universal association admission; new records are knowledge too.
        start=self.shape_record_cursor
        super()._shape_index_arrivals()
        for r in self.records[start:self.shape_record_cursor]:
            if r['family'] in ('master_visits','pattern_contexts'):self._shape_source(r['gid'])

_stage12_historical_sheet=historical_sheet

def master_sheet(e):
    root=e._existing(e.master_identity)
    contexts=[r['data']['pattern_context'] for r in e.archives['pattern_contexts'] if r['data']['pattern_context'] is not None]
    active=[{'identity':stamped_id(e._existing(c['slot'])),'pattern_context':e.pattern_context_by_slot.get(c['slot']),
             'anchor':c['anchor'],'spine':c['spine'],'turn':c['turn'],'cycle_visits':c['visits']}
            for c in e.expression_queue if c['slot'] in e.pattern_context_by_slot]
    visits=e.archives['master_visits'];last=visits[-1] if visits else root
    return {'identity':stamped_id(root),'scope':'master is original oriented Z0; observations do not drive the counter',
        'frontier':{'units':e.ordered_units,'turn':e.ordered_turn,'spine':e.ordered_spine,
                    'stage':e.ordered_stage,'lane':e.ordered_lane,'counter_record':e.counters.get(e.ordered_units)},
        'clocks':{'genesis':root['z0_tick'],'association':None,'transformation':last['z0_tick'] if visits else None,
                  'discovery':e.archives['cycles'][-1]['z0_tick'] if e.archives['cycles'] else None,
                  'physical':{'birth':root.get('stamp'),'latest_activity':last.get('stamp')}},
        'master_history':[stamped_id(r) for r in visits],
        'pattern_contexts':[stamped_id(r) for r in e.archives['pattern_contexts']],
        'active_descendants':active,'descendant_count':len(contexts),
        'unresolved_patterns':[r['gid'] for r in e.archives['pattern_contexts'] if r['data']['pattern_context'] is None],
        'unseeded_first_patterns':[g for g in e.traversal_pattern_first.values() if g not in e.pattern_seed_seen],
        'logical_ends':'No proof of exhaustion or infinite completion; pending contexts retained.',
        'optimisation_authority':'None; observed patterns do not replace original search.'}

def historical_sheet(e,path,gid,character=False):
    base=_stage12_historical_sheet(e,path,gid,character)
    owner=base['gid'] if character else gid
    if owner==e.master_identity:base['master_exploration']=master_sheet(e)
    base['pattern_exploration_history']=[{'identity':stamped_id(r),'record':r['data']}
        for r in e.archives['pattern_contexts'] if owner==r['gid'] or owner in references(r)]
    return base

_stage12_backlog=backlog_status

def backlog_status(e):
    d=_stage12_backlog(e);d.update({'master_visits':len(e.archives['master_visits']),
        'pattern_descendants':len(e.pattern_context_by_slot),'first_patterns_seeded':len(e.pattern_seed_seen),
        'unseeded_first_patterns':len(set(e.traversal_pattern_first.values())-e.pattern_seed_seen),
        'pattern_local_visits':sum(r['data']['expression_context'] in e.pattern_context_by_slot for r in e.archives['expression_visits']),
        'pattern_local_cycles':sum(r['data']['expression_context'] in e.pattern_context_by_slot for r in e.archives['expression_cycles'])});return d

EMERGENCE_RULES += "15. Literal splitting and merging may be recognised as soon as both parts and the executed whole exist; repeated blocks are reusable only with exact count and block witnesses.\n"
EMERGENCE_RULES += "14. Master Z0 remains the original identity; witnessed patterns may inherit existing I/S exploration. No pattern is discarded or assumed to prove an infinite result.\n"


# Stage 15: user-approved speculative reuse of a witnessed repeat structure.
# Candidate records are not paths, verified role applications, or new laws.
# No primitive calls, orientation framing, numeric multiplication or new search lane.
Stage14Engine = Engine
FAMILIES += ('pattern_candidates','pattern_confirmations')
REF_FIELDS.update(('candidate_record','pattern_template','candidate_inputs','candidate_context',
                   'candidate_components','candidate_counter','candidate_path','candidate_relation'))

class Engine(Stage14Engine):
    """Fix 2: literal substitution through existing independent split slots."""
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.candidate_by_recipe={}
        self.candidate_by_join={}
        self.candidate_confirmed=set()

    def _shape_queue_join(self,shape,sources):
        key=canonical([shape,sources])
        if key in self.shape_join_seen:return
        recipe=super()._shape_queue_join(shape,sources)
        d=self._existing(shape)['data']
        if recipe is None or list(sources)==d['shape_components']:return
        # Observe the existing pending merger; do not generate a role result.
        trial=self.keys.get(('shape_trials',key)) or self.keys.get(('shape_trials',canonical(['manual-workspace',shape,sources])))
        bindings=(self._existing(trial)['data']['binding_records'] if trial is not None else
                  [self.zero_active[q] for q in d['shape_slots'] if q in self.zero_active])
        ctx=self._open_zero(canonical(['literal-pattern-context',key]),mode='general',accept_family='*',origin_plane=self._origin_plane(d['path']),parent_zn=self._origin_plane(d['path']),shape_parent=shape)
        g=self.emit('pattern_candidates',canonical(['literal-join',key]),{
            'shape_record':shape,'shape_slots':d['shape_slots'],'pattern_template':d['shape_witness'],
            'shape_application':trial,'binding_records':bindings,
            'candidate_context':ctx,'candidate_inputs':list(sources),'candidate_components':list(sources),
            'candidate_recipe':recipe,'original_components':d['shape_components'],
            'kind':'provisional literal merger of separately associated earned slots; no role or numeric result inferred','status':'provisional'})
        self.candidate_by_join[key]=g
        self.candidate_by_recipe.setdefault(recipe,[]).append(g)
        self._shape_source(g)
        binding=self._associate(ctx,g,association_family='pattern_candidates')
        self._return_zero(ctx,binding,g,[],'provisional literal merger association; not an established path')
        self._release_zero(ctx)

    def _shape_observed_join(self,shape,sources,key,recipe):
        super()._shape_observed_join(shape,sources,key,recipe)
        g=self.candidate_by_join.get(key)
        if g is None or g in self.candidate_confirmed:return
        path=self.paths[recipe]
        merger=self.keys[('shape_merges',canonical(['substitution',key]))]
        record=self.emit('pattern_confirmations',canonical([g,path,merger]),{
            'candidate_record':g,'candidate_path':path,'candidate_relation':merger,
            'candidate_context':self._existing(g)['data']['candidate_context'],
            'provisional_dependencies':self._existing(g)['data'].get('provisional_dependencies',[]),
            'provisional_parent_confirmations':[self.provisional_confirmations[q] for q in self._existing(g)['data'].get('provisional_dependencies',[])],
            'shape_record':shape,'candidate_inputs':list(sources),
            'kind':'independently explored literal path confirms pending merger; no mathematical role inferred'})
        self.candidate_confirmed.add(g);self._shape_source(record)

_stage14_historical_sheet=historical_sheet

def historical_sheet(e,path,gid,character=False):
    base=_stage14_historical_sheet(e,path,gid,character)
    owner=base['gid'] if character else gid
    base['provisional_pattern_history']=[{'identity':stamped_id(r),'record':r['data']}
        for family in ('pattern_candidates','pattern_confirmations') for r in e.archives[family]
        if owner==r['gid'] or owner in references(r)]
    return base

_stage14_role_status=role_status

def role_status(e):
    d=_stage14_role_status(e)
    d['role_policy']='Exact role witnesses verified; independently associated split slots may return provisional literal merger expressions.'
    d['shape_policy']='Earned ZN associations; observed literal joins; pending literal merges are provisional, not role results.'
    d['provisional_pattern_count']=len(e.archives['pattern_candidates'])
    d['confirmed_pattern_count']=len(e.candidate_confirmed)
    return d

_stage14_backlog=backlog_status

def backlog_status(e):
    d=_stage14_backlog(e);d.update({'provisional_patterns':len(e.archives['pattern_candidates']),
        'confirmed_patterns':len(e.candidate_confirmed),
        'unconfirmed_patterns':[r['gid'] for r in e.archives['pattern_candidates'] if r['gid'] not in e.candidate_confirmed]});return d

EMERGENCE_RULES=EMERGENCE_RULES.replace('repeated blocks are reusable only with exact count and block witnesses.',
    'repeated blocks and other literal splits may be explored through their independent earned slots; a pending literal merger is provisional until its path emerges independently.')
EMERGENCE_RULES += '16. Provisional associations retain their original evidence and never enter verified path or role indexes until independently witnessed. Numerical notation in compression records references earned counters rather than host length.\n'

# Stage 16, Fix 1 only: explore existing evidence relationships, not adjacent IDs.
# The traversal policy is user-authorised wiring. It is not an earned optimiser.
Stage15Engine = Engine
REF_FIELDS.update(('walk_from','walk_to','walk_witness','walk_seed','original_components'))
VERSION = 'EIE-foundation-v0.6-stage17-fix2'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage17_fix2_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage17 (Fix 2: universal literal pattern substitution)'

class Engine(Stage15Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.walk_cursor=0
        # Host adjacency references only; no independent mathematical counter.
        self.walk_next={};self.walk_tail={};self.walk_edges={}
        self.walk_expanders={};self.walk_parked={}

    def _shape_source(self,g):
        # Access remains immediate. Discovery adjacency no longer creates edges.
        if g in self.shape_source_seen:return
        self.shape_source_seen.add(g);self.address_source[g]=g

    def _walk_edge(self,a,b,witness):
        if a==b:return
        for x,y in ((a,b),(b,a)):
            if (x,y) in self.walk_edges:continue
            self.walk_edges[x,y]=witness
            previous=self.walk_tail.get(x)
            self.walk_next[x,previous]=y;self.walk_tail[x]=y
            for shape,task in self.walk_parked.pop((x,previous),()):
                self.walk_expanders.setdefault(shape,deque()).append(task)

    def _shape_index_witness(self,r):
        super()._shape_index_witness(r)
        info=self.shape_by_witness.get(r['gid'])
        if info:
            role,inputs,outputs=info
            # These are existing operational-witness associations, not inferred
            # equivalences or permission to apply the role to other inputs.
            for q in dict.fromkeys([*inputs,*outputs,r['gid']]):
                self._walk_edge(role,q,r['gid'])

    def _shape_index_arrivals(self):
        super()._shape_index_arrivals()
        stop=self.shape_record_cursor
        for r in self.records[self.walk_cursor:stop]:
            g=r['gid']
            if r['family']=='zero_releases':
                source=self._existing(r['data']['binding_record'])['data']['source_record']
                if source in self.address_source:self._walk_edge(source,0,g)
            if g not in self.address_source:continue
            peers=sorted(q for q in references(r) if q in self.address_source and q!=0 and q!=g)
            for q in peers:self._walk_edge(g,q,g)
            # Role evidence may itself be an infrastructure record (a binding,
            # for example). Follow its explicit references without treating that
            # intermediate record as an executable mathematical association.
            if r['family']=='roles':
                witness=r['data'].get('evidence')
                if type(witness) is int:
                    for q in sorted(references(self._existing(witness))):
                        if q in self.address_source and q!=0 and q!=g:
                            self._walk_edge(g,q,witness)
            # A witnessed split supplies local relationships between its original
            # components and the other associations explicitly recorded on it.
            if r['family']=='shape_splits':
                for a in dict.fromkeys(r['data']['shape_components']):
                    for b in peers:self._walk_edge(a,b,g)
        self.walk_cursor=stop

    def _walk_enqueue(self,shape,config,parent=None,slot=None,edge=None,seed=None):
        seen=self.shape_config_seen.setdefault(shape,set())
        if config in seen:return
        seen.add(config)
        self.shape_frontiers.setdefault(shape,deque()).append((config,parent,slot,edge,seed))

    def _walk_successor(self,shape,config,parent,slot,old,new,witness):
        slots=self._existing(shape)['data']['shape_slots']
        self._walk_enqueue(shape,tuple(new if q==slot else a for q,a in zip(slots,config)),
                           parent,slot,(old,new,witness))

    def _walk_expand(self,shape):
        # Resume a witnessed adjacency iterator. Its cursor is an existing
        # neighbor ID, not an arithmetic index. One task per existing shape visit.
        queue=self.walk_expanders.setdefault(shape,deque())
        if not queue:return
        config,parent,slot,source,previous=queue.popleft()
        nxt=self.walk_next.get((source,previous))
        if nxt is None:
            self.walk_parked.setdefault((source,previous),[]).append((shape,(config,parent,slot,source,previous)))
            return
        if nxt not in self.address_source:
            queue.append((config,parent,slot,source,previous));return
        self._walk_successor(shape,config,parent,slot,source,nxt,self.walk_edges[source,nxt])
        queue.append((config,parent,slot,source,nxt))

    def _shape_trial(self):
        if not self.shape_trials_queue:return
        shape=self.shape_trials_queue.popleft();self.shape_trials_queue.append(shape)
        d=self._existing(shape)['data'];slots=d['shape_slots']
        if any(q in self.zero_active for q in slots):return
        if shape not in self.shape_config_seen:
            # Seed from the actual split, not a requested expression or blank
            # chronological odometer. Original independent slots remain blank
            # outside trials and the existing manual workspace is unchanged.
            self._walk_enqueue(shape,tuple(d['shape_components']),seed=shape)
        self._walk_expand(shape)
        queue=self.shape_frontiers[shape]
        if not queue:return
        config,parent,advanced,edge,seed=queue.popleft()
        progress={'source_visit':self.source_visit,'parent_trial':parent,'advanced_slot':advanced}
        if seed is not None:progress['walk_seed']=seed
        if edge is not None:
            old,new,witness=edge
            progress.update({'walk_from':self.address_source[old],'walk_to':self.address_source[new],'walk_witness':witness})
        trial=self._shape_candidate(shape,[self.address_source[a] for a in config],**progress)
        expanders=self.walk_expanders.setdefault(shape,deque())
        for slot,source in zip(slots,config):
            expanders.append((config,trial,slot,source,None))
        if seed is not None:
            # Explore the split's own witnessed participants first, all equally
            # eligible. Other links continue through the same persistent queue.
            peers=[q for q in sorted(references(self._existing(shape))) if q in self.address_source and q!=0]
            for slot,source in zip(slots,config):
                # The original direct seed branch already follows witnessed
                # participants. Include the source's own recorded references,
                # not merely the split container's references. No inferred edge.
                local=peers
                if self.knowledge_reuse_enabled and source:
                    local=sorted(set(peers)|{q for q in references(self._existing(source)) if q in self.address_source and q!=0})
                for q in local:
                    if q!=source and (source,q) in self.walk_edges:
                        self._walk_successor(shape,config,trial,slot,source,q,self.walk_edges[source,q])

_stage15_backlog_fix1=backlog_status
def backlog_status(e):
    d=_stage15_backlog_fix1(e)
    d.update({'witnessed_traversal_edges':len(e.walk_edges),'witnessed_traversal_tasks':sum(map(len,e.walk_expanders.values())),
              'parked_traversal_tasks':sum(map(len,e.walk_parked.values())),
              'traversal_trials':sum('walk_witness' in r['data'] for r in e.archives['shape_trials'])})
    return d

_stage15_role_status_fix1=role_status
def role_status(e):
    d=_stage15_role_status_fix1(e);d.update(backlog_status(e));d['shape_policy']='Witnessed split seeds and reciprocal evidence edges; no archive-order successor traversal. Literal slot substitution only; exact mathematical role reuse.';return d

_stage15_sheet_fix1=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage15_sheet_fix1(e,path,gid,character)
    owner=d['gid'] if character else gid
    d['witnessed_relationship_traversals']=[{'identity':stamped_id(r),'record':r['data']} for r in e.archives['shape_trials']
        if ('walk_witness' in r['data'] or 'walk_seed' in r['data']) and (owner==r['gid'] or owner in references(r))]
    return d

EMERGENCE_RULES += '17. Fix 1: explore witnessed split components and their recorded reciprocal relationships; archive adjacency is not mathematical evidence. Preserve original routes and unfinished traversal. This user-authorised traversal is not an independently learned optimiser.\n'

EMERGENCE_RULES += '18. Fix 2: no role-specific block substitution. Explore the existing independent split slots, then use their literal merger. Pending joins are associations, not verified paths or mathematical products. Keep the master I/S traversal unchanged. Alternative traversals remain evidence until earned for reuse.\n'


# Stage 18, Fix 3: connect already executed exact role witnesses to earned
# expression slots, inside the existing role-work pass. No new result rule,
# primitive, separate exploration lane or work quota.
Stage17Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage18-fix3'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage18_fix3_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage18 (Fix 3: autonomous witnessed role participation)'
REF_FIELDS.update(('role_seed_application','role_seed_witness'))

class Engine(Stage17Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.role_seed_pending=deque()
        self.role_seed_seen=set()
        self.role_seeded={}

    def _seed_role_expression(self,g):
        r=self._existing(g);d=r['data']
        role=d['applied_role'];inputs=d['application_inputs'];w=d['relation_witness']
        info=self.shape_by_witness.get(w)
        if info is None or info!=(role,inputs,d['application_outputs']):
            raise ValueError('Role association must retain its exact independent witness')
        # Ordered association tuple, not an infix convention or precedence rule.
        # The role and each ordered input occupy separate *already earned* slots.
        config=(role,*inputs)
        if not all(q in self.address_source for q in config):return False
        # Use an existing capacity witness as a container. This does not change
        # the counter frontier or select a mathematical target. Prefer a split
        # of this very result when available; otherwise the first earned fit.
        shape=None;fallback=None
        for rec in self.archives['shape_splits']:
            if getattr(self,'coordinate_first',False) and rec['gid'] in self.coordinate_contexts and rec['gid'] not in self.coordinate_ready:continue
            sd=rec['data'];slots=sd['shape_slots']
            if len(slots)!=len(config) or any(q in self.zero_active for q in slots):continue
            if fallback is None:fallback=rec['gid']
            if sd['path'] in d['application_outputs']:
                shape=rec['gid'];break
        if shape is None:shape=fallback
        if shape is None:return False
        sd=self._existing(shape)['data']
        if shape not in self.shape_config_seen:
            # Keep the original witnessed split seed in the ordinary walker.
            self._walk_enqueue(shape,tuple(sd['shape_components']),seed=shape)
        key=canonical([shape,list(config)])
        old=self.keys.get(('shape_trials',key))
        if getattr(self,'universal_learning',False) and shape in self.coordinate_contexts and old is None:
            self._walk_enqueue(shape,config,seed=shape)
            return False # existing walker, not compulsory population
        trial=self._shape_candidate(shape,list(config),source_visit=self.source_visit,
            role_seed_application=g,role_seed_witness=w,
            role_seed_scope='exact recorded role and inputs; inherited earned capacity')
        self.shape_config_seen[shape].add(config)
        self.role_seeded[g]=trial
        # A role-bearing trial can now participate in the very same witnessed
        # adjacency traversal as a literal configuration. Do not duplicate an
        # already executed trial or enqueue a new mathematical target.
        if old is None:
            expanders=self.walk_expanders.setdefault(shape,deque())
            for slot,source in zip(sd['shape_slots'],config):
                expanders.append((config,trial,slot,source,None))
        return True

    def role_work(self,budget):
        before=len(self.archives['role_applications'])
        super().role_work(budget)
        if not self.shape_enabled:return
        for r in self.archives['role_applications'][before:]:
            g=r['gid']
            if g not in self.role_seed_seen:
                self.role_seed_seen.add(g);self.role_seed_pending.append(g)
        # Continue existing role work, including a previously blocked context.
        # The existing pass budget bounds attempts; no additional work lane.
        for _ in range(budget):
            if not self.role_seed_pending:break
            g=self.role_seed_pending.popleft()
            if not self._seed_role_expression(g):self.role_seed_pending.append(g)

_stage17_backlog_fix3=backlog_status
def backlog_status(e):
    d=_stage17_backlog_fix3(e)
    d.update({'role_expression_seeds':len(e.role_seeded),
              'role_expression_seeds_pending':list(e.role_seed_pending)})
    return d

_stage17_role_status_fix3=role_status
def role_status(e):
    d=_stage17_role_status_fix3(e);d.update(backlog_status(e))
    d['role_expression_policy']='Existing automatic exact role work returns its witnessed inputs to earned expression slots and the existing nested/relationship explorers; no generalised result rule.'
    return d

_stage17_sheet_fix3=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage17_sheet_fix3(e,path,gid,character)
    owner=d['gid'] if character else gid
    d['role_expression_history']=[{'identity':stamped_id(r),'record':r['data']} for r in e.archives['shape_trials']
        if 'role_seed_application' in r['data'] and (owner==r['gid'] or owner in references(r))]
    return d

EMERGENCE_RULES += '19. Fix 3: existing autonomous exact role work may return its witnessed role and ordered inputs to existing earned expression capacity, then use the same nested and witnessed relationship explorers. Preserve the independent witness and bindings. No new result formula or traversal optimiser.\n'

# Stage 19, Fix 4: reuse already recorded equivalence evidence. No new
# primitive, arithmetic formula, orientation reset or replacement of history.
Stage18Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage19-fix4'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage19_fix4_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage19 (Fix 4: witnessed equivalent substitution)'
FAMILIES += ('equivalence_reuses',)
REF_FIELDS.update(('equivalence_application','equivalence_witnesses','equivalent_input','witness_input','represented_path','equivalence_context','equivalence_trial','equivalence_seed'))

class Engine(Stage18Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.eq_index={};self.eq_index_seen=set();self.eq_nested_waiting={};self.eq_shape_waiting={}
        self.eq_seeded=set();self.eq_manual_done=set()

    def _eq_path(self,g):
        # Only explicit rooted path representations; a candidate, variable,
        # role or coincident numeric coordinate is NOT an executable alias.
        r=self._existing(g);d=r['data'];f=r['family']
        if f=='paths':return g,[]
        if f not in ('plane','path_index','compressions'):return None
        p=d.get('path')
        if p is None:return None
        pr=self._existing(p)
        if pr['family']!='paths' or d.get('state')!=pr['data']['state']:return None
        if f in ('path_index','compressions') and d.get('recipe',d.get('expanded_recipe'))!=pr['data']['recipe']:return None
        return p,[g]

    def _eq_key(self,role,inputs):
        # Literal slots refer to an action sequence, unlike rooted placement
        # roles. Unknown roles receive no widened semantics.
        name=self._existing(role)['data'].get('name')
        if name not in ('add','multiply','group','difference','slot_relation'):return None
        sig=[]
        for g in inputs:
            q=self._eq_path(g)
            if q is None:return None
            d=self._existing(q[0])['data']
            sig.append(d['recipe'] if name=='slot_relation' else d['state'])
        return canonical([role,sig])

    def _eq_proof(self,role,actual,original):
        if actual==original:return []
        a,b=self._eq_path(actual),self._eq_path(original)
        if a is None or b is None:return None
        ap,bp=a[0],b[0];ad=self._existing(ap)['data'];bd=self._existing(bp)['data']
        if ad['state']!=bd['state']:return None
        if self._existing(role)['data']['name']=='slot_relation' and ad['recipe']!=bd['recipe']:return None
        evidence=list(dict.fromkeys(a[1]+b[1]))
        if ap!=bp:
            # Every existing feedback arrival lists its earlier equivalent paths.
            later,earlier=(ap,bp) if ap>bp else (bp,ap)
            w=self.keys.get(('feedback',canonical(['return',later])))
            if w is None:return None
            d=self._existing(w)['data']
            if d['path']!=later or earlier not in d['equivalent_paths'] or d['state']!=ad['state']:return None
            evidence.append(w)
        return evidence or None

    def _eq_match(self,role,inputs,witness):
        wr,original,outputs=self.shape_by_witness[witness]
        if role!=wr or len(inputs)!=len(original) or list(inputs)==original:return None
        proofs=[]
        for a,b in zip(inputs,original):
            ev=self._eq_proof(role,a,b)
            if ev is None:return None
            proofs.append({'equivalent_input':a,'witness_input':b,'equivalence_witnesses':ev})
        return proofs

    def _eq_return(self,shape,trial,role,inputs,witness,outputs):
        proof=self._eq_match(role,inputs,witness)
        if proof is None:return None
        key=canonical([shape,trial,role,inputs,witness])
        old=self.keys.get(('equivalence_reuses',key))
        if old is not None:return old
        out=self._open_zero(canonical(['equivalent-output',key]),mode='general',accept_family='*',origin_plane=self._origin_plane(outputs[0]),shape_parent=shape)
        g=self.emit('equivalence_reuses',key,{'shape_record':shape,'equivalence_trial':trial,'applied_role':role,
            'application_inputs':list(inputs),'application_outputs':list(outputs),'relation_witness':witness,
            'equivalence_proofs':proof,'equivalence_context':out,'kind':'witnessed rooted operand substitution; not a new law or original path'})
        self._shape_source(g)
        for p in outputs:
            self._return_witnessed_resource(out,p,'witnessed equivalent operand reuse',
                binding_details={'equivalence_application':g,'relation_witness':witness},
                return_details={'equivalence_application':g,'relation_witness':witness})
        return g

    def _eq_options(self,role,inputs):
        k=self._eq_key(role,inputs)
        if k is None:return
        for w in self.eq_index.get(k,()):
            if self._eq_match(role,inputs,w) is not None:yield w,self.shape_by_witness[w][2]

    def _shape_index_witness(self,r):
        super()._shape_index_witness(r)
        w=r['gid'];info=self.shape_by_witness.get(w)
        if info is None or w in self.eq_index_seen:return
        self.eq_index_seen.add(w)
        role,inputs,outputs=info;k=self._eq_key(role,inputs)
        if k is None:return
        self.eq_index.setdefault(k,[]).append(w)
        for item in tuple(self.eq_nested_waiting.get(k,())):
            if self._eq_match(item[-2],item[-1],w) is not None:self._nested_match(item,w,outputs)
        for shape,trial,rr,aa in tuple(self.eq_shape_waiting.get(k,())):
            self._eq_return(shape,trial,rr,aa,w,outputs)

    def _shape_resolve(self,key):
        super()._shape_resolve(key)
        for shape,trial,role,inputs in self.shape_pending_trials.get(key,[]):
            k=self._eq_key(role,inputs)
            if k is None:continue
            item=(shape,trial,role,inputs)
            if item not in self.eq_shape_waiting.setdefault(k,[]):self.eq_shape_waiting[k].append(item)
            for w,outputs in self._eq_options(role,inputs):self._eq_return(shape,trial,role,inputs,w,outputs)

    def _shape_index_arrivals(self):
        super()._shape_index_arrivals()
        # Existing manual role requests can resolve through equivalent inputs.
        for key in tuple(self.shape_role_pending):
            if key in self.eq_manual_done:continue
            role,inputs=json.loads(key)
            for w,outputs in self._eq_options(role,inputs):
                self._eq_return(None,None,role,inputs,w,outputs)
                self.eq_manual_done.add(key)
            if key in self.eq_manual_done:self.shape_role_pending.pop(key,None)

    def _nested_tick(self):
        if not self.nested_queue:return False
        shape,trial,seq,parent=self.nested_queue.popleft()
        # Same existing contiguous-subexpression exploration; no precedence.
        for start in range(len(seq)):
            for stop in range(start+2,len(seq)+1):
                span=seq[start:stop]
                if None in span:break
                roles=[q for q in span if self._existing(q)['family']=='roles']
                if len(roles)>1:break
                if not roles:continue
                role=roles[0];inputs=list(span);inputs.remove(role)
                key=canonical([role,inputs]);item=(shape,trial,seq,parent,start,stop,role,tuple(inputs))
                if item not in self.nested_waiting.setdefault(key,[]):self.nested_waiting[key].append(item)
                for witness,outputs in self.shape_known_all.get(key,[]):self._nested_match(item,witness,outputs)
                k=self._eq_key(role,inputs)
                if k is not None:
                    if item not in self.eq_nested_waiting.setdefault(k,[]):self.eq_nested_waiting[k].append(item)
                    for w,outputs in self._eq_options(role,inputs):self._nested_match(item,w,outputs)
        return True

    def _nested_match(self,item,witness,outputs):
        shape,trial,seq,parent,start,stop,role,inputs=item
        if list(inputs)==self.shape_by_witness[witness][1]:
            return super()._nested_match(item,witness,outputs)
        edge=(trial,seq,start,stop,witness)
        if edge in self.nested_edges:return
        g=self._eq_return(shape,trial,role,list(inputs),witness,outputs)
        if g is None:return
        self.nested_edges.add(edge)
        if len(outputs)!=1:return
        new=seq[:start]+tuple(outputs)+seq[stop:]
        r=self.emit('nested_reuses',canonical(edge),{'shape_record':shape,'nested_trial':trial,'nested_parent':parent,
            'nested_before':list(seq),'nested_after':list(new),'nested_span':list(seq[start:stop]),'nested_witness':witness,
            'applied_role':role,'application_inputs':list(inputs),'application_outputs':list(outputs),
            'equivalence_application':g,'kind':'equivalent witnessed subexpression; no general law'})
        if len(new)==1:self.emit('nested_candidates',canonical([trial,new]),{'shape_record':shape,'nested_trial':trial,'nested_parent':r,'application_outputs':list(new),'kind':'complete witnessed reduction candidate; no general law'})
        else:self._nested_enqueue(shape,trial,new,r)

    def _seed_role_expression(self,g):
        if not super()._seed_role_expression(g):return False
        if g in self.eq_seeded:return True
        self.eq_seeded.add(g)
        original_trial=self.role_seeded[g];td=self._existing(original_trial)['data'];shape=td['shape_record']
        d=self._existing(g)['data'];role=d['applied_role'];inputs=d['application_inputs'];w=d['relation_witness'];outputs=d['application_outputs']
        # Reuse direct feedback alternatives, one changed position per trial;
        # further combinations stay in the existing relationship walker.
        # No new scheduling lane, or generation of an undiscovered path.
        for slot,original in zip(td['shape_slots'][1:],inputs):
            if self._existing(original)['family']!='paths':continue
            for alt in self.seen_by_state.get(tuple(self._existing(original)['data']['state']),()):
                if alt==original or alt not in self.address_source:continue
                config=tuple(alt if q==slot else a for q,a in zip(td['shape_slots'],[role,*inputs]))
                aa=list(config[1:]);proof=self._eq_match(role,aa,w)
                if proof is None:continue
                key=canonical([shape,list(config)])
                existed=('shape_trials',key) in self.keys
                trial=self._shape_candidate(shape,list(config),source_visit=self.source_visit,parent_trial=original_trial,advanced_slot=slot,equivalence_seed=w)
                self.shape_config_seen[shape].add(config)
                if not existed:
                    for q,source in zip(td['shape_slots'],config):self.walk_expanders.setdefault(shape,deque()).append((config,trial,q,source,None))
                # Already witnessed role application, so complete its equivalent
                # reuse now through the same nested return, not a new result rule.
                self._nested_match((shape,trial,config,None,0,len(config),role,tuple(aa)),w,outputs)
        return True

_stage18_backlog_fix4=backlog_status
def backlog_status(e):
    d=_stage18_backlog_fix4(e);d.update({'equivalence_reuses':len(e.archives['equivalence_reuses']),'equivalent_role_keys':len(e.eq_index)})
    return d

_stage18_role_status_fix4=role_status
def role_status(e):
    d=_stage18_role_status_fix4(e);d.update(backlog_status(e))
    d['equivalence_policy']='Existing full oriented-state feedback and explicit rooted path representations; literal slots require identical expanded recipe. No numerical-only or candidate equivalence.'
    return d

_stage18_sheet_fix4=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage18_sheet_fix4(e,path,gid,character);owner=d['gid'] if character else gid
    d['equivalence_history']=[{'identity':stamped_id(r),'record':r['data']} for r in e.archives['equivalence_reuses'] if owner==r['gid'] or owner in references(r)]
    return d

EMERGENCE_RULES += '20. Fix 4: reuse explicit equivalent-state feedback and witnessed path representations in compatible rooted operands. Preserve original IDs, orientation, action history and equivalence evidence. Literal action contexts require the same expanded recipe. Do not infer equivalence of unresolved expressions or distinct transformations.\n'

# Stage 20 / Fix 5: existing producer-consumer witnesses become nested
# expression associations. No arithmetic, precedence or new S/I traversal.
Stage19Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage20-fix5'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage20_fix5_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage20 (Fix 5: recursive witnessed expressions)'
FAMILIES += ('recursive_expressions',)
REF_FIELDS.update(('recursive_context','recursive_application','recursive_link','recursive_children',
                   'recursive_reduction','recursive_consumer','recursive_parent_trial','recursive_expression'))

class Engine(Stage19Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.recursive_link_cursor=0
        self.recursive_links={};self.recursive_nodes={};self.recursive_base={}
        self.recursive_pending=deque();self.recursive_seen=set()

    def _recursive_enqueue(self,node,link):
        key=(node,link)
        if key not in self.recursive_seen:
            self.recursive_seen.add(key);self.recursive_pending.append(key)

    def _recursive_node(self,application,trial,reduction=None,children=(),link=None):
        a=self._existing(application)['data'];outputs=a['application_outputs']
        if len(outputs)!=1 or self._existing(outputs[0])['family']!='paths':return None
        p=outputs[0];key=canonical([application,trial,reduction,list(children)])
        old=self.keys.get(('recursive_expressions',key))
        if old is not None:return old
        parent=self._existing(children[0])['data']['recursive_context'] if children else a['role_context']
        ctx=self._open_zero(canonical(['recursive-expression',key]),mode='expression-exploration',
            origin_plane=self._origin_plane(p),parent_zn=parent,recursive_application=application,
            recursive_parent_trial=trial,recursive_children=list(children))
        g=self.emit('recursive_expressions',key,{'recursive_context':ctx,'recursive_application':application,
            'recursive_parent_trial':trial,'recursive_reduction':reduction,'recursive_children':list(children),
            'recursive_link':link,'applied_role':a['applied_role'],'relation_witness':a['relation_witness'],
            'application_inputs':list(a['application_inputs']),'application_outputs':[p],
            'path':p,'state':list(self._existing(p)['data']['state']),
            'kind':'witnessed expression tree; only its established output is a rooted operand'})
        self._shape_source(g)
        b=self._associate(ctx,g,association_family='recursive_expressions',recursive_expression=g)
        self._return_zero(ctx,b,g,[p],'recursive witnessed expression return',recursive_expression=g)
        self._release_zero(ctx)
        # Same inherited I/S explorer, same queue and same workspace allowance.
        self.expression_queue.append({'slot':ctx,'app':g,'anchor':p,
            'spine':self._existing(p)['data']['recipe'],'turn':'','visits':[]})
        self.recursive_nodes.setdefault(application,[]).append(g)
        for witness in self.recursive_links.get(application,()):self._recursive_enqueue(g,witness)
        return g

    def _eq_path(self,g):
        r=self._existing(g);d=r['data']
        if r['family']!='recursive_expressions':return super()._eq_path(g)
        p=d['path'];a=self._existing(d['recursive_application']);ad=a['data']
        if a['family']!='role_applications' or ad['application_outputs']!=[p]:return None
        if self.shape_by_witness.get(ad['relation_witness'])!=(ad['applied_role'],ad['application_inputs'],[p]):return None
        if self._existing(p)['data']['state']!=d['state']:return None
        if d['recursive_reduction'] is not None:
            red=self._existing(d['recursive_reduction']);rd=red['data']
            if red['family']!='nested_reuses' or rd['application_outputs']!=[p] or rd['nested_after']!=[p]:return None
            if rd['nested_witness']!=ad['relation_witness'] or rd['applied_role']!=ad['applied_role']:return None
            if not all(c in rd['application_inputs'] for c in d['recursive_children']):return None
        return p,[g]

    def _eq_proof(self,role,actual,original):
        # An expression result is not the literal primitive sequence itself.
        if self._existing(role)['data']['name']=='slot_relation' and any(self._existing(g)['family']=='recursive_expressions' for g in (actual,original)):
            return None
        return super()._eq_proof(role,actual,original)

    def _shape_compose(self):
        super()._shape_compose()
        # Consume the already observed producer-consumer links in the existing
        # composition pass. Retain every link; only compatible ones execute.
        rows=self.archives['shape_composites']
        for r in rows[self.recursive_link_cursor:]:
            d=r['data'];first,second=d['shape_steps'];link=d['source_record']
            a=self._existing(first)['data'];b=self._existing(second)['data']
            if a['application_outputs']!=[link] or link not in b['application_inputs']:continue
            if self._existing(b['applied_role'])['data']['name']=='slot_relation':continue
            self.recursive_links.setdefault(first,[]).append(r['gid'])
            # The exact application already has its own independent evidence.
            if first not in self.recursive_base:
                node=self._recursive_node(first,self.role_seeded.get(first))
                if node is not None:self.recursive_base[first]=node
            for node in self.recursive_nodes.get(first,()):self._recursive_enqueue(node,r['gid'])
        self.recursive_link_cursor=len(rows)
        # One existing composition work pass also resumes one nested linkage.
        if not self.recursive_pending:return
        node,link=self.recursive_pending.popleft()
        if not self._recursive_seed(node,link):self.recursive_pending.append((node,link))

    def _recursive_seed(self,node,link):
        ld=self._existing(link)['data'];first,consumer=ld['shape_steps'];nd=self._existing(node)['data']
        if nd['recursive_application']!=first or nd['path']!=ld['source_record']:raise ValueError('Unwitnessed recursive link')
        a=self._existing(consumer)['data'];role=a['applied_role'];w=a['relation_witness'];inputs=a['application_inputs'];outputs=a['application_outputs']
        seed=self.role_seeded.get(consumer)
        if seed is None:return False
        sd=self._existing(seed)['data'];shape=sd['shape_record'];slots=sd['shape_slots']
        if any(q in self.zero_active for q in slots):return False
        # Explore each actual matching input position independently. Use earned
        # outer capacity; the child retains its own separate expression identity.
        for slot,original in zip(slots[1:],inputs):
            if original!=nd['path']:continue
            config=tuple(node if q==slot else source for q,source in zip(slots,[role,*inputs]))
            aa=list(config[1:])
            if self._eq_match(role,aa,w) is None:continue
            key=canonical([shape,list(config)]);existed=('shape_trials',key) in self.keys
            trial=self._shape_candidate(shape,list(config),source_visit=self.source_visit,parent_trial=seed,
                advanced_slot=slot,recursive_consumer=consumer,recursive_link=link,recursive_children=[node])
            self.shape_config_seen[shape].add(config)
            if not existed:
                for q,source in zip(slots,config):self.walk_expanders.setdefault(shape,deque()).append((config,trial,q,source,None))
            self._nested_match((shape,trial,config,None,0,len(config),role,tuple(aa)),w,outputs)
        return True

    def _nested_match(self,item,witness,outputs):
        super()._nested_match(item,witness,outputs)
        shape,trial,seq,parent,start,stop,role,inputs=item
        td=self._existing(trial)['data'];consumer=td.get('recursive_consumer')
        if consumer is None or start!=0 or stop!=len(seq) or len(outputs)!=1:return
        a=self._existing(consumer)['data']
        if witness!=a['relation_witness'] or role!=a['applied_role'] or outputs!=a['application_outputs']:return
        children=[q for q in inputs if self._existing(q)['family']=='recursive_expressions']
        if not children:return
        edge=(trial,seq,start,stop,witness);red=self.keys.get(('nested_reuses',canonical(edge)))
        if red is None:return
        self._recursive_node(consumer,trial,red,children,td['recursive_link'])

_stage19_backlog_fix5=backlog_status
def backlog_status(e):
    d=_stage19_backlog_fix5(e);d.update({'recursive_expressions':len(e.archives['recursive_expressions']),
        'recursive_pending':len(e.recursive_pending),'recursive_completed':sum(r['data']['recursive_reduction'] is not None for r in e.archives['recursive_expressions'])});return d

_stage19_status_fix5=role_status
def role_status(e):
    d=_stage19_status_fix5(e);d.update(backlog_status(e));return d

_stage19_sheet_fix5=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage19_sheet_fix5(e,path,gid,character);owner=d['gid'] if character else gid
    d['recursive_history']=[{'identity':stamped_id(r),'record':r['data']} for r in e.archives['recursive_expressions'] if owner==r['gid'] or owner in references(r)]
    return d

EMERGENCE_RULES += '21. Fix 5: witnessed producer-consumer links may associate a complete child expression into an existing earned parent slot. Preserve child identity, original input/output witnesses and independent local I/S context. Only established rooted outputs may be reused; do not treat unresolved expressions as values or infer general laws.\n'


# Stage 21 / Fix 6: provisional associations are reusable as hypotheses,
# never as independent path/role witnesses. Existing workspace and walker.
Stage20Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage21-fix6'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage21_fix6_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage21 (Fix 6: provisional dependency reuse)'
FAMILIES += ('provisional_expressions','provisional_resolutions')
REF_FIELDS.update(('provisional_dependencies','provisional_expression','provisional_resolution','provisional_trial','provisional_context','provisional_inputs','provisional_result','provisional_witness','provisional_parent_confirmations','provisional_parent','candidate_confirmation'))

class Engine(Stage20Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.provisional_children={}
        self.provisional_confirmations={};self.provisional_by_trial={}
        self.provisional_ready=deque();self.provisional_ready_seen=set()
        self.provisional_results={};self.provisional_reduction_cursor=0
        self.provisional_continuations=deque();self.provisional_continuation_seen=set()
        self.provisional_by_source={};self.provisional_role_trials={};self.provisional_role_seen=set()

    def _hypothesis(self,g):
        return g is not None and self._existing(g)['family'] in ('pattern_candidates','provisional_expressions')

    def _literal_hypothesis(self,g):
        return g is not None and self._existing(g)['family'] in ('paths','pattern_candidates')

    def _literal_recipe(self,g):
        r=self._existing(g);return r['data']['recipe'] if r['family']=='paths' else r['data']['candidate_recipe']

    def _provisional_register(self,g,deps):
        for q in deps:self.provisional_children.setdefault(q,[]).append(g)
        self._provisional_wake(g)

    def _provisional_wake(self,g):
        if g not in self.provisional_ready_seen:
            self.provisional_ready_seen.add(g);self.provisional_ready.append(g)

    def _provisional_notify(self,g):
        for child in self.provisional_children.get(g,()):self._provisional_wake(child)

    def _provisional_feed(self,shape,trial,g,sources):
        # A new association may be explored through its actual participants,
        # using the existing witnessed walker and already earned slot capacity.
        # No new expression size, traversal lane or mathematical target.
        if trial is None:return
        d=self._existing(shape)['data'];config=tuple(sources)
        for slot,source in zip(d['shape_slots'],config):
            if source is None:continue
            self._walk_edge(source,g,g)
            self._walk_successor(shape,config,trial,slot,source,g,g)
            # Reuse the existing source-to-slot transition as a pending continuation.
            self._provisional_queue_continuation(shape,config,trial,slot,source,g)
            if source not in self.provisional_by_source:self.provisional_by_source[source]=[]
            if g not in self.provisional_by_source[source]:
                self.provisional_by_source[source].append(g)
                for sh,cfg,tr,sl in self.provisional_role_trials.get(source,()):
                    self._provisional_queue_continuation(sh,cfg,tr,sl,source,g)

    def _provisional_queue_continuation(self,shape,config,trial,slot,source,g):
        d=self._existing(shape)['data']
        changed=tuple(g if q==slot else a for q,a in zip(d['shape_slots'],config))
        key=(shape,changed)
        if key not in self.provisional_continuation_seen:
            self.provisional_continuation_seen.add(key)
            self.provisional_continuations.append((shape,changed,trial,slot,source,g))

    def _seed_role_expression(self,g):
        if not super()._seed_role_expression(g):return False
        if g in self.provisional_role_seen:return True
        self.provisional_role_seen.add(g)
        trial=self.role_seeded[g];d=self._existing(trial)['data'];shape=d['shape_record'];config=tuple(d['shape_sources'])
        # Use a witnessed participant link to try a provisional association in
        # an already earned role input position. No predicted numeric answer.
        for slot,source in zip(d['shape_slots'],config):
            if self._existing(source)['family']=='roles':continue
            self.provisional_role_trials.setdefault(source,[]).append((shape,config,trial,slot))
            for candidate in self.provisional_by_source.get(source,()):
                self._provisional_queue_continuation(shape,config,trial,slot,source,candidate)
        return True

    def _shape_queue_join(self,shape,sources):
        if not all(self._literal_hypothesis(q) for q in sources):raise ValueError('Literal path or provisional literal required')
        key=canonical([shape,sources]);d=self._existing(shape)['data']
        if len(sources)!=len(d['shape_slots']):raise ValueError('Earned capacity required')
        if key in self.shape_join_seen:return
        deps=list(dict.fromkeys(q for q in sources if self._hypothesis(q)))
        recipe=''.join(self._literal_recipe(q) for q in sources)
        if not deps:
            super()._shape_queue_join(shape,sources)
            g=self.candidate_by_join.get(key)
            if g is not None:
                self._provisional_feed(shape,self._existing(g)['data']['shape_application'],g,sources)
            return
        self.shape_join_seen.add(key)
        trial=self.keys.get(('shape_trials',key)) or self.keys.get(('shape_trials',canonical(['manual-workspace',shape,sources])))
        ctx=self._open_zero(canonical(['provisional-join-context',key]),mode='general',accept_family='*',origin_plane=self._origin_plane(d['path']),parent_zn=self._existing(deps[0])['data']['candidate_context'],shape_parent=shape)
        g=self.emit('pattern_candidates',canonical(['literal-join',key]),{'shape_record':shape,'shape_slots':d['shape_slots'],'pattern_template':d['shape_witness'],'shape_application':trial,'binding_records':self._existing(trial)['data'].get('binding_records',[]) if trial else [],'candidate_context':ctx,'candidate_inputs':list(sources),'candidate_components':list(sources),'candidate_recipe':recipe,'original_components':d['shape_components'],'provisional_dependencies':deps,'kind':'provisional literal merger using previous provisional associations','status':'provisional'})
        self.candidate_by_join[key]=g;self.candidate_by_recipe.setdefault(recipe,[]).append(g)
        self._shape_source(g)
        b=self._associate(ctx,g,association_family='pattern_candidates');self._return_zero(ctx,b,g,[],'provisional literal dependency return');self._release_zero(ctx)
        self._provisional_register(g,deps)
        if recipe not in self.paths:self.shape_unseen_joins.setdefault(recipe,[]).append((shape,list(sources),key))
        self._provisional_feed(shape,trial,g,sources)

    def _shape_observed_join(self,shape,sources,key,recipe):
        g=self.candidate_by_join.get(key)
        if g is not None:
            deps=self._existing(g)['data'].get('provisional_dependencies',[])
            if any(q not in self.provisional_confirmations for q in deps):return
            if g in self.candidate_confirmed:return
        super()._shape_observed_join(shape,sources,key,recipe)
        if g is not None and g in self.candidate_confirmed:
            path=self.paths[recipe];merger=self.keys[('shape_merges',canonical(['substitution',key]))]
            conf=self.keys[('pattern_confirmations',canonical([g,path,merger]))]
            self.provisional_confirmations[g]=conf
            self._provisional_notify(g)

    def _shape_witness_trial(self,shape,sources,trial):
        if all(self._literal_hypothesis(q) for q in sources):
            self._shape_queue_join(shape,sources);return
        deps=list(dict.fromkeys(q for q in sources if self._hypothesis(q)))
        if not deps:return super()._shape_witness_trial(shape,sources,trial)
        # A role/whole expression can carry hypotheses without claiming a result.
        if None not in sources and any(self._existing(q)['family']=='roles' for q in sources):
            key=canonical([shape,trial,sources]);g=self.keys.get(('provisional_expressions',key))
            if g is not None:return
            ctx=self._open_zero(canonical(['provisional-expression-context',key]),mode='general',accept_family='*',origin_plane=self._origin_plane(self._existing(shape)['data']['path']),parent_zn=self._existing(deps[0])['data'].get('candidate_context',self._existing(deps[0])['data'].get('provisional_context')),shape_parent=shape)
            g=self.emit('provisional_expressions',key,{'shape_record':shape,'shape_slots':self._existing(shape)['data']['shape_slots'],'provisional_trial':trial,'provisional_context':ctx,'provisional_inputs':list(sources),'provisional_dependencies':deps,'kind':'unresolved role expression carrying provisional associations; no supplied result','status':'provisional'})
            self.provisional_by_trial[trial]=g;self._shape_source(g)
            b=self._associate(ctx,g,association_family='provisional_expressions');self._return_zero(ctx,b,g,[],'provisional expression return');self._release_zero(ctx)
            self._provisional_register(g,deps)
            # Explore as a symbolic association only; verified outputs are separate records.
            self._provisional_feed(shape,trial,g,sources)
            return
        super()._shape_witness_trial(shape,sources,trial)

    def _provisional_resume(self,g):
        r=self._existing(g);d=r['data'];deps=d.get('provisional_dependencies',[])
        if r['family']=='pattern_candidates':
            if g in self.candidate_confirmed or any(q not in self.provisional_confirmations for q in deps):return
            recipe=d['candidate_recipe']
            if recipe in self.paths:self._shape_observed_join(d['shape_record'],d['candidate_inputs'],canonical([d['shape_record'],d['candidate_inputs']]),recipe)
            return
        # Do not flatten a role expression into a literal path. Each separately
        # witnessed result supplies a new branch, retaining all alternatives.
        choices=[]
        for q in d['provisional_inputs']:
            if not self._hypothesis(q):choices.append([q]);continue
            if self._existing(q)['family']=='pattern_candidates':
                if q not in self.provisional_confirmations:return
                choices.append([q]);continue
            options=self.provisional_results.get(q,[])
            if not options:return
            choices.append(options)
        # Existing expression enumeration, not a numerical calculation or new counter.
        configs=[()]
        for options in choices:configs=[prefix+(q,) for prefix in configs for q in options]
        for config in configs:self._nested_enqueue(d['shape_record'],d['provisional_trial'],config,g)

    def _shape_compose(self):
        super()._shape_compose()
        # Existing composition pass resumes a witnessed pending continuation.
        if self.provisional_continuations:
            shape,config,trial,slot,source,g=self.provisional_continuations.popleft()
            if any(q in self.zero_active for q in self._existing(shape)['data']['shape_slots']):
                self.provisional_continuations.append((shape,config,trial,slot,source,g))
            else:
                self._shape_candidate(shape,list(config),source_visit=self.source_visit,parent_trial=trial,advanced_slot=slot,walk_from=source,walk_to=g,walk_witness=g,provisional_parent=g)
        # Resume pending work within the existing composition pass, not a new scheduler.
        if self.provisional_ready:
            g=self.provisional_ready.popleft();self.provisional_ready_seen.remove(g);self._provisional_resume(g)
        rows=self.archives['nested_reuses']
        for r in rows[self.provisional_reduction_cursor:]:
            d=r['data'];g=self.provisional_by_trial.get(d['nested_trial'])
            if g is None:continue
            outputs=d['application_outputs']
            if len(outputs)!=1 or d['nested_after']!=outputs or self._existing(outputs[0])['family']!='paths':continue
            p=outputs[0];key=canonical([g,r['gid'],p]);deps=self._existing(g)['data']['provisional_dependencies']
            # Recover the precise initial sequence of this witnessed reduction,
            # not all alternative resolutions of its dependencies.
            parent=r['gid'];first=None
            while parent is not None and self._existing(parent)['family']=='nested_reuses':
                first=self._existing(parent)['data'];parent=first['nested_parent']
            if first is None:continue
            initial=first['nested_before'];original=self._existing(g)['data']['provisional_inputs'];confs=[]
            if len(initial)!=len(original):continue
            for q,actual in zip(original,initial):
                if not self._hypothesis(q):continue
                if q in self.provisional_confirmations and actual==q:confs.append(self.provisional_confirmations[q])
                elif actual in self.provisional_results.get(q,[]):confs.append(actual)
                else:break
            if len(confs)!=sum(self._hypothesis(q) for q in original):continue
            rr=self.emit('provisional_resolutions',key,{'provisional_expression':g,'provisional_trial':d['nested_trial'],'provisional_result':p,'path':p,'provisional_witness':r['gid'],'provisional_dependencies':deps,'provisional_parent_confirmations':confs,'provisional_inputs':initial,'kind':'witnessed role expression reduction after provisional dependencies; no new law'})
            self._shape_source(rr)
            self.provisional_results.setdefault(g,[])
            if rr not in self.provisional_results[g]:self.provisional_results[g].append(rr);self._provisional_notify(g)
            ctx=self._existing(g)['data']['provisional_context'];b=self._associate(ctx,rr,association_family='provisional_resolutions');self._return_zero(ctx,b,rr,[p],'independent witnessed resolution',provisional_expression=g);self._release_zero(ctx)
        self.provisional_reduction_cursor=len(rows)

    def _manual_bind(self,slot,source):
        if not self._hypothesis(source):return super()._manual_bind(slot,source)
        self._validate_binding(slot,source)
        b=self._associate(slot,source,association_family=self._existing(source)['family'])
        self._return_zero(slot,b,source,[],'provisional association; referenced paths are evidence only');return b

    # A resolution is an explicit verified representation, unlike the candidate.
    def _eq_path(self,g):
        r=self._existing(g)
        if r['family']=='pattern_candidates':
            c=self.provisional_confirmations.get(g)
            if c is None:return None
            p=self._existing(c)['data']['candidate_path']
            if self._existing(p)['data']['recipe']!=r['data']['candidate_recipe']:return None
            return p,[g,c]
        if r['family']=='provisional_resolutions':return r['data']['path'],[g,r['data']['provisional_witness']]
        return super()._eq_path(g)

    def _eq_proof(self,role,actual,original):
        if self._existing(role)['data']['name']=='slot_relation' and any(self._existing(g)['family']=='provisional_resolutions' for g in (actual,original)):return None
        return super()._eq_proof(role,actual,original)

_stage20_backlog=backlog_status
def backlog_status(e):
    d=_stage20_backlog(e);d.update({'chained_literal_candidates':sum(bool(r['data'].get('provisional_dependencies')) for r in e.archives['pattern_candidates']),'provisional_role_expressions':len(e.archives['provisional_expressions']),'provisional_role_resolutions':len(e.archives['provisional_resolutions']),'provisional_pending_work':len(e.provisional_ready),'provisional_continuations':len(e.provisional_continuations)});return d
_stage20_status=role_status
def role_status(e):
    d=_stage20_status(e);d.update(backlog_status(e));return d
_stage20_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage20_sheet(e,path,gid,character);owner=d['gid'] if character else gid
    d['provisional_dependency_history']=[{'identity':stamped_id(r),'record':r['data']} for family in ('pattern_candidates','pattern_confirmations','provisional_expressions','provisional_resolutions') for r in e.archives[family] if owner==r['gid'] or owner in references(r)]
    return d
EMERGENCE_RULES += '22. Fix 6: provisional literal and role expressions may be associated and explored through earned slots. Keep every dependency; do not index hypotheses as paths or independent role witnesses. Literal confirmation requires an independently explored path and confirmed dependencies; role expression resolutions require actual existing witnesses. Preserve the original hypothesis and all alternatives.\n'


# Stage 22: Fix 7. Use the already-earned master counter's literal units
# to grant existing workspace passes. No independent mathematical counter,
# new priority ranking, role interpreter, or modification of S/I progression.
Stage21Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage22-fix7-earned'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage22_fix7_earned_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage22 (Fix 7 revision: earned I/S allowances)'
FAMILIES += ('work_allowances',)
REF_FIELDS.update(('allowance_visit','allowance_counter','allowance_master','allowance_path','allowance_ray','allowance_action_paths','allowance_action_executions','allowance_orientation'))

class Engine(Stage21Engine):
    def _workspace_pass(self,local_paths=False):
        if not local_paths:
            # Explicit user catch-up budget remains a count of base work passes.
            return super()._workspace_pass(local_paths=False)
        visit=self._existing(self.source_visit)
        if visit['family']!='work' or visit['data']['kind']!='orientation_visit':
            raise ValueError('An actual master orientation witness is required')
        counter=self._existing(self.counters[self.ordered_units])
        units=counter['data']['units']
        if counter['family']!='counter' or units!=self.ordered_units or set(units)-{'1'}:
            raise ValueError('Earned master counter witness mismatch')
        path=counter['data']['path']
        if self._existing(path)['data']['recipe']!=units.replace('1','S'):
            raise ValueError('Counter path witness mismatch')
        # The orientation visit itself is an existing ray witness. At zero
        # use its actual I ancestry; after S emerges use its directional S
        # ancestry, retaining the existing per-S-unit allowance policy.
        ray=self._existing(visit['data']['path'])
        if ray['family']!='paths' or ray['data']['state']!=visit['data']['state']:
            raise ValueError('Orientation ray witness mismatch')
        if getattr(self,'archive_capacity_enabled',False):
            action_paths=[];action_executions=[];seen=set()
            for anchor in visit['data']['source_paths']:
                cursor=self._existing(anchor);branch=[]
                while cursor['data']['action'] in ('I','S'):
                    action=cursor['data']['action'];execution=self._existing(cursor['data']['execution']);parent=self._existing(cursor['data']['parent'])
                    if (execution['family']!='primitives' or execution['data']['action']!=action
                            or execution['data']['before']!=parent['data']['state']
                            or execution['data']['after']!=cursor['data']['state']
                            or cursor['data']['recipe']!=parent['data']['recipe']+action):
                        raise ValueError('Allowance requires a witnessed primitive transition')
                    branch.append((cursor['gid'],execution['gid']));cursor=parent
                for pg,eg in reversed(branch):
                    if eg not in seen:
                        seen.add(eg);action_paths.append(pg);action_executions.append(eg)
            ceiling=len(self.sheet_master_returns)
            if len(action_paths)>ceiling:raise ValueError('Missing master resource imprint')
            tokens=''.join(self._existing(g)['data']['action'] for g in action_paths)
            for g in action_paths:super()._workspace_pass(local_paths=True)
            self.emit('work_allowances',str(visit['gid']),{
                'allowance_visit':visit['gid'],'allowance_counter':counter['gid'],
                'allowance_master':self.master_identity,'allowance_path':path,
                'allowance_ray':ray['gid'],'allowance_orientation':self.keys[('orientations',ray['data']['state'][0])],
                'allowance_action_paths':action_paths,'allowance_action_executions':action_executions,
                'earned_units':units,'earned_actions':tokens,'completed_tokens':tokens,
                'master_resource_ceiling':ceiling,'kind':'cumulative witnessed I/S workspace passes; master resource ceiling'})
            return
        # Prior replay policy only; new activation uses both ancestries above.
        action='S' if units else 'I'
        cursor=ray
        action_paths=[]
        action_executions=[]
        while cursor['data']['action']==action:
            execution=self._existing(cursor['data']['execution'])
            parent=self._existing(cursor['data']['parent'])
            if (execution['family']!='primitives' or execution['data']['action']!=action
                    or execution['data']['before']!=parent['data']['state']
                    or execution['data']['after']!=cursor['data']['state']
                    or cursor['data']['recipe']!=parent['data']['recipe']+action):
                raise ValueError('Allowance requires a witnessed primitive transition')
            action_paths.append(cursor['gid'])
            action_executions.append(execution['gid'])
            cursor=parent
        action_paths.reverse();action_executions.reverse()
        tokens=''.join(self._existing(g)['data']['action'] for g in action_paths)
        if units:
            if tokens!=units.replace('1','S'):
                raise ValueError('Directional S ancestry disagrees with earned counter')
        elif tokens!=ray['data']['recipe'] or any(ray['data']['state'][1:]):
            raise ValueError('Zero allowance must use literal I ancestry')
        orientation=self.keys[('orientations',ray['data']['state'][0])]
        completed=''
        for g in action_paths:
            super()._workspace_pass(local_paths=True)
            completed+=self._existing(g)['data']['action']
        self.emit('work_allowances',str(visit['gid']),{
            'allowance_visit':visit['gid'],'allowance_counter':counter['gid'],
            'allowance_master':self.master_identity,'allowance_path':path,
            'allowance_ray':ray['gid'],'allowance_orientation':orientation,
            'allowance_action_paths':action_paths,'allowance_action_executions':action_executions,
            'earned_units':units,'earned_actions':tokens,'completed_tokens':completed,
            'kind':'existing workspace pass per witnessed I action at zero or directional S action after successor emergence' })

_stage21_backlog_fix7=backlog_status
def backlog_status(e):
    d=_stage21_backlog_fix7(e)
    rows=e.archives['work_allowances']
    d['counter_allowance_visits']=len(rows)
    d['counter_allowance_passes']=sum(len(r['data']['completed_tokens']) for r in rows) # host reporting only
    d['last_counter_allowance']=rows[-1]['data'] if rows else None
    return d

_stage21_status_fix7=role_status
def role_status(e):
    d=_stage21_status_fix7(e);d.update(backlog_status(e))
    d['expression_schedule']='Witnessed I ancestry at zero and directional S ancestry after successor emergence grant workspace passes; no unearned allowance; explicit catchup budget unchanged.'
    return d

_stage21_sheet_fix7=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage21_sheet_fix7(e,path,gid,character);owner=d['gid'] if character else gid
    d['work_allowance_history']=[{'identity':stamped_id(r),'record':r['data']} for r in e.archives['work_allowances'] if owner==r['gid'] or owner in references(r)]
    return d

_stage21_master_fix7=master_sheet
def master_sheet(e):
    d=_stage21_master_fix7(e);b=backlog_status(e)
    d['work_allowance']={k:b[k] for k in ('counter_allowance_visits','counter_allowance_passes','last_counter_allowance')}
    return d

EMERGENCE_RULES += '23. Fix 7: at each witnessed master orientation visit, grant one existing workspace pass per witnessed I action at zero, and per witnessed directional S action after successor emergence. Genesis has no unearned allowance. Do not change the master I/S order or rank mathematical relationships. Manual catchup keeps its explicit base-pass budget. This is a user-authorised allowance policy, not a learned optimiser.\n'


# Stage 23, Fix 8: compare independently executed equivalent rooted routes.
# No route removes an original or changes the master cycle. Only witnessed
# rooted states (including orientation) can support this local alternative.
Stage22Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage23-fix8'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage23_fix8_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage23 (Fix 8: witnessed route learning)'
FAMILIES += ('route_comparisons','route_reuses')
REF_FIELDS.update(('route_long','route_short','route_feedback','route_long_actions',
                   'route_short_actions','route_unmatched_actions','route_comparison',
                   'route_original_context','route_context','route_pattern','route_binding'))

class Engine(Stage22Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.route_feedback_cursor=0
        self.route_ancestry={}
        self.routes_by_long={}
        self.route_contexts_by_anchor={}
        self.route_context_cursor=0
        self.route_reuse_seen=set()

    def _route_actions(self,g):
        # The cost is a sequence of actual primitive execution witnesses,
        # not a host-generated number or a guessed travel time.
        if g in self.route_ancestry:return self.route_ancestry[g]
        r=self._existing(g);d=r['data'];back=[]
        while d.get('parent') is not None:
            x=self._existing(d['execution']);p=self._existing(d['parent'])
            if (r['family']!='paths' or x['family']!='primitives' or p['family']!='paths'
                    or x['data']['action']!=d['action'] or x['data']['before']!=p['data']['state']
                    or x['data']['after']!=d['state'] or d['recipe']!=p['data']['recipe']+d['action']):
                raise ValueError('Route comparison needs actual primitive ancestry')
            back.append(x['gid']);r=p;d=r['data']
        if r['gid']!=self.paths['']:raise ValueError('Route is not rooted at Z0')
        result=tuple(reversed(back));self.route_ancestry[g]=result;return result

    def _route_reuse(self,context,comparison):
        key=(context,comparison)
        if key in self.route_reuse_seen:return
        c=self._existing(context)['data'];d=self._existing(comparison)['data']
        if c['pattern_anchor']!=d['route_long'] or c['pattern_context'] is None:return
        identity=c['pattern_source'];anchor=d['route_short']
        # Every original branch remains scheduled. If the shorter anchor has
        # already been introduced for this pattern, reuse its existing context.
        pattern_key=canonical([identity,anchor])
        existing=self.keys.get(('pattern_contexts',pattern_key))
        if existing is None:
            slot=self._open_zero(canonical(['pattern-exploration',identity,anchor]),
                mode='expression-exploration',origin_plane=self._origin_plane(anchor),
                parent_zn=c['pattern_context'],expression_parent=identity,expression_anchor=anchor,
                pattern_source=identity,master_identity=self.master_identity,route_comparison=comparison)
            existing=self.emit('pattern_contexts',pattern_key,{'master_identity':self.master_identity,
                'pattern_source':identity,'pattern_occurrences':c['pattern_occurrences'],
                'pattern_anchor':anchor,'pattern_context':slot,'pattern_parent_context':c['pattern_context'],
                'route_comparison':comparison,'route_original_context':context,
                'kind':'alternative rooted route from witnessed comparison; original exploration retained'})
            self.pattern_context_by_slot[slot]=existing
            self.expression_queue.append({'slot':slot,'app':identity,'anchor':anchor,
                'spine':self._existing(anchor)['data']['recipe'],'turn':'','visits':[]})
        else:slot=self._existing(existing)['data']['pattern_context']
        if slot is None or slot in self.zero_active:return
        b=self._associate(slot,comparison,association_family='route_comparisons',pattern_context=existing)
        self._return_zero(slot,b,comparison,[anchor],'witnessed alternative route return',pattern_context=existing,route_comparison=comparison)
        self._release_zero(slot)
        g=self.emit('route_reuses',canonical(list(key)),{'route_comparison':comparison,
            'route_original_context':context,'route_context':existing,'route_pattern':identity,
            'route_long':d['route_long'],'route_short':anchor,'route_binding':b,
            'pattern_context':slot,'kind':'alternative rooted route associated and returned; no original branch removed'})
        self.route_reuse_seen.add(key);self._shape_source(g)

    def _learn_routes(self):
        # Only original feedback supplies comparison evidence, never another
        # candidate comparison. Consume the same existing digestion pass.
        rows=self.archives['feedback'];stop=len(rows)
        for r in rows[self.route_feedback_cursor:stop]:
            d=r['data']
            if d.get('kind')!='return':continue
            p=d['path'];a=self._existing(p)['data']
            for q in d['equivalent_paths']:
                b=self._existing(q)['data']
                if a['state']!=b['state'] or a['state']!=d['state']:continue
                aa=self._route_actions(p);bb=self._route_actions(q)
                # Pair off existing action occurrences. An unmatched tail is
                # evidence of strictly more primitive transitions, not a
                # claimed wall-clock speedup or general mathematical rule.
                ia,ib=iter(aa),iter(bb);left=next(ia,None);right=next(ib,None)
                while left is not None and right is not None:
                    left=next(ia,None);right=next(ib,None)
                if left is None and right is None:continue
                if left is None:long,short,la,sa,tail=q,p,bb,aa,(right,*ib)
                else:long,short,la,sa,tail=p,q,aa,bb,(left,*ia)
                key=canonical([long,short])
                if ('route_comparisons',key) in self.keys:continue
                g=self.emit('route_comparisons',key,{'route_long':long,'route_short':short,
                    'route_feedback':r['gid'],'state':d['state'],
                    'route_long_actions':list(la),'route_short_actions':list(sa),
                    'route_unmatched_actions':list(tail),
                    'kind':'independently witnessed equal rooted state with fewer primitive transitions',
                    'scope':'local rooted route alternative; not a universal substitution or wall-clock ranking'})
                self.routes_by_long.setdefault(long,[]).append(g)
                self._shape_source(g)
                for ctx in self.route_contexts_by_anchor.get(long,()):self._route_reuse(ctx,g)
        self.route_feedback_cursor=stop
        # Existing inherited contexts (including alternatives) may use newly
        # available comparisons. Snapshot keeps new descendants for next pass.
        rows=self.archives['pattern_contexts'];stop=len(rows)
        for r in rows[self.route_context_cursor:stop]:
            d=r['data'];p=d['pattern_anchor']
            if p is None or d['pattern_context'] is None:continue
            self.route_contexts_by_anchor.setdefault(p,[]).append(r['gid'])
            for g in self.routes_by_long.get(p,()):self._route_reuse(r['gid'],g)
        self.route_context_cursor=stop

    def _digest_traversals(self):
        super()._digest_traversals()
        if self.zn_enabled and self.shape_enabled:self._learn_routes()

_stage22_backlog_fix8=backlog_status
def backlog_status(e):
    d=_stage22_backlog_fix8(e)
    d.update({'route_comparisons':len(e.archives['route_comparisons']),
              'route_reuses':len(e.archives['route_reuses']),
              'route_feedback_pending':len(e.archives['feedback'])-e.route_feedback_cursor,
              'route_contexts_pending':len(e.archives['pattern_contexts'])-e.route_context_cursor})
    return d

_stage22_master_fix8=master_sheet
def master_sheet(e):
    d=_stage22_master_fix8(e);d['route_learning']={k:v for k,v in backlog_status(e).items() if k.startswith('route_')}
    d['optimisation_authority']='Witnessed rooted route alternatives only; original master and descendant branches retained.'
    return d

_stage22_sheet_fix8=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage22_sheet_fix8(e,path,gid,character);owner=d['gid'] if character else gid
    d['route_learning_history']=[{'identity':stamped_id(r),'record':r['data']} for f in ('route_comparisons','route_reuses')
        for r in e.archives[f] if owner==r['gid'] or owner in references(r)]
    d['optimisation_authority']='Witnessed rooted alternative routes only; no authority to discard or replace original searches.'
    return d

EMERGENCE_RULES += '24. Fix 8: compare actual equivalent rooted paths using their witnessed primitive execution sequences. Return strictly shorter witnessed alternatives through Z0 into existing pattern exploration, retaining original routes and unfinished work. No inferred equivalence across different orientations, general cost formula, automatic wall-clock ranking or master traversal replacement. Counter allowances are earned resources used by the user-authorised architecture.\n'


# Stage 24: expose the engine's own recorded activities to its existing Z0/role system.
# No source-code execution, rewrite authority, or replacement of supported functions.
Stage23Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage24-fix9-self'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage24_fix9_self_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage24 (Fix 9: operational self-association)'
FAMILIES += ('operational_patterns',)
REF_FIELDS.update(('operation_pattern','operation_role','operation_occurrences',
                   'operation_return','operation_binding','operation_inputs','operation_outputs'))

class Engine(Stage23Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.operation_cursor=0
        self.operation_pending=deque()
        self.operation_witnesses={}

    def _traversal_observation(self,r):
        d=r['data'];f=r['family']
        # Registration bookkeeping is not independent evidence for itself.
        if d.get('operation_registration'):return None
        if f=='zero_releases' and self._existing(d['binding_record'])['data'].get('operation_registration'):return None
        base=super()._traversal_observation(r)
        if base is not None:return base
        # Make previously unrepresented actual activities available to the same
        # exact traversal recogniser. No inferred outputs or synthetic runs.
        ctx=None
        if f=='shape_splits':
            kind='operation:split';ins=[d['path']];outs=d['shape_components'];ctx=r['gid']
        elif f=='work_allowances':
            kind='operation:counter allowance';ins=[d['allowance_ray'],d['allowance_counter']];outs=d['allowance_action_executions'];ctx=d['allowance_master']
        elif f=='route_reuses':
            kind='operation:alternative route';ins=[d['route_long'],d['route_comparison']];outs=[d['route_short']];ctx=d['pattern_context']
        elif f=='shape_trials' and d.get('walk_witness') is not None:
            kind='operation:relationship search';ins=[d['walk_from'],d['walk_witness']];outs=[d['walk_to']];ctx=d['shape_record']
        else:return None
        # Split and search traces are observations, not mathematical laws.
        return {'traversal_event':r['gid'],'traversal_context':ctx,'traversal_inputs':ins,
                'traversal_outputs':outs,'traversal_witness':None,
                'traversal_participants':sorted({r['gid'],*ins,*outs,*([ctx] if ctx is not None else [])}),
                'kind':kind,'scope':'recorded operational activity; no inferred function'}

    def _learn_operations(self):
        rows=self.archives['traversal_patterns'];stop=len(rows)
        for r in rows[self.operation_cursor:stop]:
            d=r['data']
            if d.get('pattern_identity') is not None:continue # same existing exact identity
            first,repeat=(self._existing(d[k]) for k in ('pattern_first','pattern_repeat'))
            a,b=first['data'],repeat['data']
            if a['traversal_event']==b['traversal_event']:continue
            # Re-read both original activities through the same observer. This
            # is evidence validation, not a fresh invocation of the host function.
            if self._traversal_observation(self._existing(a['traversal_event']))!=a:raise ValueError('Original operational witness mismatch')
            if self._traversal_observation(self._existing(b['traversal_event']))!=b:raise ValueError('Repeated operational witness mismatch')
            kind=a['kind'];ins=a['traversal_inputs'];outs=a['traversal_outputs']
            if (kind,ins,outs)!=(b['kind'],b['traversal_inputs'],b['traversal_outputs']):raise ValueError('Operational pattern mismatch')
            name='self:'+kind
            self.role(name,r['gid'],'Repeated actual operational trace; exact witnessed associations only')
            role=self.roles[name]
            # Root imprint plus existing role registration. If Z0 is occupied
            # by a manual association, keep the return pending instead of overwriting it.
            self.operation_pending.append((r['gid'],role))
        self.operation_cursor=stop
        for _ in range(len(self.operation_pending)):
            if self.master_identity in self.zero_active:break
            pattern,role=self.operation_pending.popleft()
            d=self._existing(pattern)['data'];a=self._existing(d['pattern_first'])['data']
            ins=list(a['traversal_inputs']);outs=list(a['traversal_outputs'])
            binding=self._associate(self.master_identity,pattern,association_family='traversal_patterns',operation_registration=True,operation_role=role)
            ret=self._return_zero(self.master_identity,binding,pattern,[],'operational pattern return to Z0',operation_registration=True,operation_role=role)
            self._release_zero(self.master_identity)
            # The role is available for exploration even when its original
            # operation has no path output. Existing evaluator only executes
            # exact path-valued associations here, never side-effectful host calls.
            usable=bool(ins and outs) and all(self._existing(q)['family']=='paths' for q in ins+outs)
            g=self.emit('operational_patterns',str(pattern),{'master_identity':self.master_identity,'operation_pattern':pattern,
                'operation_role':role,'operation_occurrences':[d['pattern_first'],d['pattern_repeat']],
                'operation_inputs':ins,'operation_outputs':outs,'operation_binding':binding,'operation_return':ret,
                'kind':a['kind'],'exact_path_reuse':usable,'scope':'observed repeated activity; no host function replacement authority'})
            self._shape_source(g);self._shape_source(role)
            self._walk_edge(role,g,g);self._walk_edge(g,pattern,g)
            for q in dict.fromkeys(ins+outs):
                self._shape_source(q);self._walk_edge(g,q,g)
            if usable:
                self.operation_witnesses[g]=(role,ins,outs)
                key=canonical([role,ins]);self.shape_known.setdefault(key,(g,outs));self.shape_known_all.setdefault(key,[]).append((g,outs));self.shape_by_witness[g]=(role,ins,outs)
                self._shape_resolve(key)
                for item in tuple(self.nested_waiting.get(key,())):self._nested_match(item,g,outs)
                # Existing role return and expression-seed queue; no new scheduler.
                self._strict_role_return(role,ins,g,outs)
                app=self.keys['role_applications',canonical(['strict-witness',role,ins,g])]
                if app not in self.role_seed_seen:
                    self.role_seed_seen.add(app);self.role_seed_pending.append(app)

    def _digest_traversals(self):
        super()._digest_traversals()
        if self.zn_enabled and self.shape_enabled and self.role_enabled:self._learn_operations()

    def _eq_proof(self,role,actual,original):
        if self._existing(role)['data'].get('name','').startswith('self:'):
            return [] if actual==original else None
        return super()._eq_proof(role,actual,original)

_stage23_backlog=backlog_status
def backlog_status(e):
    d=_stage23_backlog(e);d.update({'operational_patterns':len(e.archives['operational_patterns']),
        'operational_roles':sum(n.startswith('self:') for n in e.roles),'operational_exact_witnesses':len(e.operation_witnesses),
        'operational_returns_pending':len(e.operation_pending)})
    return d

_stage23_role_status=role_status
def role_status(e):
    d=_stage23_role_status(e)
    d['self_operation_roles']={n:g for n,g in e.roles.items() if n.startswith('self:')}
    d['self_operation_exact_witnesses']=len(e.operation_witnesses)
    return d

_stage23_master=master_sheet
def master_sheet(e):
    d=_stage23_master(e);d['self_operations']={k:v for k,v in backlog_status(e).items() if k.startswith('operational_')}
    d['self_operation_roles']={n:g for n,g in e.roles.items() if n.startswith('self:')}
    d['operational_replacement_authority']='None; observed roles and exact associations only.'
    return d

_stage23_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage23_sheet(e,path,gid,character);owner=d['gid'] if character else gid
    d['operational_history']=[{'identity':stamped_id(r),'record':r['data']} for r in e.archives['operational_patterns'] if owner==r['gid'] or owner in references(r)]
    return d

EMERGENCE_RULES += '25. Fix 9: expose recorded operational activities to existing traversal recognition; return exact repeated patterns to the Z0 character sheet and roles. Exact path associations may reuse the existing role evaluator. No autonomous host-code rewriting or authority to replace supported functions. Registration bookkeeping is not independent evidence.\n'


# Stage 25: typed operational structure, across identities, through existing Z0.
# Structural signatures are supplied recognition wiring, not learned Python code.
Stage24Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage25-fix9-core'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage25_fix9_core_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage25 (Fix 9: typed core self-association)'
FAMILIES += ('core_functions','core_observations','core_patterns','core_witnesses')
REF_FIELDS.update(('core_function','core_events','core_context','core_inputs','core_outputs','core_proof',
                   'core_first','core_repeat','core_pattern','core_role','core_binding','core_return','core_release',
                   'core_observation','core_occurrence'))

class Engine(Stage24Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.core_cursor=0
        self.core_first={}
        self.core_pending=deque()
        self.core_witnesses={}
        self.core_instances=set()
        self.core_registered={}
        self.core_waiting={}
        self.core_registering=False

    def _associate(self,slot,source,**details):
        if self.core_registering:details['operation_registration']=True
        return super()._associate(slot,source,**details)

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        if self.core_registering:details['operation_registration']=True
        return super()._return_zero(slot,binding,source,paths,mode,**details)

    def _core_is_registration(self,r):
        d=r['data']
        # Only registration events are excluded. Later real associations
        # involving a core pattern or function are eligible exploration.
        return bool(d.get('operation_registration'))

    def _core_trace(self,r):
        if self._core_is_registration(r):return None
        d=r['data']
        # A completed association/return/release is a real memory cycle. The
        # returned source remains the same record, not a fabricated new value.
        if r['family']=='zero_releases':
            b=self._existing(d['binding_record']);s=b['data']['source_record'];ctx=d['slot_record']
            ret=self.keys.get(('zero_returns',str(b['gid'])))
            if ret is None or not b['gid']<ret<r['gid']:return None
            t=self._existing(ret);td=t['data']
            if self._core_is_registration(b) or self._core_is_registration(t):return None
            if (td['slot_record'],td['binding_record'],td['source_record'])!=(ctx,b['gid'],s):return None
            if b['data']['slot_record']!=ctx or self._core_is_registration(self._existing(s)):return None
            return ('association-return-release',[b['gid'],ret,r['gid']],ctx,[s],[s],ret)
        # Existing observation adapters, including search, steps, turns, split,
        # allowance and reuse; no inferred execution of the host functions.
        if r['family']!='traversals':return None
        orig=self._existing(d['traversal_event'])
        if self._core_is_registration(orig):return None
        if orig['family']=='zero_releases' and self._core_is_registration(self._existing(orig['data']['binding_record'])):return None
        ins=d['traversal_inputs'];outs=d['traversal_outputs']
        if any(self._core_is_registration(self._existing(q)) for q in ins+outs):return None
        return (d['kind'],[orig['gid'],r['gid']],d['traversal_context'],ins,outs,d['traversal_witness'])

    def _core_signature(self,kind,ctx,ins,outs,proof):
        # Canonical local names preserve aliasing/order/types but not the global
        # IDs. Matching signatures is a hypothesis about structure, not proof
        # that the same transformation works on an unobserved operand.
        names={}
        def token(q):
            if q is None:return None
            if q not in names:names[q]=len(names)
            return [self._existing(q)['family'],names[q]]
        return [kind,token(ctx),[token(q) for q in ins],[token(q) for q in outs],token(proof)]

    def _core_index_witness(self,pattern,role,occ,seed=False):
        d=self._existing(occ)['data'];ins=d['core_inputs'];outs=d['core_outputs']
        # Empty outputs are evidence only. Existing expression grammar treats
        # roles as operators; role-as-operand remains an unresolved structure.
        if not ins or not outs:return
        # Keep exact path-only applications on the existing Stage 24 route.
        if all(self._existing(q)['family']=='paths' for q in ins+outs):return
        key=canonical([pattern,ins,outs])
        if ('core_witnesses',key) in self.keys:return
        g=self.emit('core_witnesses',key,{'core_pattern':pattern,'core_role':role,'core_occurrence':occ,
            'core_inputs':ins,'core_outputs':outs,'master_identity':self.master_identity,
            'kind':'exact typed record recall; not a new host execution or an unseen-input rule'})
        self.core_witnesses[g]=(role,ins,outs)
        for q in dict.fromkeys([g,role,*ins,*outs]):
            self._shape_source(q);self._walk_edge(g,q,g)
        k=canonical([role,ins]);self.shape_known.setdefault(k,(g,outs));self.shape_known_all.setdefault(k,[]).append((g,outs));self.shape_by_witness[g]=(role,ins,outs)
        self._shape_resolve(k)
        for item in tuple(self.nested_waiting.get(k,())):self._nested_match(item,g,outs)
        if seed:
            self._strict_role_return(role,ins,g,outs)
            app=self.keys['role_applications',canonical(['strict-witness',role,ins,g])]
            if app not in self.role_seed_seen:self.role_seed_seen.add(app);self.role_seed_pending.append(app)

    def _core_publish_occurrence(self,pattern,role,occ,seed=False):
        for q in (occ,pattern,role):self._shape_source(q);self._walk_edge(occ,q,occ)
        for q in dict.fromkeys(self._existing(occ)['data']['core_inputs']+self._existing(occ)['data']['core_outputs']):
            self._shape_source(q);self._walk_edge(occ,q,occ)
        self._core_index_witness(pattern,role,occ,seed=seed)

    def _learn_core(self):
        stop=len(self.records)
        for r in self.records[self.core_cursor:stop]:
            trace=self._core_trace(r)
            if trace is None:continue
            kind,events,ctx,ins,outs,proof=trace
            sig=self._core_signature(kind,ctx,ins,outs,proof);key=canonical(sig)
            first=self.core_first.get(key)
            # Distinct instances remain discoverable. Preserve original traces;
            # avoid duplicate indexing for the same typed input/output records.
            instance=canonical([key,ins,outs])
            if first is not None:
                fd=self._existing(first)['data']
                if (ctx,ins,outs)==(fd['core_context'],fd['core_inputs'],fd['core_outputs']):continue
                existing=self.keys.get(('core_patterns',key))
                if existing is not None:
                    if instance in self.core_instances:continue
                    self.core_instances.add(instance)
                    function=self._existing(existing)['data']['core_function']
                    g=self.emit('core_observations',str(r['gid']),{'core_function':function,'core_events':events,
                        'core_context':ctx,'core_inputs':ins,'core_outputs':outs,'core_proof':proof,'signature':sig,'kind':kind})
                    # Evidence becomes available through the role index and
                    # relationship walker; existing expression work can use it.
                    if existing in self.core_registered:
                        self._core_publish_occurrence(existing,self.core_registered[existing],g)
                    else:self.core_waiting.setdefault(existing,[]).append(g)
                    continue
            self.core_instances.add(instance)
            function=self.emit('core_functions',kind,{'version':VERSION,'kind':kind,'core_events':events,
                'scope':'trace-backed description of existing core activity; not Python source or executable rewrite'})
            g=self.emit('core_observations',str(r['gid']),{'core_function':function,'core_events':events,
                'core_context':ctx,'core_inputs':ins,'core_outputs':outs,'core_proof':proof,'signature':sig,'kind':kind})
            if first is None:self.core_first[key]=g;continue
            p=self.emit('core_patterns',key,{'core_function':function,'core_first':first,'core_repeat':g,
                'signature':sig,'kind':kind,'master_identity':self.master_identity,
                'scope':'typed recurring structure across distinct associations; provisional generality'})
            name='self:structure:'+kind+':'+digest(sig)[:16]
            self.role(name,p,'same ordered typed relationship across two different witnessed associations')
            self.core_pending.append((p,self.roles[name],first,g))
        self.core_cursor=stop
        while self.core_pending and self.master_identity not in self.zero_active:
            p,role,a,b=self.core_pending.popleft();d=self._existing(p)['data'];f=d['core_function']
            self.core_registering=True
            try:
                binding=self._associate(self.master_identity,p,association_family='core_patterns',core_role=role)
                ret=self._return_zero(self.master_identity,binding,p,[],'typed core pattern return',core_role=role)
                release=self._release_zero(self.master_identity)
                # Return and release are real Z0 records, retaining the role and
                # original pattern, not a separately invented copy primitive.
                for q in (p,role,f,a,b):self._shape_source(q);self._walk_edge(p,q,p)
                self._walk_edge(p,ret,ret);self._shape_source(ret)
                self.core_registered[p]=role
                self._core_publish_occurrence(p,role,a,seed=True);self._core_publish_occurrence(p,role,b,seed=True)
                for occ in self.core_waiting.pop(p,[]):self._core_publish_occurrence(p,role,occ)
            finally:self.core_registering=False

    def _digest_traversals(self):
        super()._digest_traversals()
        if self.zn_enabled and self.shape_enabled and self.role_enabled:self._learn_core()

_stage24_backlog=backlog_status
def backlog_status(e):
    d=_stage24_backlog(e);d.update({'core_functions':len(e.archives['core_functions']),
        'core_patterns':len(e.archives['core_patterns']),'core_typed_witnesses':len(e.core_witnesses),
        'core_returns_pending':len(e.core_pending),
        'core_expression_applications':sum(r['data']['relation_witness'] in e.core_witnesses for r in e.archives['shape_applications'])})
    return d

_stage24_roles=role_status
def role_status(e):
    d=_stage24_roles(e);d['core_structure_roles']={n:g for n,g in e.roles.items() if n.startswith('self:structure:')};return d

_stage24_master=master_sheet
def master_sheet(e):
    d=_stage24_master(e);d['core_learning']={k:v for k,v in backlog_status(e).items() if k.startswith('core_')};return d

_stage24_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage24_sheet(e,path,gid,character);owner=d['gid'] if character else gid
    d['core_history']=[{'identity':stamped_id(r),'record':r['data']} for f in ('core_functions','core_observations','core_patterns','core_witnesses') for r in e.archives[f] if owner==r['gid'] or owner in references(r)]
    return d

EMERGENCE_RULES += '26. Fix 9 extension: expose typed recurring operational structures and actual association-return-release cycles through Z0 and roles. Preserve alias structure across distinct identities. Existing typed witnesses may recall exact records using earned slots; no general unseen-input result, Python rewrite authority, or observer replacement.\n'


# Stage 26: make actual recorded parts of core activities independently
# available through the earned split/merge roles and existing role work.
Stage25Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage26-fix9-parts'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage26_fix9_parts_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage26 (Fix 9: core operational parts)'
FAMILIES += ('core_fragments','core_splits','core_merges')
REF_FIELDS.update(('core_whole','core_parts','core_part','core_capacity','core_split','core_fragment','core_part_path'))

class Engine(Stage25Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.part_cursor=0
        self.part_pending=deque()
        self.part_seeded=set()
        self.part_witnesses={}

    def _core_trace(self,r):
        if r['family']=='core_fragments':
            d=r['data']
            return (d['kind'],[d['core_part'],r['gid']],d['core_context'],d['core_inputs'],d['core_outputs'],d['core_proof'])
        return super()._core_trace(r)

    def _part_record(self,whole,event,kind,ctx,ins,proof=None,path=None):
        # The output is the original event, never a newly executed host effect.
        # Primitive action is kept on the original record; shared structure
        # doesn't equate I and S or their placements.
        key=str(event)
        old=self.keys.get(('core_fragments',key))
        if old is not None:
            self._shape_source(whole);self._walk_edge(old,whole,whole)
            return old
        g=self.emit('core_fragments',key,{'core_whole':whole,'core_part':event,'core_context':ctx,
            'core_inputs':list(ins),'core_outputs':[event],'core_proof':proof,'core_part_path':path,
            'kind':'fragment:'+kind,'master_identity':self.master_identity,
            'scope':'recorded component recall; not execution of a host function'})
        for q in dict.fromkeys([whole,event,g,*ins,*([proof] if proof is not None else [])]):
            self._shape_source(q);self._walk_edge(g,q,g)
        return g

    def _part_primitive(self,whole,path):
        p=self._existing(path);d=p['data'];event=d['execution'];ex=self._existing(event)
        parent=self._existing(d['parent'])
        if (ex['family']!='primitives' or ex['data']['action']!=d['action']
            or ex['data']['before']!=parent['data']['state'] or ex['data']['after']!=d['state']
            or d['recipe']!=parent['data']['recipe']+d['action']):
            raise ValueError('Core primitive part requires actual transition witness')
        self._part_record(whole,event,'primitive-transition',None,[parent['gid'],path],path,path)
        return event

    def _part_extract(self,obs):
        d=obs['data'];whole=obs['gid'];kind=d['kind'];ctx=d['core_context'];events=d['core_events']
        if kind.startswith('fragment:'):return []
        if kind=='association-return-release':
            b,t,r=events
            # These are the actual three events, not synthetic instructions.
            bd=self._existing(b)['data'];td=self._existing(t)['data'];rd=self._existing(r)['data']
            if td['binding_record']!=b or rd['binding_record']!=b or td['source_record']!=bd['source_record']:
                raise ValueError('Invalid recorded lifecycle split')
            self._part_record(whole,b,'association',ctx,[bd['source_record']],b)
            self._part_record(whole,t,'return',ctx,[b],t)
            self._part_record(whole,r,'release',ctx,[b,t],r)
            return [b,t,r]
        event=events[0];r=self._existing(event)
        if r['family']=='paths' and r['data'].get('parent') is not None:
            return [self._part_primitive(whole,event)]
        if r['family']=='work_allowances':
            rd=r['data'];parts=[self._part_primitive(whole,p) for p in rd['allowance_action_paths']]
            if parts!=rd['allowance_action_executions']:raise ValueError('Allowance parts disagree with recorded actions')
            return parts
        if r['family']=='expression_cycles':
            parts=list(r['data']['expression_visits'])
            for p in parts:
                v=self._existing(p);vd=v['data']
                if v['family']!='expression_visits' or vd['expression_context']!=ctx:
                    raise ValueError('Local cycle part has no matching context')
                self._part_record(whole,p,'local-orientation',ctx,[vd['expression_anchor']],p)
            return parts
        # Single-event traces remain indivisible at the observed granularity.
        # Expose that event as an independently recallable fragment, not the
        # observer's metadata record masquerading as a second operation.
        if r['family']=='zero_bindings':
            self._part_record(whole,event,'association',ctx,[r['data']['source_record']],event)
        elif r['family']=='zero_returns':
            self._part_record(whole,event,'return',ctx,[r['data']['binding_record']],event)
        elif r['family']=='zero_releases':
            # Only use an actual earlier return for a release dependency.
            b=r['data']['binding_record'];t=self.keys.get(('zero_returns',str(b)))
            if t is not None and t<event:self._part_record(whole,event,'release',ctx,[b,t],event)
            else:self._part_record(whole,event,'release-without-return',ctx,[b],event)
        else:self._part_record(whole,event,kind,ctx,d['core_inputs'],d['core_proof'])
        return [event]

    def _part_index(self,g,role,ins,outs,seed):
        self.part_witnesses[g]=(role,ins,outs)
        for q in dict.fromkeys([g,role,*ins,*outs]):
            self._shape_source(q);self._walk_edge(g,q,g);self._walk_edge(role,q,g)
        k=canonical([role,ins]);self.shape_known.setdefault(k,(g,outs));self.shape_known_all.setdefault(k,[]).append((g,outs));self.shape_by_witness[g]=(role,ins,outs)
        self._shape_resolve(k)
        for item in tuple(self.nested_waiting.get(k,())):self._nested_match(item,g,outs)
        if seed:
            self._strict_role_return(role,ins,g,outs)
            app=self.keys['role_applications',canonical(['strict-witness',role,ins,g])]
            if app not in self.role_seed_seen:self.role_seed_seen.add(app);self.role_seed_pending.append(app)

    def _part_split_merge(self,whole,parts,capacity):
        # Borrow the already earned independent slots, not a host-generated
        # count of ZNs. Exact merge recalls the original record (not code).
        sd=self._existing(capacity)['data'];slots=sd['shape_slots']
        if len(slots)!=len(parts) or any(q in self.zero_active for q in slots):raise ValueError('Available earned capacity required')
        if any(p>=whole for p in parts):raise ValueError('A split must use earlier actual evidence')
        d=self._existing(whole)['data'];kind=d['kind'];key=canonical([whole,parts]);
        g=self.emit('core_splits',key,{'core_whole':whole,'core_parts':parts,'core_capacity':capacity,
            'shape_slots':slots,'applied_role':self.roles['split'],'master_identity':self.master_identity,
            'kind':kind,'scope':'ordered actual operation components in earned split capacity'})
        # The existing Z0 association/return/release protocol handles every
        # component independently. Mark registration to prevent self-certifying
        # patterns from the indexing operation itself.
        self.core_registering=True
        try:
            for slot,p in zip(slots,parts):
                b=self._associate(slot,p,association_family=self._existing(p)['family'],core_split=g)
                self._return_zero(slot,b,p,[],'core splitter component return',core_split=g);self._release_zero(slot)
            b=self._associate(self.master_identity,g,association_family='core_splits')
            self._return_zero(self.master_identity,b,g,[],'core splitter return');self._release_zero(self.master_identity)
        finally:self.core_registering=False
        m=self.emit('core_merges',key,{'core_whole':whole,'core_parts':parts,'core_split':g,'core_capacity':capacity,
            'applied_role':self.roles['merge'],'master_identity':self.master_identity,
            'kind':kind,'scope':'exact reconstruction of original operational observation reference'})
        # First actual split and merge of each typed activity enter the same
        # seed queue as Stage 25. All later witnesses remain indexed and linked.
        seed=kind not in self.part_seeded;self.part_seeded.add(kind)
        self._part_index(g,self.roles['split'],[whole],parts,seed)
        self._part_index(m,self.roles['merge'],parts,[whole],seed)

    def _learn_parts(self):
        rows=self.archives['core_observations'];stop=len(rows)
        for obs in rows[self.part_cursor:stop]:
            parts=self._part_extract(obs)
            if len(parts)>1:self.part_pending.append((obs['gid'],parts))
        self.part_cursor=stop
        if 'split' not in self.roles or 'merge' not in self.roles or self.master_identity in self.zero_active:return
        # Existing split capacity only. Pending traces remain available until
        # matching capacity emerges; no independent mathematical counter.
        available={}
        for r in self.archives['shape_splits']:
            slots=r['data']['shape_slots']
            if getattr(self,'coordinate_first',False) and r['gid'] in self.coordinate_contexts and r['gid'] not in self.coordinate_ready:continue
            if not any(q in self.zero_active for q in slots):available.setdefault(len(slots),r['gid'])
        waiting=deque()
        while self.part_pending:
            whole,parts=self.part_pending.popleft();capacity=available.get(len(parts))
            if capacity is None and getattr(self,'archive_capacity_enabled',False):
                capacity=self._available_shape(len(parts),whole,parts)
                if capacity is not None:available[len(parts)]=capacity
            if capacity is None:waiting.append((whole,parts));continue
            self._part_split_merge(whole,parts,capacity)
        self.part_pending=waiting

    def _digest_traversals(self):
        super()._digest_traversals()
        if self.zn_enabled and self.shape_enabled and self.role_enabled:self._learn_parts()

_stage25_backlog=backlog_status
def backlog_status(e):
    d=_stage25_backlog(e);d.update({'core_fragments':len(e.archives['core_fragments']),
        'core_splits':len(e.archives['core_splits']),'core_merges':len(e.archives['core_merges']),
        'core_part_splits_pending':len(e.part_pending),
        'core_part_expression_applications':sum(r['data']['relation_witness'] in e.part_witnesses for r in e.archives['shape_applications'])})
    return d

_stage25_master=master_sheet
def master_sheet(e):
    d=_stage25_master(e);d['core_learning'].update({k:v for k,v in backlog_status(e).items() if k.startswith('core_')});return d

_stage25_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage25_sheet(e,path,gid,character);owner=d['gid'] if character else gid
    d['core_parts_history']=[{'identity':stamped_id(r),'record':r['data']} for f in ('core_fragments','core_splits','core_merges') for r in e.archives[f] if owner==r['gid'] or owner in references(r)]
    return d

EMERGENCE_RULES += '27. Fix 9 core parts: expose actual recorded operational components via earned splitter and merger roles and existing typed core recognition. Shared primitive transition structure retains I/S distinctions. Only recorded event recall, not arbitrary code splitting, host effect execution or mathematical equivalence.\n'


# Stage 28: independent witnessed role and slot routes in archive-built operational workspaces; live, bounded foundational
# execution, not Python source mutation. All live effects pass through Z0.
Stage26Engine = Engine
VERSION = 'EIE-foundation-v0.6-stage31-return'
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage31_return_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage43 (Fix 4: witnessed I/S recipe reuse)'
FAMILIES += ('archive_workspaces','workspace_mirrors','workspace_executions','workspace_continuations','workspace_routes')
REF_FIELDS.update(('workspace_record','workspace_role','workspace_pattern','workspace_evidence','workspace_slots','workspace_input','workspace_outputs','workspace_actions','workspace_before','workspace_after','workspace_mirror','workspace_trial','workspace_capacity','workspace_parent','workspace_turn','workspace_step','workspace_source','workspace_slot_order','workspace_route','route_path','route_actions','route_roles','route_role_pool','route_slot_order','route_config','route_anchor','route_selected','route_capacity','route_slot','route_parent_path','route_slot_history'))

class Engine(Stage26Engine):
    def __init__(self,replay=False,session=1):
        super().__init__(replay,session)
        self.live_lifecycle={}
        self.live_done=set()
        self.live_waiting=deque()
        self.live_wait_seen=set()
        self.multi_pending=deque()
        self.multi_seen=set()
        self.workspace_role_pairs=set()
        # Archive work cursors, not new mathematical counters. Every learned
        # lifecycle and every earned path remains eligible; no target search.
        self.route_roles_seen=set()
        self.route_path_cursor=0
        self.route_pending=deque()
        # Persisted activation is an event, not a revision of historical records.
        self.return_coverage_enabled=False
        self.knowledge_connection_enabled=False
        self.knowledge_reuse_enabled=False
        self.resource_availability_enabled=False
        self.slot_availability_enabled=False
        # Rebuildable views of the existing returns, not independent archives.
        # During replay the same return connections rebuild these references.
        self.sheet_master_returns={}
        self.sheet_local_returns={}
        self.sheet_return_owners={}
        self.character_links_enabled=False
        self.route_resource_cursor=0
        self.route_start_contexts={}
        self.immediate_sheet_expansion=False
        self.closed_expression_enabled=False
        self.structural_execution_enabled=False
        self.closed_result_reuse_enabled=False
        self.archive_capacity_enabled=False
        self.recipe_roles_enabled=False

    def _discovery_owners(self,row):
        # The original stamped record is the witness of its own discovery.
        # Only existing explicit archive references identify participants.
        source=row['gid']
        return sorted(q for q in references(row)|{source,self.master_identity}
                      if 0<q<=len(self.records))

    def _imprint_discovery(self,row):
        # The existing resource maps are views of the original archive. An
        # empty return list means observed and available, not yet *0-returned.
        # Never manufacture a return ID or change an original stamped record.
        if row['family']=='events' or self._coverage_bookkeeping(row):return
        source=row['gid']
        self.sheet_master_returns.setdefault(source,[])
        self._shape_source(source)
        self._walk_edge(0,source,source)
        for owner in self._discovery_owners(row):
            if owner!=self.master_identity:
                self.sheet_local_returns.setdefault(owner,{}).setdefault(source,[])
            self._shape_source(owner)
            self._walk_edge(owner,source,source)

    def emit(self,family,key,data):
        # Publish the actual new discovery in the same append operation.
        # No recursive emission here: inherited functions rely on the last
        # record and on unique binding IDs. Actual returns use their original
        # protocol; the resource is usable before that protocol completes.
        existed=(family,key) in self.keys
        gid=super().emit(family,key,data)
        if getattr(self,'immediate_sheet_expansion',False) and not existed:
            self._imprint_discovery(self._existing(gid))
        return gid

    def _character_parts(self,owner):
        # A sheet's components are the original addresses already connected by
        # its reciprocal witness map. No extra resource store, selector or copy.
        self._existing(owner)
        parts={};previous=None
        while (owner,previous) in self.walk_next:
            peer=self.walk_next[owner,previous]
            if peer:parts[peer]=self.walk_edges[owner,peer]
            previous=peer
        return parts

    def recall_resource(self,owner,source):
        # Recall the original record, never a copied value or inferred rule.
        # Local knowledge and master inheritance are both available. A record
        # observed before its return is still usable by the original foundation.
        self._existing(owner)
        row=self._existing(source)
        master=self.sheet_master_returns.get(source,())
        local=master if owner==self.master_identity else self.sheet_local_returns.get(owner,{}).get(source,())
        origins={q for ret in master for q in self.sheet_return_owners[ret]}
        if self.immediate_sheet_expansion and source in self.sheet_master_returns:
            origins.update(self._discovery_owners(row))
        witness=self.walk_edges.get((owner,source))
        return {'record':row,'owner':owner,'master_identity':self.master_identity,
                'local_returns':tuple(local),'master_returns':tuple(master),
                'origin_sheets':tuple(sorted(origins)),
                'relationship_witness':witness,
                'direct_resource':owner==source or witness is not None or source in (self.sheet_master_returns if owner==self.master_identity else self.sheet_local_returns.get(owner,{})),
                'discovery_witness':source if self.immediate_sheet_expansion and source in self.sheet_master_returns else None}

    def recall_character(self,owner):
        # Every original record has an address, including discoveries and roles.
        # The master is a shared reference, not a copied archive on every sheet.
        row=self._existing(owner)
        local=self.sheet_master_returns if owner==self.master_identity else self.sheet_local_returns.get(owner,{})
        links=self._character_parts(owner)
        direct={q:list(v) for q,v in local.items()}
        # A reciprocal association can be directly recalled even where there
        # is no return event for that direction. Do not invent a return ID.
        for q in links:direct.setdefault(q,[])
        return {'address':owner,'identity':stamped_id(row),'record':row,
                'master_address':self.master_identity,
                'direct_resources':direct,
                'record_references':sorted(q for q in references(row) if 0<q<=len(self.records)),
                'reciprocal_links':links}

    def _walk_successor(self,shape,config,parent,slot,old,new,witness):
        # Existing traversal chooses the component. Recall its original address
        # from that character, then pass the same witness to the existing split
        # slot successor. Blank 0 remains the existing unassociated marker.
        if self.immediate_sheet_expansion and old and new:
            new=self.recall_resource(old,new)['record']['gid']
        return super()._walk_successor(shape,config,parent,slot,old,new,witness)

    def _route_resource(self,comparison):
        # A role refers to an existing witnessed route, never a supplied result.
        d=self._existing(comparison)['data']
        name='exploration:route:#'+str(comparison)
        self.role(name,comparison,'Recall either existing witnessed equivalent rooted route')
        role=self.roles[name]
        for q in (role,comparison,d['route_long'],d['route_short']):
            self._shape_source(q)
            self._walk_edge(role,q,comparison)
        # The existing comparison is navigable from BOTH witnessed endpoints.
        for endpoint in (d['route_long'],d['route_short']):
            options=self.routes_by_long.setdefault(endpoint,[])
            if comparison not in options:options.append(comparison)
        return role

    def _learn_routes(self):
        super()._learn_routes()
        if self.character_links_enabled:
            for row in self.archives['route_comparisons'][self.route_resource_cursor:]:
                comparison=row['gid'];self._route_resource(comparison)
                # The inherited comparison pass already offers the long endpoint.
                # Offer the other endpoint through that same existing reuse.
                for ctx in tuple(self.route_contexts_by_anchor.get(row['data']['route_short'],())):
                    self._route_reuse(ctx,comparison)
            self.route_resource_cursor=len(self.archives['route_comparisons'])

    def _route_reuse(self,context,comparison):
        if not self.character_links_enabled:return super()._route_reuse(context,comparison)
        key=(context,comparison)
        if key in self.route_reuse_seen:return
        c=self._existing(context)['data'];d=self._existing(comparison)['data']
        origin=c['pattern_anchor'];parent=c['pattern_context']
        if parent is None or origin not in (d['route_long'],d['route_short']):return
        anchor=d['route_short'] if origin==d['route_long'] else d['route_long']
        identity=c['pattern_source'];role=self._route_resource(comparison)
        # Reuse the existing descendant and queue, in either witnessed direction.
        # Original branches and independent identity histories remain intact.
        pattern_key=canonical([identity,anchor])
        existing=self.route_start_contexts.get((identity,anchor)) or self.keys.get(('pattern_contexts',pattern_key))
        if existing is None:
            slot=self._open_zero(canonical(['pattern-exploration',identity,anchor]),
                mode='expression-exploration',origin_plane=self._origin_plane(anchor),
                parent_zn=parent,expression_parent=identity,expression_anchor=anchor,
                pattern_source=identity,master_identity=self.master_identity,route_comparison=comparison)
            existing=self.emit('pattern_contexts',pattern_key,{'master_identity':self.master_identity,
                'pattern_source':identity,'pattern_occurrences':c['pattern_occurrences'],
                'pattern_anchor':anchor,'pattern_context':slot,'pattern_parent_context':parent,
                'route_comparison':comparison,'route_original_context':context,
                'kind':'alternative rooted route from witnessed comparison; original exploration retained'})
            self.pattern_context_by_slot[slot]=existing
            self.expression_queue.append({'slot':slot,'app':identity,'anchor':anchor,
                'spine':self._existing(anchor)['data']['recipe'],'turn':'','visits':[]})
        else:slot=self._existing(existing)['data']['pattern_context']
        if slot is None or slot in self.zero_active:return
        self.route_start_contexts.setdefault((identity,anchor),existing)
        b=self._associate(slot,role,association_family='roles',pattern_context=existing,route_comparison=comparison)
        self._return_zero(slot,b,role,[anchor],'witnessed alternative route role return',pattern_context=existing,route_comparison=comparison)
        self._release_zero(slot)
        g=self.emit('route_reuses',canonical(list(key)),{'route_comparison':comparison,
            'route_original_context':context,'route_context':existing,'route_pattern':identity,
            'route_long':d['route_long'],'route_short':d['route_short'],'route_from':origin,'route_to':anchor,
            'route_role':role,'route_binding':b,'pattern_context':slot,
            'kind':'alternative rooted route role associated and returned; no original branch removed'})
        self.route_reuse_seen.add(key);self._shape_source(g)
        self._walk_edge(g,role,comparison);self._walk_edge(slot,role,g)

    def _expression_seed(self):
        super()._expression_seed()
        if not self.character_links_enabled or not self.expression_queue:return
        c=self.expression_queue[0];slot=c['slot'];anchor=c['anchor']
        # Offer existing learned alternatives at the actual start of a context.
        # Keep original branches and use the existing route reuse and queue.
        if c['turn'] or c['visits'] or c['spine']!=self._existing(anchor)['data']['recipe']:return
        if slot in self.pattern_context_by_slot:return
        identity=c['app']
        g=self.emit('pattern_contexts',canonical(['exploration-start',slot,anchor]),{
            'master_identity':self.master_identity,'pattern_source':identity,
            'pattern_occurrences':[identity],'pattern_anchor':anchor,
            'pattern_context':slot,'pattern_parent_context':self._existing(slot)['data'].get('parent_zn'),
            'kind':'existing expression explorer made available to witnessed route reuse at its start'})
        self.pattern_context_by_slot[slot]=g
        self.route_start_contexts.setdefault((identity,anchor),g)
        self._shape_source(g)
        for comparison in tuple(self.routes_by_long.get(anchor,())):
            self._route_reuse(g,comparison)

    def _associate(self,slot,source,**details):
        # Use the common character-sheet recall when the existing resource
        # connection is active. The original bind operation keeps its actual
        # slot/source references; no verification or family admission gate.
        if self.resource_availability_enabled:
            source=self.recall_resource(slot,source)['record']['gid']
        return super()._associate(slot,source,**details)

    def _coverage_bookkeeping(self,r):
        d=r['data']
        if d.get('return_coverage'):return True
        if r['family']=='zero_releases':
            return bool(self._existing(d['binding_record'])['data'].get('return_coverage'))
        return False

    def _traversal_observation(self,r):
        # Explicit archive maintenance is not independent discovery evidence.
        # Its original records and reciprocal imprints are still retained.
        if self._coverage_bookkeeping(r):return None
        result=super()._traversal_observation(r)
        if result is not None and r['family']=='shape_splits' and r['data'].get('capacity_resources'):
            result['traversal_inputs']=[self.master_identity]
            result['traversal_outputs']=r['data']['shape_slots']
            result['traversal_participants']=sorted((references(r)|{r['gid'],self.master_identity})-{0})
            result['kind']='operation:master resource split'
        if result is not None and r['family']=='route_reuses' and 'route_from' in r['data']:
            d=r['data'];result['traversal_inputs']=[d['route_from'],d['route_comparison']];result['traversal_outputs']=[d['route_to']]
        return result

    def _complete_returns(self):
        # Use the existing archive and the original Z0 association protocol.
        # Snapshot only: bookkeeping cannot cause an infinite return-of-return.
        stop=len(self.records)
        returned={r['data']['source_record'] for r in self.archives['zero_returns']}
        previous=self.core_registering
        self.core_registering=True
        try:
            slot=self.master_identity
            if slot in self.zero_active:
                slot=self._open_zero(canonical(['return-coverage',len(self.archives['events'])]),mode='general',accept_family='*',
                                     origin_plane=self.master_identity,return_coverage=True)
            for row in self.records[:stop]:
                source=row['gid']; family=row['family']
                if family=='events' or source in returned or self._coverage_bookkeeping(row):continue
                # Never release an existing active association to make room.
                participants=sorted(q for q in references(row)|{source} if 0<q<=source)
                # Only the actual path itself is a returned placement. For all
                # other records, retain typed provenance; no inferred answer.
                paths=[source] if family=='paths' else []
                b=self._associate(slot,source,association_family=family,return_coverage=True)
                self._return_zero(slot,b,source,paths,'archive discovery return',
                                  return_coverage=True,return_participants=participants)
                self._release_zero(slot)
        finally:self.core_registering=previous

    def _connect_returned_knowledge(self,ret):
        # Existing typed reference lookup and reciprocal walker only. A map
        # edge is evidence of association, not equivalence or an executable law.
        row=self._existing(ret);d=row['data'];source=d['source_record']
        original=self._existing(source)
        self._shape_source(source)
        self._shape_source(ret)
        for owner,record in ((source,original),(ret,row)):
            for peer in sorted(references(record)):
                if not 0<peer<owner:continue
                evidence=self._existing(peer)
                if evidence['family']=='events' or self._coverage_bookkeeping(evidence):continue
                self._shape_source(peer)
                self._walk_edge(owner,peer,owner)

    def _resource_owners(self,ret):
        # Only explicit identity participation in the existing return evidence.
        row=self._existing(ret);d=row['data'];source=d['source_record']
        peers=references(row)|references(self._existing(source))|{self.master_identity,d['slot_record'],source}
        if self.character_links_enabled:
            # The source, actual return and every explicitly referenced archive
            # participant are addressable sheets, not only allocation contexts.
            return sorted(q for q in peers|{ret} if 0<q<=len(self.records))
        return sorted(q for q in peers if 0<q<=len(self.records) and self._existing(q)['family'] in ('zn','plane','zero_slots'))

    def _resource_links(self,ret):
        # The sheets and the walker refer to the same archived return. No new
        # role, validation gate, traversal policy or independent memory store.
        source=self._existing(ret)['data']['source_record']
        self._shape_source(source)
        owners=self._resource_owners(ret)
        # The same actual return that expands the walker expands the master
        # and the relevant identities. No record-type registration required.
        old_owners=self.sheet_return_owners.get(ret)
        if old_owners is None:
            self.sheet_master_returns.setdefault(source,[]).append(ret)
        self.sheet_return_owners[ret]=tuple(owners)
        previous=set(old_owners or ())
        for owner in owners:
            if owner!=self.master_identity and owner not in previous:
                self.sheet_local_returns.setdefault(owner,{}).setdefault(source,[]).append(ret)
        for owner in owners:
            self._shape_source(owner)
            self._walk_edge(owner,source,ret)

    def _shape_witness_trial(self,shape,sources,trial):
        # Provisional status may restrict a claim of equivalence or resolution,
        # never admission to the already existing nested exploration queue.
        if self.resource_availability_enabled and any(self._hypothesis(q) for q in sources):
            self._nested_enqueue(shape,trial,sources)
        return super()._shape_witness_trial(shape,sources,trial)

    def _connect_split_slots(self,shape):
        # The original split already witnesses each independent unassigned
        # ZN. Share the existing master resource map and blank marker; no
        # new selector, traversal order, resource store or slot allocation.
        d=self._existing(shape)['data'];slots=d['shape_slots']
        self._shape_source(shape)
        for slot in slots:
            self._shape_source(slot)
            self._walk_edge(shape,slot,shape)
            self._walk_edge(slot,self.master_identity,shape)
            self._walk_edge(slot,0,shape)
        # Keep both original components and unassigned potential as ordinary
        # frontier configurations. Existing active bindings are not changed.
        self._walk_enqueue(shape,tuple(d['shape_components']),seed=shape)
        self._walk_enqueue(shape,tuple(0 for slot in slots),seed=shape)

    def _connect_core_split_slots(self,g):
        # A core split has already used earned capacity on actual components.
        # Its ordered configuration is evidence, not a predicted result.
        d=self._existing(g)['data'];shape=d['core_capacity']
        self._connect_split_slots(shape)
        for slot,source in zip(d['shape_slots'],d['core_parts']):
            self._shape_source(source)
            self._walk_edge(slot,source,g)
        self._walk_enqueue(shape,tuple(d['core_parts']),seed=g)

    def _shape_spec(self,g):
        spec=super()._shape_spec(g)
        if spec is not None or not self.recipe_roles_enabled:return spec
        row=self._existing(g);d=row['data']
        if row['family']!='compressions':return None
        recipe=d.get('expanded_recipe','')
        if set(recipe)!={'I','S'}:return None
        path=self._existing(d['path'])
        if path['data']['recipe']!=recipe:return None
        # The existing primitive paths are the individual splitter operands.
        # Each action in the original mixed recipe has an actual execution.
        # This is a literal decomposition, not an arithmetic identity.
        if any(action not in self.paths for action in recipe):return None
        return path['gid'],[self.paths[action] for action in recipe],list(recipe),'witnessed mixed action expansion'

    def _index_recipe_transition(self,row):
        if row['family']!='paths' or row['gid'] in self.shape_by_witness:return
        d=row['data'];action=d.get('action');parent=d.get('parent')
        if action not in ('I','S') or parent is None:return
        previous=self._existing(parent);execution=self._existing(d['execution'])
        ed=execution['data'];pd=previous['data']
        if (execution['family']!='primitives' or ed['action']!=action
            or ed['before']!=pd['state'] or ed['after']!=d['state']
            or pd['recipe']+action!=d['recipe']):
            raise ValueError('Transition witness mismatch')
        # S and I are authorised foundational roles. A role's individual
        # inputs and outputs are indexed only from independently recorded paths.
        if action not in self.roles:
            self.role(action,execution['gid'],'Existing foundational action; actual transition witness')
        role=self.roles[action]
        self._part_index(row['gid'],role,[parent],[row['gid']],False)
        self._shape_source(execution['gid'])
        self._walk_edge(role,execution['gid'],row['gid'])

    def _shape_split(self,g,capacity=None,components=None):
        if capacity is None:
            shape=super()._shape_split(g)
        else:
            if not self.archive_capacity_enabled or 'split' not in self.roles:return None
            self._existing(g)
            if capacity<1 or capacity>len(self.sheet_master_returns):return None
            if components is None or len(components)!=capacity:raise ValueError("Actual recorded request components required")
            sources=[0 if q is None else q for q in components]
            for q in sources:
                if q:self._existing(q)
            # Independent already-imprinted addresses back the requested slots.
            # Their order is a capacity receipt, not an operand selection rule.
            tokens=[]
            for address in self.sheet_master_returns:
                tokens.append(address)
                if len(tokens)==capacity:break
            key=canonical(['master-resource-capacity',tokens])
            shape=self.keys.get(('shape_splits',key))
            if shape is None:
                origin=self.paths[''];plane=self._origin_plane(origin)
                slots=[self._open_zero(canonical(['shape-slot',key,i]),mode='general',accept_family='*',
                    origin_plane=plane,parent_zn=self.master_identity,shape_witness=g,position=i,
                    capacity_resource=token) for i,token in enumerate(tokens)]
                shape=self.emit('shape_splits',key,{'shape_witness':g,'applied_role':self.roles['split'],
                    'path':origin,'shape_components':sources,'shape_slots':slots,'segments':[],
                    'master_identity':self.master_identity,'capacity_resources':tokens,
                    'kind':'master character resource capacity; not a literal path split'})
                for slot in slots:
                    self.shape_slot_pool.append(slot);self.shape_owner[slot]=shape
                self.shape_trials_queue.append(shape)
        if shape is not None and self.slot_availability_enabled:
            self._connect_split_slots(shape)
        return shape

    def _available_shape(self,width,witness,components=None):
        # Existing exact-width splitters remain reusable. If none exists, use
        # the authorised splitter on existing master resources, on demand.
        for r in self.archives['shape_splits']:
            slots=r['data']['shape_slots']
            if len(slots)==width and not any(q in self.zero_active for q in slots):return r['gid']
        if not self.archive_capacity_enabled:return None
        # An occupied workspace stays occupied; never release someone else's
        # association or overwrite historical capacity.
        if any(len(r['data']['shape_slots'])==width and 'capacity_resources' in r['data'] for r in self.archives['shape_splits']):return None
        return self._shape_split(witness,capacity=width,components=components)

    def _shape_merge(self,g,trial=None):
        if trial is None:
            if self._existing(g)['data'].get('capacity_resources'):
                trial=self._shape_candidate(g,[q or None for q in self._existing(g)['data']['shape_components']])
                return self.keys.get(('shape_merges',canonical(['closed-expression',trial])))
            return super()._shape_merge(g)
        # Structural closure uses the existing earned slots and merge role.
        # This does not evaluate, concatenate arbitrary records as paths, or
        # assume that a closed expression has a numerical result.
        shape=self._existing(g);row=self._existing(trial);d=row['data']
        if shape['family']!='shape_splits' or row['family']!='shape_trials' or d.get('shape_record')!=g:
            raise ValueError('Closure requires an actual splitter trial')
        slots=shape['data']['shape_slots'];sources=d.get('shape_sources')
        if sources is None or len(sources)!=len(slots) or any(q is None for q in sources):return None
        if 'merge' not in self.roles:return None
        for q in sources:self._existing(q)
        key=canonical(['closed-expression',trial]);old=self.keys.get(('shape_merges',key))
        if old is not None:return old
        # The original ordered addresses are the content. Parentheses are the
        # display of this witnessed boundary, not two extra mathematical slots.
        out=self._open_zero(canonical(['closed-expression-context',trial]),mode='general',accept_family='*',
            origin_plane=self._origin_plane(shape['data']['path']),shape_parent=g,
            shape_application=trial,shape_components=list(sources))
        data={'shape_record':g,'shape_slots':list(slots),'shape_components':list(sources),
              'shape_application':trial,'applied_role':self.roles['merge'],'output_context':out,
              'closed_expression':True,'boundary_notation':'()','kind':'closed ordered expression; structural merger, outcome unresolved'}
        if 'boundary' in self.roles:data['boundary_role']=self.roles['boundary']
        m=self.emit('shape_merges',key,data)
        # The first real closure witnesses the structural boundary. Later
        # closures refer to that same role; no pre-assigned arithmetic meaning.
        if 'boundary' not in self.roles:
            self.role('boundary',m,'() denotes the witnessed enclosure of a complete ordered slot expression; not a numerical result')
        self._shape_source(self.roles['boundary']);self._walk_edge(m,self.roles['boundary'],m)
        b=self._associate(out,m,association_family='shape_merges',shape_record=g)
        self._return_zero(out,b,m,[],'closed expression structural return');self._release_zero(out)
        return m

    def _part_split_merge(self,whole,parts,capacity):
        result=super()._part_split_merge(whole,parts,capacity)
        if self.slot_availability_enabled:
            g=self.keys.get(('core_splits',canonical([whole,parts])))
            if g is not None:self._connect_core_split_slots(g)
        return result

    def event(self,command,args):
        if command=='recipe-roles-enable':
            validate_event(command,args)
            if not self.archive_capacity_enabled:raise ValueError('Enable archive capacity first')
            if self.recipe_roles_enabled:raise ValueError('Recipe roles already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.recipe_roles_enabled=True
            for row in tuple(self.archives['paths']):self._index_recipe_transition(row)
            # Revisit only previously scanned mixed recipes. Unscanned records
            # still go through the existing orientation/shape scan.
            for row in tuple(self.archives['compressions'][:self.shape_scan['compressions']]):
                if set(row['data'].get('expanded_recipe',''))=={'I','S'}:
                    shape=self._shape_split(row['gid'])
                    if shape is not None:self._shape_merge(shape)
        elif command=='archive-capacity-enable':
            validate_event(command,args)
            if not self.closed_result_reuse_enabled:raise ValueError('Enable closed result reuse first')
            if self.archive_capacity_enabled:raise ValueError('Archive capacity already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.archive_capacity_enabled=True
        elif command=='closed-result-reuse-enable':
            validate_event(command,args)
            if not self.structural_execution_enabled:raise ValueError('Enable structural execution first')
            if self.closed_result_reuse_enabled:raise ValueError('Closed result reuse already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.closed_result_reuse_enabled=True
            # Index already witnessed reductions; reopen existing parent trials
            # using the same nested queue, not a new exploration lane.
            for row in tuple(self.archives['nested_candidates']):
                self._index_closed_result(row)
            for row in tuple(self.archives['shape_trials']):
                d=row['data'];seq=d.get('shape_sources',[])
                if any(q is not None and self._closed_record(q) is not None for q in seq):
                    self.nested_seen.discard((row['gid'],tuple(seq)))
                    self._nested_enqueue(d['shape_record'],row['gid'],seq)
            for row in tuple(self.archives['nested_reuses']):
                d=row['data'];seq=d.get('nested_after',[])
                if len(seq)>1 and any(q is not None and self._closed_record(q) is not None for q in seq):
                    self.nested_seen.discard((d['nested_trial'],tuple(seq)))
                    self._nested_enqueue(d['shape_record'],d['nested_trial'],seq,row['gid'])
        elif command=='structural-execution-enable':
            validate_event(command,args)
            if not self.closed_expression_enabled:raise ValueError('Enable closed expression construction first')
            if self.structural_execution_enabled:raise ValueError('Structural execution already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.structural_execution_enabled=True
            # Resume the existing nested trials, including already visited spans.
            # The original pending associations and historical records survive.
            for items in tuple(self.nested_waiting.values()):
                for shape,trial,seq,parent,start,stop,role,inputs in tuple(items):
                    self._workspace_offer(shape,trial,seq,parent,start,stop,role,list(inputs))
        elif command=='closed-expression-enable':
            validate_event(command,args)
            if not self.immediate_sheet_expansion:raise ValueError('Enable existing character expansion first')
            if self.closed_expression_enabled:raise ValueError('Closed expression construction already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.closed_expression_enabled=True
            # Existing complete trials remain the evidence; append new closure
            # events, never edit historical records or rebind occupied slots.
            for row in tuple(self.archives['shape_trials']):
                if 'shape_sources' in row['data']:self._shape_merge(row['data']['shape_record'],trial=row['gid'])
        elif command=='immediate-sheet-expansion':
            validate_event(command,args)
            if not self.character_links_enabled:raise ValueError('Enable character links first')
            if self.immediate_sheet_expansion:raise ValueError('Immediate sheet expansion already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.immediate_sheet_expansion=True
            # One-time rebuild of existing imprints, not new discoveries.
            for row in tuple(self.records):self._imprint_discovery(row)
        elif command=='character-links':
            validate_event(command,args)
            if not self.slot_availability_enabled:raise ValueError('Enable slot availability first')
            if self.character_links_enabled:raise ValueError('Character links already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.character_links_enabled=True
            # Preserve historical replay order. Add only existing imprinted
            # participants, through the original return connection.
            for row in self.archives['zero_returns']:
                self._resource_links(row['gid'])
            for row in self.archives['route_comparisons']:
                self._route_resource(row['gid'])
            self.route_resource_cursor=len(self.archives['route_comparisons'])
        elif command=='slot-availability':
            validate_event(command,args)
            if not self.resource_availability_enabled:raise ValueError('Enable resource availability first')
            if self.slot_availability_enabled:raise ValueError('Slot availability already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.slot_availability_enabled=True
            for row in self.archives['shape_splits']:
                self._connect_split_slots(row['gid'])
            for row in self.archives['core_splits']:
                self._connect_core_split_slots(row['gid'])
        elif command=='resource-availability':
            validate_event(command,args)
            if not self.knowledge_reuse_enabled:raise ValueError('Enable existing knowledge reuse first')
            if self.resource_availability_enabled:raise ValueError('Resource availability already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.resource_availability_enabled=True
            for row in self.archives['zero_returns']:
                self._resource_links(row['gid'])
            # Resume original recorded trials too; do not wait for their
            # provisional inputs to resolve or replace their original IDs.
            for row in self.archives['shape_trials']:
                d=row['data'];sources=d['shape_sources']
                if any(self._hypothesis(q) for q in sources):
                    self._nested_enqueue(d['shape_record'],row['gid'],sources)
        elif command=='knowledge-reuse':
            validate_event(command,args)
            if not self.knowledge_connection_enabled:raise ValueError('Enable knowledge connection first')
            if self.knowledge_reuse_enabled:raise ValueError('Knowledge reuse already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.knowledge_reuse_enabled=True
        elif command=='knowledge-connect':
            validate_event(command,args)
            if not self.return_coverage_enabled:raise ValueError('Enable return coverage first')
            if self.knowledge_connection_enabled:raise ValueError('Knowledge connection already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.knowledge_connection_enabled=True
            # Reopen previously skipped references, not the original records.
            for row in self.archives['zero_returns']:
                self._connect_returned_knowledge(row['gid'])
        elif command=='return-coverage':
            validate_event(command,args)
            if not (self.zero_enabled and self.zn_enabled and self.shape_enabled):
                raise ValueError('Enable existing Z0, ZN and shape foundations first')
            if self.return_coverage_enabled:raise ValueError('Return coverage already enabled')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.return_coverage_enabled=True
        else:super().event(command,args)
        if self.return_coverage_enabled:self._complete_returns()

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        # Use the original association/return and role registry. Only existing
        # role identities and their actual evidence are linked, never inferred
        # executable roles. Provisional records retain their original family.
        bound=self._existing(binding)
        original=self._existing(source)
        if self.return_coverage_enabled:
            details.setdefault('return_participants',sorted(q for q in references(original)|{source} if 0<q<=len(self.records)))
        peers=references(bound)|references(original)|references({'data':details})|{source}
        related=[role for role in self.roles.values()
                 if role in peers or self._existing(role)['data']['evidence']==source]
        details['master_identity']=self.master_identity
        details['return_roles']=related
        ret=super()._return_zero(slot,binding,source,paths,mode,**details)
        self._shape_source(source)
        # Literal 0 is the existing unassigned-slot marker, not the master ID.
        self._walk_edge(0,source,ret)
        self._shape_source(self.master_identity)
        self._walk_edge(self.master_identity,source,ret)
        # Return events are themselves retained knowledge, with direct links
        # to their source and already registered roles in the same walker.
        self._shape_source(ret)
        self._walk_edge(source,ret,ret)
        for role in related:
            self._shape_source(role)
            self._walk_edge(source,role,ret)
            self._walk_edge(ret,role,ret)
        if self.knowledge_connection_enabled:self._connect_returned_knowledge(ret)
        if self.resource_availability_enabled:self._resource_links(ret)
        return ret

    def _shape_trial(self):
        if self.knowledge_reuse_enabled and self.shape_trials_queue:
            shape=self.shape_trials_queue[0]
            d=self._existing(shape)['data'];slots=d['shape_slots']
            if not any(q in self.zero_active for q in slots):
                # Preserve the actual split seed even if another existing branch
                # populated the queue first. Unassociated slots are an existing
                # configuration, with the original return edges from marker 0.
                self._walk_enqueue(shape,tuple(d['shape_components']),seed=shape)
                self._walk_enqueue(shape,tuple(0 for q in slots),seed=shape)
        return super()._shape_trial()

    def _core_index_witness(self,pattern,role,occ,seed=False):
        d=self._existing(occ)['data']
        # Role-valued evidence is indexed immediately; the existing walker and
        # live workspace, rather than another eager seed, explore it.
        role_operand=any(self._existing(q)['family']=='roles' for q in d['core_inputs']+d['core_outputs'])
        super()._core_index_witness(pattern,role,occ,seed and not role_operand)
        # An executable lifecycle is backed by actual binding, return and
        # release events in *both* observations of a learned structural role.
        pd=self._existing(pattern)['data']
        if pd['kind']!='association-return-release':return
        for q in (pd['core_first'],pd['core_repeat']):
            d=self._existing(q)['data'];events=d['core_events']
            if len(events)!=3 or len(d['core_inputs'])!=1 or d['core_inputs']!=d['core_outputs']:return
            b,t,r=map(self._existing,events)
            if [x['family'] for x in (b,t,r)]!=['zero_bindings','zero_returns','zero_releases']:return
            if t['data']['binding_record']!=b['gid'] or r['data']['binding_record']!=b['gid']:return
            if b['data']['source_record']!=d['core_inputs'][0] or t['data']['source_record']!=d['core_inputs'][0]:return
            if not b['data']['slot_record']==t['data']['slot_record']==r['data']['slot_record']:return
        self.live_lifecycle[role]=pattern

    def _closed_record(self,source):
        row=self._existing(source);d=row['data']
        if row['family']=='shape_merges' and d.get('closed_expression'):return source
        if row['family']=='zn' and 'shape_application' in d:
            g=self.keys.get(('shape_merges',canonical(['closed-expression',d['shape_application']])))
            if g is not None and self._existing(g)['data']['output_context']==source:return g
        return None

    def _structural_workspace(self,shape,trial,role,inputs,p,route):
        # These are the original authorised split/merge functions, not a new
        # mathematical interpreter. Their ordered components are actual records.
        # A missing earned capacity leaves work pending in the original queue.
        split=role==self.roles.get('split')
        if split:
            whole=self._closed_record(inputs[0]);parts=self._existing(whole)['data']['shape_components']
        else:whole=None;parts=list(inputs)
        capacity=self._available_shape(len(parts),trial,parts)
        if capacity is None or self.master_identity in self.zero_active:return False
        slots=self._existing(capacity)['data']['shape_slots'];key=canonical(['structural',role,list(inputs)])
        w=self.emit('archive_workspaces',key,{'workspace_role':role,'workspace_pattern':p,'workspace_evidence':[p],
            'workspace_capacity':capacity,'workspace_slots':slots,'workspace_trial':trial,'workspace_input':list(inputs),
            'workspace_route':route,'master_identity':self.master_identity,'kind':'existing structural capability invocation'})
        before=len(self.records)
        if split:
            k=canonical([whole,parts]);existing=self.keys.get(('core_splits',k))
            if existing is None:self._part_split_merge(whole,parts,capacity)
            result=self.keys['core_splits',k];outputs=list(parts)
        else:
            existing_trial=self.keys.get(('shape_trials',canonical([capacity,list(parts)])))
            existing=self.keys.get(('shape_merges',canonical(['closed-expression',existing_trial]))) if existing_trial is not None else None
            t=self._shape_candidate(capacity,list(parts),source_visit=self.source_visit,parent_trial=trial)
            result=self.keys[('shape_merges',canonical(['closed-expression',t]))]
            outputs=[self._existing(result)['data']['output_context']]
        effects=[r['gid'] for r in self.records[before:] if r['family'] in ('zero_bindings','zero_returns','zero_releases') and r['data'].get('slot_record') in slots]
        if any(q in self.zero_active for q in slots):raise ValueError('Structural workspace did not release earned slots')
        m=self.emit('workspace_mirrors',str(w),{'workspace_record':w,'workspace_slots':slots,'workspace_before':[],
            'workspace_after':[],'workspace_actions':effects,'workspace_evidence':[p,result],
            'workspace_input':list(inputs),'workspace_outputs':outputs,'master_identity':self.master_identity,
            'kind':'actual structural operation or existing result recall; no numerical assertion'})
        x=self.emit('workspace_executions',str(w),{'workspace_record':w,'workspace_role':role,'workspace_pattern':p,
            'workspace_mirror':m,'workspace_input':list(inputs),'workspace_outputs':outputs,'workspace_route':route,
            'workspace_actions':effects,'workspace_slots':slots,'workspace_evidence':[result],
            'master_identity':self.master_identity,'kind':'live structural split/merge' if existing is None else 'existing structural witness recall'})
        self.live_done.add((role,inputs))
        # Publish only the actual structural outcome into the existing role
        # index; nested reduction handles its ordered multiple outputs.
        self._part_index(x,role,list(inputs),outputs,False)
        return True

    def _workspace_offer(self,shape,trial,seq,parent,start,stop,role,inputs,route=None):
        if self.structural_execution_enabled:
            split=role==self.roles.get('split') and len(inputs)==1 and self._closed_record(inputs[0]) is not None
            merge=role==self.roles.get('merge') and len(inputs)>1
            if split or merge:
                # Admission uses the existing role and discovered ordered parts;
                # no confirmation filter and no generated operand or capacity.
                source=tuple(inputs);key=(role,source)
                if key not in self.live_done and key not in self.live_wait_seen:
                    self.live_wait_seen.add(key)
                    self.live_waiting.append((shape,trial,role,source,self._existing(role)['data']['evidence'],route))
                return
        if role not in self.live_lifecycle or len(inputs)!=1:return
        source=inputs[0];key=(role,source)
        if key in self.live_done or key in self.live_wait_seen:return
        # Reuse an actual learned lifecycle from a different association.
        # No output is retrieved from its witness: execute the original actions.
        p=self.live_lifecycle[role];pd=self._existing(p)['data']
        observed=[self._existing(q)['data']['core_inputs'][0] for q in (pd['core_first'],pd['core_repeat'])]
        if source in observed:return
        self.live_wait_seen.add(key)
        self.live_waiting.append((shape,trial,role,source,p,route))

    def _workspace_slot_order(self,slots):
        # Turn through existing slot positions using actual I executions on
        # the master spine; S leaves the slot order unchanged. No slot counter.
        order=deque(slots);turns=[];steps=[]
        if self.source_visit is not None:
            visit=self._existing(self.source_visit)['data']
            path=visit.get('source_paths',[None])[0]
            while path is not None:
                d=self._existing(path)['data'];action=d.get('action')
                if action=='I':turns.append(d['execution'])
                elif action=='S':steps.append(d['execution'])
                path=d.get('parent')
            for q in reversed(turns):order.rotate(-1)
        return list(order),list(reversed(turns)),list(reversed(steps))

    def _workspace_live(self):
        if not self.live_waiting:return
        shape,trial,role,source,p,route=self.live_waiting.popleft()
        if (role,source) in self.live_done:return
        if self.structural_execution_enabled and isinstance(source,tuple):
            if not self._structural_workspace(shape,trial,role,source,p,route):
                self.live_waiting.append((shape,trial,role,source,p,route))
            return
        slots=self._existing(shape)['data']['shape_slots']
        if route is None:
            # Inherited relationship branch is preserved, including its ordering.
            order,turns,steps=self._workspace_slot_order(slots)
            free=next((q for q in order if q not in self.zero_active),None)
        else:
            rd=self._existing(route)['data']
            order=rd['route_slot_order']
            turns=[q for q in rd['route_actions'] if self._existing(q)['data']['action']=='I']
            steps=[q for q in rd['route_actions'] if self._existing(q)['data']['action']=='S']
            free=rd['route_slot'] if rd['route_slot'] not in self.zero_active else None
        if free is None or self.master_identity in self.zero_active:
            self.live_waiting.append((shape,trial,role,source,p,route));return
        pd=self._existing(p)['data'];evidence=[pd['core_first'],pd['core_repeat']]
        actions=self._existing(evidence[0])['data']['core_events']
        # Ordered configuration originates in a learned archive pattern.
        w=self.emit('archive_workspaces',canonical([role,source]),{'workspace_role':role,'workspace_pattern':p,
            'workspace_evidence':evidence,'workspace_capacity':shape,'workspace_slots':slots,
            'workspace_trial':trial,'workspace_input':source,'workspace_actions':actions,
            'workspace_turn':turns,'workspace_step':steps,'workspace_slot_order':order,'workspace_route':route,
            'master_identity':self.master_identity,'kind':'archive-derived lifecycle configuration'})
        self.live_done.add((role,source))
        before=self.zero_active.get(free)
        # Minimal host dispatch into the *existing* foundational action.
        # The ordered actions come from the witnessed pattern, not a new recipe.
        binding=ret=release=None;effects=[];transitions=[]
        for action in actions:
            family=self._existing(action)['family'];prior=self.zero_active.get(free)
            if family=='zero_bindings':
                binding=self._associate(free,source,association_family=self._existing(source)['family'],workspace_record=w)
                effects.append(binding)
            elif family=='zero_returns':
                ret=self._return_zero(free,binding,source,[source] if self._existing(source)['family']=='paths' else [],'live archive workspace return',workspace_record=w)
                effects.append(ret)
            elif family=='zero_releases':
                release=self._release_zero(free);effects.append(release)
            else:raise ValueError('Unsupported foundational action')
            transitions.append({'workspace_before':[] if prior is None else [prior],
                'workspace_after':[] if free not in self.zero_active else [self.zero_active[free]],
                'workspace_source':action,'workspace_actions':[effects[-1]]})
        if before is not None or free in self.zero_active or self._existing(ret)['data']['source_record']!=source:raise ValueError('Live lifecycle failed mirror check')
        # Mirror uses only reciprocal evidence references; no duplicate archive
        # or transient state snapshot is retained. Original records survive.
        m=self.emit('workspace_mirrors',str(w),{'workspace_record':w,'workspace_slots':[free],
            'workspace_before':[],'workspace_after':[], 'workspace_actions':effects,'transitions':transitions,
            'workspace_evidence':evidence,'workspace_input':source,'workspace_outputs':[source],
            'master_identity':self.master_identity,'kind':'before/after released slot; actual binding return release witnesses'})
        x=self.emit('workspace_executions',str(w),{'workspace_record':w,'workspace_role':role,'workspace_pattern':p,
            'workspace_mirror':m,'workspace_input':source,'workspace_outputs':[source],'workspace_route':route,
            'workspace_actions':effects,'workspace_slots':[free],'master_identity':self.master_identity,
            'kind':'live execution on a new role/source association; not an inferred mathematical result'})
        self.core_registering=True
        try:
            b=self._associate(self.master_identity,x,association_family='workspace_executions',workspace_record=w)
            self._return_zero(self.master_identity,b,x,[],'live workspace discovery return',workspace_record=w);self._release_zero(self.master_identity)
        finally:self.core_registering=False
        for q in (w,m,x,source,role,*effects):self._shape_source(q);self._walk_edge(x,q,x)
        # Register only the newly executed outcome as an exact reusable witness.
        self._part_index(x,role,[source],[source],False)

    def _index_closed_result(self,row):
        # A closure is not itself a value. Reuse only a complete, recorded
        # nested reduction of its own original ordered configuration. A
        # reduction candidate remains a candidate; no numeric equivalence
        # or independent mathematical law is asserted by this connection.
        if row['gid'] in self.shape_by_witness:return
        d=row['data'];trial=d['nested_trial'];td=self._existing(trial)['data']
        closure=self.keys.get(('shape_merges',canonical(['closed-expression',trial])))
        if closure is None or 'boundary' not in self.roles:return
        context=self._existing(closure)['data']['output_context']
        outputs=d['application_outputs']
        if len(outputs)!=1 or outputs[0] in (context,closure):return
        # Trace the existing reduction chain back to its actual original
        # trial. Do not equate a substituted/provisional seed with the closure.
        expected=outputs;parent=d['nested_parent']
        while parent is not None:
            p=self._existing(parent)
            if p['family']!='nested_reuses':return
            pd=p['data']
            if pd['nested_trial']!=trial or pd['nested_after']!=expected:return
            expected=pd['nested_before'];parent=pd['nested_parent']
        if expected!=td.get('shape_sources'):return
        self._part_index(row['gid'],self.roles['boundary'],[context],outputs,False)
        self._walk_edge(context,closure,closure)
        self._walk_edge(closure,row['gid'],row['gid'])

    def _shape_index_witness(self,r):
        super()._shape_index_witness(r)
        if self.closed_result_reuse_enabled and r['family']=='nested_candidates':
            self._index_closed_result(r)
        if self.recipe_roles_enabled and r['family']=='paths':self._index_recipe_transition(r)

    def _closed_operand_trial(self,shape,trial,seq,parent):
        # Keep the enclosing expression and original closed operand intact.
        # The existing nested evaluator explores an additional branch using
        # the inner expression's witnessed candidate, if/when one exists.
        role=self.roles.get('boundary')
        if role is None:return
        for pos,source in enumerate(seq):
            if source is None:continue
            whole=self._closed_record(source)
            if whole is None:continue
            d=self._existing(whole)['data'];inner=d['shape_application']
            if inner==trial:continue
            self._nested_enqueue(d['shape_record'],inner,d['shape_components'])
            context=d['output_context'];key=canonical([role,[context]])
            item=(shape,trial,seq,parent,pos,pos+1,role,(context,))
            waiting=self.nested_waiting.setdefault(key,[])
            if item not in waiting:waiting.append(item)
            for witness,outputs in tuple(self.shape_known_all.get(key,())):
                self._nested_match(item,witness,outputs)

    def _nested_tick(self):
        # One existing nested pass resumes one waiting live/expanded branch.
        self._workspace_live()
        if self.multi_pending:
            shape,trial,seq,parent=self.multi_pending.popleft()
            if not self._workspace_resume(shape,trial,seq,parent):self.multi_pending.append((shape,trial,seq,parent))
        if not self.nested_queue:return False
        shape,trial,seq,parent=self.nested_queue.popleft()
        if self.closed_result_reuse_enabled:self._closed_operand_trial(shape,trial,seq,parent)
        for start in range(len(seq)):
            for stop in range(start+2,len(seq)+1):
                span=seq[start:stop]
                if None in span:break
                # Each role position may be the active role. Other roles may
                # remain operands; no precedence or global role/operand ban.
                for pos,role in enumerate(span):
                    if self._existing(role)['family']!='roles':continue
                    inputs=list(span[:pos]+span[pos+1:])
                    key=canonical([role,inputs]);item=(shape,trial,seq,parent,start,stop,role,tuple(inputs))
                    if item not in self.nested_waiting.setdefault(key,[]):self.nested_waiting[key].append(item)
                    for witness,outputs in tuple(self.shape_known_all.get(key,[])):self._nested_match(item,witness,outputs)
                    k=self._eq_key(role,inputs)
                    if k is not None:
                        if item not in self.eq_nested_waiting.setdefault(k,[]):self.eq_nested_waiting[k].append(item)
                        for w,outputs in self._eq_options(role,inputs):self._nested_match(item,w,outputs)
                    self._workspace_offer(shape,trial,seq,parent,start,stop,role,inputs)
        return True

    def _workspace_resume(self,shape,trial,seq,parent):
        # Reopen exact earned splitter capacity; no independent slot generator.
        capacity=self._available_shape(len(seq),parent if parent is not None else trial,seq)
        if capacity is None:return False
        available=self._existing(capacity);key=canonical([trial,list(seq),parent])
        g=self.emit('workspace_continuations',key,{'workspace_trial':trial,'workspace_parent':parent,
            'workspace_capacity':capacity,'workspace_slots':available['data']['shape_slots'],
            'workspace_outputs':list(seq),'master_identity':self.master_identity,'kind':'multi-output reduction reopened in earned slots'})
        for q in seq:
            if q is not None:self._shape_source(q);self._walk_edge(g,q,g)
        self._shape_source(g)
        if seq not in self.shape_config_seen.setdefault(capacity,set()):
            self._walk_enqueue(capacity,seq,seed=capacity)
        # Keep original reduction history and continue every remaining operand.
        self._nested_enqueue(shape,trial,seq,parent)
        return True

    def _nested_match(self,item,witness,outputs):
        super()._nested_match(item,witness,outputs)
        if len(outputs)<=1:return
        shape,trial,seq,parent,start,stop,role,inputs=item
        if (trial,seq,start,stop,witness) not in self.nested_edges:return
        new=seq[:start]+tuple(outputs)+seq[stop:]
        key=(trial,new)
        if key in self.multi_seen or new==seq:return
        self.multi_seen.add(key)
        g=self.emit('nested_reuses',canonical(['multi',trial,seq,start,stop,witness]),{'shape_record':shape,
            'nested_trial':trial,'nested_parent':parent,'nested_before':list(seq),'nested_after':list(new),
            'nested_span':list(seq[start:stop]),'nested_witness':witness,'applied_role':role,
            'application_inputs':list(inputs),'application_outputs':list(outputs),'kind':'ordered multi-output witnessed reduction'})
        if not self._workspace_resume(shape,trial,new,g):self.multi_pending.append((shape,trial,new,g))

    def _route_trial(self,role,path,capacity):
        # A path is a recorded S/I ancestry, not a supplied sequence. I selects
        # the next role from the available archive; S selects the next earned
        # slot. These are independent address roles, not complex arithmetic.
        slots=self._existing(capacity)['data']['shape_slots']
        roster=[r['gid'] for r in self.archives['roles']]
        ring=deque(roster)
        while ring[0]!=role:ring.rotate(-1)
        order=deque(slots);actions=[];cursor=path
        while self._existing(cursor)['data'].get('parent') is not None:
            d=self._existing(cursor)['data'];parent=self._existing(d['parent'])['data']
            ex=self._existing(d['execution'])
            if (ex['family']!='primitives' or ex['data']['action']!=d['action'] or
                ex['data']['before']!=parent['state'] or ex['data']['after']!=d['state']):
                raise ValueError('Workspace route requires witnessed primitive ancestry')
            actions.append(ex['gid']);cursor=d['parent']
        actions.reverse();selected=[role];positions=[order[0]]
        for g in actions:
            action=self._existing(g)['data']['action']
            if action=='I':ring.rotate(-1)
            elif action=='S':order.rotate(-1)
            else:raise ValueError('Unknown route action')
            selected.append(ring[0]);positions.append(order[0])
        source=ring[0];operand=order[0]
        # Each candidate is an association of independently selected role and
        # slot, not a result or a claim that the operand is executable.
        config=tuple(source if q==operand else role for q in slots)
        p=self.live_lifecycle[role]
        g=self.emit('workspace_routes',canonical([role,path,capacity]),{
            'route_path':path,'route_parent_path':self._existing(path)['data'].get('parent'),
            'route_actions':actions,'route_roles':selected,'route_role_pool':roster,
            'route_slot_history':positions,'route_slot_order':list(order),'route_slot':operand,
            'route_config':list(config),'route_anchor':role,'route_selected':source,
            'route_capacity':capacity,'workspace_pattern':p,'master_identity':self.master_identity,
            'route_mode':'anchored-pair','kind':'witnessed I role selection and S slot selection; alternative branch'})
        for q in (g,role,source,path,capacity):self._shape_source(q)
        self._walk_edge(g,role,g);self._walk_edge(g,source,g);self._walk_edge(g,path,g)
        trial=self._shape_candidate(capacity,list(config),source_visit=self.source_visit,workspace_pattern=p,workspace_route=g)
        if config not in self.shape_config_seen.setdefault(capacity,set()):
            self.shape_config_seen[capacity].add(config)
            for slot,q in zip(slots,config):
                self.walk_expanders.setdefault(capacity,deque()).append((config,trial,slot,q,None))
        # Return the new route knowledge through the existing Z0 protocol.
        self._route_return(g)
        # Ordinary nested/relationship work stays.
        self._workspace_offer(capacity,trial,config,None,0,2,role,[source],route=g)
        if source!=role:
            self._workspace_offer(capacity,trial,config,None,0,2,source,[role],route=None)
        self._route_open_slots(role,path,actions,roster)

    def _route_return(self,g):
        # Register the archive association once, not a fabricated new primitive.
        self.core_registering=True
        try:
            b=self._associate(self.master_identity,g,association_family='workspace_routes')
            self._return_zero(self.master_identity,b,g,[],'witnessed workspace route return')
            self._release_zero(self.master_identity)
        finally:self.core_registering=False

    def _route_open_slots(self,role,path,actions,roster):
        # Independent optional branch: expose open slots in any earned split
        # capacity actually visited by the route. Do not supply a multi-role
        # recipe or choose which role will operate; the nested evaluator does.
        available={}
        for row in self.archives['shape_splits']:
            if getattr(self,'coordinate_first',False) and row['gid'] in self.coordinate_contexts and row['gid'] not in self.coordinate_ready:continue
            slots=row['data']['shape_slots']
            if len(slots)>2 and not any(q in self.zero_active for q in slots):
                available.setdefault(len(slots),row['gid'])
        for capacity in available.values():
            slots=self._existing(capacity)['data']['shape_slots'];order=deque(slots)
            ring=deque(roster)
            while ring[0]!=role:ring.rotate(-1)
            assigned={order[0]:role};selected=[role];positions=[order[0]]
            for g in actions:
                action=self._existing(g)['data']['action']
                if action=='I':
                    ring.rotate(-1);assigned[order[0]]=ring[0]
                else:
                    order.rotate(-1);assigned.setdefault(order[0],ring[0])
                selected.append(ring[0]);positions.append(order[0])
            # Unvisited capacity is still available for a later witnessed route.
            # Only filled configurations enter this multi-slot branch.
            if any(q not in assigned for q in slots):continue
            config=tuple(assigned[q] for q in slots)
            g=self.emit('workspace_routes',canonical([role,path,capacity]),{
                'route_path':path,'route_parent_path':self._existing(path)['data'].get('parent'),
                'route_actions':actions,'route_roles':selected,'route_role_pool':roster,
                'route_slot_history':positions,'route_slot_order':list(order),'route_slot':order[0],
                'route_config':list(config),'route_anchor':role,'route_selected':ring[0],
                'route_capacity':capacity,'workspace_pattern':self.live_lifecycle[role],
                'master_identity':self.master_identity,'route_mode':'open-slots',
                'kind':'independent role associations in visited earned slots'})
            for q in dict.fromkeys([g,path,capacity,*config]):self._shape_source(q);self._walk_edge(g,q,g)
            trial=self._shape_candidate(capacity,list(config),source_visit=self.source_visit,workspace_route=g)
            if config not in self.shape_config_seen.setdefault(capacity,set()):
                self.shape_config_seen[capacity].add(config)
                for slot,q in zip(slots,config):
                    self.walk_expanders.setdefault(capacity,deque()).append((config,trial,slot,q,None))
            self._route_return(g)

    def _shape_compose(self):
        super()._shape_compose()
        if self.master_identity in self.zero_active:return
        capacity=next((r['gid'] for r in self.archives['shape_splits'] if len(r['data']['shape_slots'])==2 and not any(q in self.zero_active for q in r['data']['shape_slots']) and (not getattr(self,'coordinate_first',False) or r['gid'] not in self.coordinate_contexts or r['gid'] in self.coordinate_ready)),None)
        if capacity is None:return
        # Retain all available routes, including self paths and mixed I/S
        # alternatives. Both new roles and new witnessed paths extend the
        # pending archive work; no replacement of the inherited walker.
        paths=self.archives['paths']
        # Deterministic insertion order is necessary for replay.
        prior=[r for r in self.live_lifecycle if r in self.route_roles_seen]
        for row in paths[self.route_path_cursor:]:
            for role in prior:self.route_pending.append((role,row['gid']))
        self.route_path_cursor=len(paths)
        for role in self.live_lifecycle:
            if role in self.route_roles_seen:continue
            self.route_roles_seen.add(role)
            for row in paths:self.route_pending.append((role,row['gid']))
        if self.route_pending:
            role,path=self.route_pending.popleft()
            self._route_trial(role,path,capacity)

_stage26_backlog=backlog_status
def backlog_status(e):
    d=_stage26_backlog(e);d.update({f:len(e.archives[f]) for f in ('archive_workspaces','workspace_mirrors','workspace_executions','workspace_continuations','workspace_routes')})
    d.update({'workspace_live_pending':len(e.live_waiting),'workspace_multi_pending':len(e.multi_pending),'workspace_routes_pending':len(e.route_pending)})
    return d

def sheet_resources(e,owner):
    # A character sheet is a live view over original returns. Master inheritance
    # is shared, while each ZN owns its direct witnessed associations.
    if e.resource_availability_enabled:
        inherited=e.sheet_master_returns
        local=inherited if owner==e.master_identity else e.sheet_local_returns.get(owner,{})
        # Copy only the view for callers, never duplicate archived knowledge.
        inherited={source:list(returns) for source,returns in inherited.items()}
        local={source:list(returns) for source,returns in local.items()}
    else:
        inherited={};local={}
        for row in e.archives['zero_returns']:
            ret=row['gid'];source=row['data']['source_record']
            inherited.setdefault(source,[]).append(ret)
            if owner in e._resource_owners(ret):local.setdefault(source,[]).append(ret)
    # Same direct components as recall_character; the return lists preserve
    # their original meaning. Reciprocal links separately identify evidence.
    links=e._character_parts(owner)
    for q in links:local.setdefault(q,[])
    return {'master_identity':e.master_identity,'available_resources':inherited,
            'direct_resources':local,'resource_witnesses':links,'resource_scope':('all observed discoveries, including unresolved; empty lists mean no explicit return yet; resource ID is original witness' if e.immediate_sheet_expansion else 'all returned records, including unresolved; values are existing return IDs')}

_stage26_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    # A path or a discovery address must resolve to itself, not a plane proxy.
    actual_character=character and e._existing(gid)['family'] in ('zn','plane','zero_slots')
    d=_stage26_sheet(e,path,gid,actual_character);owner=d['gid'] if actual_character else gid
    if character:d['gid']=owner
    d['workspace_history']=[{'identity':stamped_id(r),'record':r['data']} for f in ('archive_workspaces','workspace_mirrors','workspace_executions','workspace_continuations','workspace_routes') for r in e.archives[f] if owner==r['gid'] or owner in references(r)]
    if character:
        d['received_return_history']=[{'identity':stamped_id(r),'record':r['data']}
            for r in e.archives['zero_returns'] if owner in (r['data']['slot_record'],r['data']['master_identity']) or owner in r['data'].get('return_participants',[])
            or owner==r['data']['source_record'] or owner in references(e._existing(r['data']['source_record']))]
    if character and e.resource_availability_enabled:d['operational_resources']=sheet_resources(e,owner)
    d['archive_navigation']=e.recall_character(owner)
    return d

_stage30_master_return=master_sheet
def master_sheet(e):
    d=_stage30_master_return(e)
    d['return_history']=[stamped_id(r) for r in e.archives['zero_returns']]
    d['registered_roles']=[stamped_id(e._existing(q)) for q in e.roles.values()]
    if e.resource_availability_enabled:d['operational_resources']=sheet_resources(e,e.master_identity)
    d['archive_navigation']=e.recall_character(e.master_identity)
    if e.archive_capacity_enabled:d['master_resource_ceiling']=len(e.sheet_master_returns)
    return d

REF_FIELDS.update(('return_roles','return_participants','route_from','route_to','route_role','boundary_role','capacity_resource','capacity_resources'))
_stage31_validate_coverage=validate_event
def validate_event(command,args):
    if command in ('return-coverage','knowledge-connect','knowledge-reuse','resource-availability','slot-availability','character-links','immediate-sheet-expansion','closed-expression-enable','structural-execution-enable','closed-result-reuse-enable','archive-capacity-enable','recipe-roles-enable'):
        if args:raise ValueError('Use '+command)
    else:_stage31_validate_coverage(command,args)


EMERGENCE_RULES += '28. Archive workspaces: use witnessed lifecycle patterns for live foundational association, return and release; roles can be operands; ordered multiple outputs reopen earned slots. No arbitrary Python execution. The inherited scheduler and mathematical observers remain as fallback; general operational replacement not yet established.\n'

EMERGENCE_RULES += '29. Alternative workspace addressing: witnessed I selects a registered role, witnessed S selects an earned slot; actual archive paths supply alternative routes. Keep inherited walker, master cycles and all original records. Host addressing connection is user-authorised, not a discovered mathematical law. Live dispatch remains lifecycle-only.\n'

EMERGENCE_RULES += "30. Restore all Stage 28 recognition and exploration code. Index every returned association through the existing walker, distinguish its blank marker from the archived master identity, and imprint all post-genesis records on the master through the existing reciprocal witness stores. No new mathematical interpretation. Restoration is not independent-emergence certification.\n"

EMERGENCE_RULES += "31. Return connection: explicit actual master and existing role links on each original return; retain its source, binding, participating slot and provisional status. No new role inferred merely from return.\n"

EMERGENCE_RULES += "32. Preserve the Stage 31 archive version. Append explicit return-coverage activation and use the original Z0 bind/return/release protocol for each previously unreturned discovery. Maintain original records, identities and timestamps. Coverage bookkeeping is not independent discovery evidence.\n"

_fix2_debug_lookup=debug_lookup
def debug_lookup(e,parts):
    if len(parts)==3 and parts[0]=='recall':
        print(json.dumps(e.recall_resource(int(parts[1].lstrip('#')),int(parts[2].lstrip('#'))),indent=2))
        return
    _fix2_debug_lookup(e,parts)
    if e.knowledge_connection_enabled and len(parts)==2 and parts[0]=='links':
        owner=int(parts[1].lstrip('#'))
        print('Existing reciprocal walker links (association, not equivalence):')
        previous=None
        while (owner,previous) in e.walk_next:
            peer=e.walk_next[owner,previous]
            print(f'  #{peer} | witness #{e.walk_edges[owner,peer]}')
            previous=peer

EMERGENCE_RULES += '33. Reconnect actual typed references of returned discoveries and returns using the original reciprocal walker. Preserve all archived events and master progression. Activation is recorded for same-archive replay; no new role, mathematical law, or scheduling policy.\n'

EMERGENCE_RULES += '34. Retain the witnessed original split seed and make the existing unassigned slot configuration accessible to the same walker, using existing return edges. Direct split-seed traversal includes the source record’s actual references. No new slot allocation, mathematical rule or scheduler.\n'

EMERGENCE_RULES += '35. Availability precedes verification: every existing return is a resource of Z0 and inherited by ZN, including provisional records. Connect actual participating identities to returned resources through the existing walker. Admit original provisional slot configurations to existing nested exploration without waiting for resolution. Keep evidence status distinct from availability. No new mathematical law or exploration order.\n'

EMERGENCE_RULES += '36. Every witnessed splitter opens its existing independent slots to inherited resources via the existing master and blank-marker map. Preserve the original and unassigned configurations. Feed each actual ordered core split configuration into the same frontier, irrespective of its evidence status or role type. No new selector, counter, slot allocator, execution rule or scheduler.\n'

EMERGENCE_RULES += '37. Character-sheet expansion: the existing reciprocal return links update a shared master view and direct ZN views automatically. Existing association calls recall original records from those views, with inherited access and actual return provenance. Views are rebuildable from the original archive; no new event, scheduler, mathematical rule or confirmation gate.\n'

EMERGENCE_RULES += '38. All explicitly imprinted archive participants are addressable character resources. Recall resolves the original record and its current witnessed links; the existing return map and walker expand automatically. Archive activation preserves earlier replay. Returned route comparisons are selectable roles at ordinary explorer starts, in either witnessed direction. Original branches and the inherited queue remain. No new mathematical rule or ranking.\n'

EMERGENCE_RULES += '39. Immediate character-sheet expansion: each original discovery is available at append time through the same master and participant views and reciprocal walker. The original ID is its discovery witness. Explicit return IDs remain distinct; no new mathematical rule, role, selector, or exploration order. Historic records remain unchanged.\n'

EMERGENCE_RULES += '40. Character recall exposes every existing reciprocal component alongside original returns. Attribute lookup and splitter traversal recall the same original addresses. No new relationship, return, selection rule or archive event.\n'

def search_characters(e, query):
    """Read-only attribute lookup through existing returned character resources.

    Text searches recorded field names, text values and family names. FIELD=VALUE
    matches a recorded field exactly. Numeric queries reuse ArchiveIndex.direct.
    Master inheritance is not mistaken for direct ZN participation.
    """
    query=query.strip()
    if not query:raise ValueError('Use search ATTRIBUTE or search FIELD=VALUE')
    term=query.casefold()
    resources=sheet_resources(e,e.master_identity)['available_resources']
    numeric=None
    if '=' not in query:
        try:number_query(query)
        except ValueError:pass
        else:numeric=ArchiveIndex(e).direct(query)[0]
    def norm(x):return str(x).casefold()
    def fields(obj):
        if isinstance(obj,dict):
            for k,v in obj.items():
                yield k,v
                yield from fields(v)
        elif isinstance(obj,(list,tuple)):
            for v in obj:yield from fields(v)
    def text_values(obj):
        if isinstance(obj,str):yield obj
        elif isinstance(obj,dict):
            for k,v in obj.items():
                yield k
                yield from text_values(v)
        elif isinstance(obj,(list,tuple)):
            for v in obj:yield from text_values(v)
    def matches(row):
        if numeric is not None:return row['gid'] in numeric
        if '=' in query:
            field,value=(x.strip().casefold() for x in query.split('=',1))
            if not field:raise ValueError('Missing attribute name')
            if field=='family':return norm(row['family'])==value
            return any(norm(k)==field and not isinstance(v,(dict,list,tuple)) and norm(v)==value for k,v in fields(row['data']))
        return any(term in norm(v) for v in (row['family'],*text_values(row['data'])))
    hits={};chars={}
    for source,returns in resources.items():
        row=e._existing(source)
        if not matches(row):continue
        hits[source]={'family':row['family'],'return_witnesses':list(returns)}
        for ret in returns:
            owners=e.sheet_return_owners.get(ret) if e.resource_availability_enabled else None
            if owners is None:owners=e._resource_owners(ret)
            for owner in owners:
                chars.setdefault(owner,{}).setdefault(source,[]).append(ret)
        if e.immediate_sheet_expansion:
            # A discovery is searchable even before its explicit return.
            for owner in e._discovery_owners(row):
                chars.setdefault(owner,{}).setdefault(source,[])
            # The reciprocal map also leads from a resource to every existing
            # character which can recall that component directly.
            for owner in e._character_parts(source):
                chars.setdefault(owner,{}).setdefault(source,[])
    return {'query':query,'matching_resources':hits,
            'characters':[{'gid':owner,'family':e._existing(owner)['family'],
                           'identity':stamped_id(e._existing(owner)),
                           'matching_direct_resources':links}
                          for owner,links in sorted(chars.items())],
            'scope':'Recorded attributes, direct return participants and existing reciprocal resource links; not inferred equivalence.'}


def main():
    if '--version' in sys.argv:
        print(BUILD_VERSION, '| archive format:', VERSION);return
    if '--rules' in sys.argv:print(EMERGENCE_RULES);return
    if "--recover-preview" in sys.argv:
        with open(sys.argv[sys.argv.index("--recover-preview")+1],encoding="utf-8") as f: print(json.dumps(recover_preview(json.load(f)),indent=2))
        return
    path=ARCHIVE
    if '--archive' in sys.argv:
        path=sys.argv[sys.argv.index('--archive')+1]
    if '--repair-scan' in sys.argv:
        print(json.dumps(repair_scan(path),indent=2));return
    if '--repair-expand' in sys.argv:
        print(json.dumps(repair_expand(path,int(sys.argv[sys.argv.index('--repair-expand')+1])),indent=2));return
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
    if not e.shape_enabled:
        if path!=ARCHIVE and initial_exists and '--import-archive' not in sys.argv:
            raise ValueError('Preserve old archive: use --archive NEW --import-archive OLD')
        e.event('shape-enable',[]);save(e,path)
    if not e.return_coverage_enabled:
        e.event('return-coverage',[]);save(e,path)
    if not e.knowledge_connection_enabled:
        e.event('knowledge-connect',[]);save(e,path)
    if not e.knowledge_reuse_enabled:
        e.event('knowledge-reuse',[]);save(e,path)
    if not e.resource_availability_enabled:
        e.event('resource-availability',[]);save(e,path)
    if not e.slot_availability_enabled:
        e.event('slot-availability',[]);save(e,path)
    if not e.character_links_enabled:
        e.event('character-links',[]);save(e,path)
    if not e.immediate_sheet_expansion:
        e.event('immediate-sheet-expansion',[]);save(e,path)
    if not e.closed_expression_enabled:
        e.event('closed-expression-enable',[]);save(e,path)
    if not e.structural_execution_enabled:
        e.event('structural-execution-enable',[]);save(e,path)
    if not e.closed_result_reuse_enabled:
        e.event('closed-result-reuse-enable',[]);save(e,path)
    if not e.archive_capacity_enabled:
        e.event('archive-capacity-enable',[]);save(e,path)
    if not e.recipe_roles_enabled:
        e.event('recipe-roles-enable',[]);save(e,path)
    if not e.coordinate_first:
        e.event('coordinate-first-enable',[]);save(e,path)
    if not e.universal_learning:
        e.event('universal-learning-enable',[]);save(e,path)
    if not e.reciprocal_learning:
        e.event('reciprocal-learning-enable',[]);save(e,path)
    if not e.birth_inheritance:
        e.event('birth-inheritance-enable',[]);save(e,path)
    if e.constructor_address is None:
        e.event('constructor-enable',[]);save(e,path)
    if not e.directional_spring:
        e.event('directional-spring-enable',[]);save(e,path)
    if not e.shared_location_enabled:
        e.event('shared-location-enable',[]);save(e,path)
    if not e.typed_execution_enabled:
        e.event('typed-execution-enable',[]);save(e,path)
    if not e.core_definitions_enabled:
        e.event('core-definitions-enable',[]);save(e,path)
    if not e.operational_reuse_enabled:
        e.event('operational-reuse-enable',[]);save(e,path)
    if not e.recursive_splitter_enabled:
        e.event('recursive-splitter-enable',[]);save(e,path)
    if not e.recursive_merger_enabled:
        e.event('recursive-merger-enable',[]);save(e,path)
    if not e.local_pre_return_enabled:
        e.event('local-pre-return-enable',[]);save(e,path)
    if not e.master_update_enabled:
        e.event('master-update-enable',[]);save(e,path)
    if not e.zn_inheritance_enabled:
        e.event('zn-inheritance-enable',[]);save(e,path)
    if not e.execution_recovery_enabled:
        e.event('execution-recovery-enable',[]);save(e,path)
    if not e.witnessed_operand_enabled:
        e.event('witnessed-operand-enable',[]);save(e,path)
    if not e.unassigned_slots_enabled:
        e.event('unassigned-slots-enable',[]);save(e,path)
    if not e.zero_holder_enabled:
        e.event('zero-holder-enable',[]);save(e,path)
    if not e.symbolic_wabbits_enabled:
        e.event('symbolic-wabbits-enable',[]);save(e,path)
    if not e.expression_import_enabled:
        e.event('expression-import-enable',[]);save(e,path)
    if not e.recursive_workspace_enabled:
        e.event('recursive-workspace-enable',[]);save(e,path)
    if not e.four_plane_workspace_enabled:
        e.event('four-plane-workspace-enable',[]);save(e,path)
    if not e.emerged_function_reuse_enabled:
        e.event('emerged-function-reuse-enable',[]);save(e,path)
    if not e.z0_restoration_enabled:
        e.event('z0-restoration-enable',[]);save(e,path)
    if not e.mixed_order_enabled:
        e.event('mixed-order-enable',[]);save(e,path)
    if not e.reciprocal_upgrades_enabled:
        e.event('reciprocal-upgrades-enable',[]);save(e,path)
    if not e.mixed_shortcuts_enabled:
        e.event('mixed-shortcuts-enable',[]);save(e,path)
    if not e.component_composition_enabled:
        e.event('component-composition-enable',[]);save(e,path)
    if not e.shared_merger_enabled:
        e.event('shared-merger-enable',[]);save(e,path)
    if not e.directional_shortcuts_enabled:
        e.event('directional-shortcuts-enable',[]);save(e,path)
    if not e.compatible_continuation_enabled:
        e.event('compatible-continuation-enable',[]);save(e,path)
    if not e.local_wabbits_enabled:
        e.event('local-wabbits-enable',[]);save(e,path)
    if not e.path_shapes_enabled:
        e.event('path-shapes-enable',[]);save(e,path)
    if not e.verified_continuation_enabled:
        e.event('verified-continuation-enable',[]);save(e,path)
    if not e.wabbit_recall_enabled:
        e.event('wabbit-recall-enable',[]);save(e,path)
    if not e.live_sharing_enabled:
        e.event('live-sharing-enable',[]);save(e,path)
    if not e.primitive_wabbits_enabled:
        e.event('primitive-wabbits-enable',[]);save(e,path)
    if '--recovery-import' in sys.argv:
        source=sys.argv[sys.argv.index('--recovery-import')+1]
        import_recovery_learning(e,source);save(e,path)
    witness_sync(e,path)
    print(UI_VERSION,'| archive:',path)
    if not any(r['data']['command']=='ordered' for r in e.archives['events']):
        budget=startup_budget()
        if budget:
            e.event('ordered',[budget]); save(e,path)
        else:print('Startup exploration deferred by explicit --startup 0; use run N.')
    print('Type help for simple commands; wabbits lists earned identities.')
    if '--legacy-status' in sys.argv:compact_status(e);zero_status(e);zn_status(e)
    else:print(wabbit_summary(e))
    browser=ArchiveBrowser(e);browser.archive_path=path
    if '--once' in sys.argv: return
    while True:
        try:
            parts=input('EIE> ').strip().split()
            if not parts: continue
            cmd=parts[0].lower()
            if cmd in ('quit','exit'): return
            if browser.handle(parts):continue
            if cmd in ('help','?') and len(parts)==1: print(WABBIT_HELP);continue
            if cmd=='help' and parts[1:]==['all']: help_text(); print(WABBIT_HELP);continue
            if cmd in ('wabbit','wabbits','archive','next','prev'): browser.command(parts);continue
            if cmd in ('help','?'): help_text(); print('zero ID | recover-preview FILE (read-only)');zero_status(e);print('role-status | role-work N | expression-work N | shape-work N | shape-split WITNESS | shape-merge SHAPE | shape-join SHAPE | shape-apply SHAPE ROLE_SLOT OPERAND_SLOT [OPERAND_SLOT] | role-apply ROLE_ID INPUT_ID [INPUT_ID]');print('search ATTRIBUTE | search FIELD=VALUE | zn ID | recall ID | recall OWNER RESOURCE');print('master | backlog | catchup N | traversals | patterns | shape-evaluate SHAPE | discovery ID | first-discoveries | offline: --archive FILE --repair-scan / --repair-work N / --repair-export NEW');continue
            if cmd=='zero':
                if len(parts)!=2: raise ValueError('Use zero ID')
                print(json.dumps(zero_out(e,int(parts[1].lstrip('#'))),indent=2)); continue
            if cmd=='recover-preview':
                if len(parts)<2: raise ValueError('Use recover-preview FILE')
                with open(' '.join(parts[1:]),encoding='utf-8') as f: print(json.dumps(recover_preview(json.load(f)),indent=2))
                continue
            if cmd=='version': print(BUILD_VERSION, '| archive format:', VERSION);continue
            if cmd=='rules': print(EMERGENCE_RULES);continue
            if cmd=='backlog': print(json.dumps(backlog_status(e),indent=2));continue
            if cmd=='master': print(json.dumps(master_sheet(e),indent=2));continue
            if cmd=='search':
                result=search_characters(e,' '.join(parts[1:]))
                print(f"{len(result['matching_resources'])} matching resources; {len(result['characters'])} directly associated character sheets.")
                for character in result['characters']:
                    owner=character['gid'];ids=character['matching_direct_resources']
                    print(f"#{owner} {character['family']} | resources: "+', '.join('#'+str(q) for q in ids))
                print('Use zn ID for the full character sheet; who ID for a matching resource; master for Z0.')
                continue
            if cmd=='traversals':
                for r in e.archives['traversals']:print(json.dumps(r,ensure_ascii=False))
                continue
            if cmd=='patterns':
                for r in e.archives['traversal_patterns']:print(json.dumps(r,ensure_ascii=False))
                continue
            if cmd=='status': compact_status(e);zero_status(e);zn_status(e); print(json.dumps(role_status(e),indent=2)); continue
            if cmd=='role-status':print(json.dumps(role_status(e),indent=2));continue
            if cmd=='zero-status':zero_status(e);zn_status(e);continue
            if cmd=='recall':
                if len(parts)==2:result=e.recall_character(int(parts[1].lstrip('#')))
                elif len(parts)==3:result=e.recall_resource(int(parts[1].lstrip('#')),int(parts[2].lstrip('#')))
                else:raise ValueError('Use recall ID or recall OWNER RESOURCE')
                print(json.dumps(result,indent=2));continue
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
            if cmd in ('role-work','expression-work','shape-work','catchup'):
                args=[int(x) for x in parts[1:]] or [64]
            elif cmd in ('role-apply','shape-split','shape-merge','shape-apply','shape-join','shape-evaluate'):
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
            event_tick=len(e.archives['events'])
            try:
                e.event(cmd,args); save(e,path)
            except Exception:
                e=load(path);browser=ArchiveBrowser(e);browser.archive_path=path
                raise
            print(f'{len(e.records)-before} new Z0 records saved.')
            if '--legacy-status' in sys.argv:compact_status(e);zero_status(e);zn_status(e)
            else:print(wabbit_summary(e))
            if cmd in ('zero-open','zn-open'):
                opened=e.keys.get(('zn',canonical(['general-event',event_tick])))
                if opened is not None:print('Unassociated ZN #'+str(opened))
        except EOFError:return
        except (ValueError,KeyError,IndexError,OSError) as ex: print('ERROR:',ex)
        except (EOFError,KeyboardInterrupt): print('\nExiting; last completed saved event retained.'); return

EMERGENCE_RULES += '38. Existing merger closes a complete ordered slot trial of any resource type. The first actual closure witnesses the boundary role (); output is a ZN with the original components, not an asserted mathematical result. Preserve original literal mergers, open trials, and all historical records.\n'

EMERGENCE_RULES += '39. Existing live workspace also invokes the established structural splitter and merger for actual closed structures and ordered operands, using earned capacity and the existing nested witness index. Unsupported combinations remain unresolved; no arithmetic result generator.\n'

EMERGENCE_RULES += '41. A closed expression may offer its own witnessed complete nested reduction as an additional operand branch through the existing boundary role and nested index. Preserve the original enclosure and unresolved alternatives; no new mathematical law, selector, slot count or schedule.\n'

EMERGENCE_RULES += '43. Existing I and S actions become available as roles using actual path transitions. Mixed literal recipes can be split into independently witnessed primitive path operands using the existing splitter. No arithmetic equivalence or novel execution result is supplied.\n'

# Stage 44: experimental coordinate-first earned capacity. Historical events
# replay through Stage 43 unchanged until the explicit activation event.
Stage43Engine = Engine
_stage43_validate = validate_event
FAMILIES += ('coordinate_learning','coordinate_executions')
REF_FIELDS.update(('coordinate_counter','coordinate_slot','coordinate_anchor',
    'coordinate_role','coordinate_learning','coordinate_execution','coordinate_visits',
    'coordinate_path','coordinate_actions','coordinate_shape','coordinate_capacity'))
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage44_coordinate_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage44 experimental (earned capacity, coordinate-first)'

def validate_event(command,args):
    if command=='coordinate-first-enable':
        if args:raise ValueError('Use coordinate-first-enable')
    else:_stage43_validate(command,args)

class Engine(Stage43Engine):
    def __init__(self,*args,**kwargs):
        self.coordinate_first=False
        self.coordinate_contexts={}
        self.coordinate_ready=set()
        self.coordinate_pending=deque()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='coordinate-first-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.recipe_roles_enabled:raise ValueError('Enable recipe roles first')
        if self.coordinate_first:raise ValueError('Coordinate-first already enabled')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.coordinate_first=True
        if self.return_coverage_enabled:self._complete_returns()

    def _slot_descriptor(self,slot):
        if self.coordinate_first and self._existing(slot)['family']=='paths':
            # A path identity itself is an available Z0 transformation address.
            # Its original immutable recipe/state are not modified by binding.
            return {'mode':'general','accept_family':'*'}
        return super()._slot_descriptor(slot)

    def _earned_capacity(self,width):
        # width is a host request to find a witness, not a mathematical counter.
        for units,g in self.counters.items():
            if len(units)!=width or not units:continue
            row=self._existing(g);d=row['data']
            if row['family']!='counter' or d['units']!=units:continue
            recipe=d['recipe'];target=self._existing(d['path'])
            if recipe!=units.replace('1','S') or target['data']['recipe']!=recipe:continue
            tokens=[];prefix=''
            for action in recipe:
                prefix+=action
                p=self._existing(self.paths[prefix]);pd=p['data']
                e=self._existing(pd['execution']);ed=e['data']
                if e['family']!='primitives' or ed['action']!='S' or pd['action']!='S':
                    raise ValueError('Counter requires actual S executions')
                if ed['before']!=self._existing(pd['parent'])['data']['state'] or ed['after']!=pd['state']:
                    raise ValueError('Counter transition witness mismatch')
                tokens.append(p['gid'])
            return g,tokens
        return None

    def _shape_split(self,g,capacity=None,components=None):
        if not self.coordinate_first or capacity is None:
            return super()._shape_split(g,capacity=capacity,components=components)
        if 'split' not in self.roles or 'I' not in self.roles or 'S' not in self.roles:return None
        earned=self._earned_capacity(capacity)
        if earned is None:return None
        counter,tokens=earned
        key=canonical(['coordinate-first-capacity',counter])
        shape=self.keys.get(('shape_splits',key))
        if shape is not None:return shape
        # Existing splitter and Z0 slot constructor, using the actual count
        # ancestry as capacity receipts. No candidate components at birth.
        root=self.paths[''];plane=self._origin_plane(root);slots=[]
        for token in tokens:
            slots.append(self._open_zero(canonical(['shape-slot',key,token]),mode='general',accept_family='*',
                origin_plane=plane,parent_zn=self.master_identity,shape_witness=counter,capacity_resource=token))
        shape=self.emit('shape_splits',key,{'shape_witness':counter,'applied_role':self.roles['split'],
            'path':root,'shape_components':[0 for q in slots],'shape_slots':slots,'segments':[],
            'master_identity':self.master_identity,'capacity_resources':tokens,'coordinate_counter':counter,
            'kind':'earned counter splitter; blank coordinate exploration'})
        for slot in slots:
            self.shape_slot_pool.append(slot);self.shape_owner[slot]=shape
            self._shape_source(slot);self._walk_edge(shape,slot,shape)
            self._walk_edge(slot,self.master_identity,shape);self._walk_edge(slot,0,shape)
        # Actual role evidence determines the available foundational actions.
        roster=[(name,self.roles[name]) for name in ('I','S')]
        roster.sort(key=lambda item:self._existing(item[1])['data']['evidence'])
        actions=deque(roster);contexts=[]
        for slot in slots:
            action,role=actions[0];actions.rotate(-1)
            contexts.append({'slot':slot,'path':root,'first':action,'turn':'','visits':[], 'started':False})
        self.coordinate_contexts[shape]=contexts;self.coordinate_pending.append(shape)
        return shape

    def _available_shape(self,width,witness,components=None):
        if not self.coordinate_first:return super()._available_shape(width,witness,components)
        for row in self.archives['shape_splits']:
            d=row['data'];slots=d['shape_slots'];g=row['gid']
            if len(slots)!=width or any(q in self.zero_active for q in slots):continue
            if g in self.coordinate_contexts and g not in self.coordinate_ready:continue
            if d.get('capacity_resources') and g not in self.coordinate_ready:continue
            return g
        g=self._shape_split(witness,capacity=width,components=components)
        return g if g in self.coordinate_ready else None

    def _coordinate_pass(self):
        # Invoked by the existing master orientation hook, not a replacement
        # scheduler. Each available slot takes one actual I/S transition per
        # pass, with independent path history and the original I-cycle order.
        if 'split' not in self.roles or 'I' not in self.roles or 'S' not in self.roles:return
        units=self.ordered_units
        if units and units in self.counters:
            self._shape_split(self.counters[units],capacity=len(units))
        if not self.coordinate_pending:return
        shape=self.coordinate_pending[0];contexts=self.coordinate_contexts[shape]
        if any(c['slot'] in self.zero_active for c in contexts):return
        pending=[]
        for c in contexts:
            if c.get('done'):continue
            slot=c['slot'];anchor=c['path'];p=self._existing(anchor)['data']
            action=c['first'] if not c['started'] else ('S' if c['turn']=='IIII' else 'I')
            role=self.roles[action]
            binding=self._associate(slot,anchor,association_family='paths',shape_record=shape)
            l=self.emit('coordinate_learning',canonical([slot,anchor,role]),{
                'coordinate_shape':shape,'coordinate_slot':slot,'coordinate_anchor':anchor,
                'coordinate_role':role,'binding_record':binding,
                'kind':'associate witnessed action with current path; attempted, not verified result'})
            recipe=p['recipe']+action;known=recipe in self.paths
            result,state=self.walk(recipe)
            d=self._existing(result)['data'];execution=self._existing(d['execution'])
            if d['parent']!=anchor or execution['data']['before']!=p['state'] or execution['data']['after']!=list(state) or execution['data']['action']!=action:
                raise ValueError('Coordinate execution must have actual transition witness')
            x=self.emit('coordinate_executions',canonical([slot,l]),{
                'coordinate_shape':shape,'coordinate_slot':slot,'coordinate_learning':l,
                'coordinate_role':role,'coordinate_anchor':anchor,'coordinate_path':result,
                'coordinate_execution':execution['gid'],'state':list(state),
                'kind':'existing transition recall' if known else 'executed foundational transition'})
            c['path']=result;c['visits'].append(x)
            if not c['started']:c['started']=True
            elif action=='I':c['turn']+='I'
            else:c['done']=True
            pending.append((slot,binding,result,x))
        # All local learn/execute records in the batch exist before the first
        # explicit return of this batch. Existing discovery imprints remain immediate.
        for slot,binding,result,x in pending:
            self._return_zero(slot,binding,result,[result],'coordinate execution return',coordinate_execution=x)
            self._release_zero(slot)
        if not all(c.get('done') for c in contexts):
            if getattr(self,'universal_learning',False):self.coordinate_pending.rotate(-1)
            return
        self.coordinate_pending.popleft();self.coordinate_ready.add(shape)
        # Only actual recorded coordinates supply the first candidate. No
        # geometric formula or supplied numerical result. Use existing merger.
        sources=[c['path'] for c in contexts]
        self._shape_candidate(shape,sources,coordinate_visits=[x for c in contexts for x in c['visits']])
        self._connect_split_slots(shape)
        self.shape_trials_queue.append(shape)

    def _workspace_pass(self,local_paths=False):
        if self.coordinate_first and local_paths:self._coordinate_pass()
        return super()._workspace_pass(local_paths=local_paths)

    def _shape_candidate(self,shape,sources,**progress):
        if not self.coordinate_first:return super()._shape_candidate(shape,sources,**progress)
        if shape in self.coordinate_contexts and shape not in self.coordinate_ready:
            raise ValueError('Coordinate splitter is still exploring; candidate must remain empty')
        d=self._existing(shape)['data'];slots=d['shape_slots']
        if len(sources)!=len(slots):raise ValueError('Earned capacity required')
        key=canonical([shape,sources]);old=self.keys.get(('shape_trials',key))
        if old is not None:return old
        bindings=[]
        for slot,source in zip(slots,sources):
            if source is None:continue
            r=self._existing(source)
            b=self._associate(slot,source,association_family=r['family'],shape_record=shape)
            bindings.append((slot,b,source))
        # Learn the ordered association before invoking the existing closure;
        # neither the trial nor its closure asserts a mathematical answer.
        trial=self.emit('shape_trials',key,{'shape_record':shape,'shape_slots':slots,'shape_sources':sources,
            'binding_records':[b for _,b,_ in bindings],'kind':'ordered association candidate; not a mathematical law',**progress})
        if self.closed_expression_enabled:self._shape_merge(shape,trial=trial)
        if all(q is not None and self._existing(q)['family']=='paths' for q in sources):self._shape_queue_join(shape,sources)
        else:self._shape_witness_trial(shape,sources,trial)
        for slot,b,source in bindings:
            paths=[source] if self._existing(source)['family']=='paths' else []
            self._return_zero(slot,b,source,paths,'counter-witnessed expression association')
            self._release_zero(slot)
        return trial

EMERGENCE_RULES += """44. Z0 is universal association and transformation capability. Every actual path is an available Z0-derived transformation address; original identities and discoveries survive.
45. Earned counts are reusable search and splitter parameters. Witnessed duality permits independent I and S exploration. No separate mathematical counter or archive-size-derived count.
46. Splitter precedence: open independent blank slots to an actual earned count. New coordinate workspaces do not receive candidate components before their own plane exploration.
47. Association, learn and execute precede explicit return of the local attempt. Preserve unresolved associations, evidence, identity and time imprints. Existing return and release mechanisms remain.
48. Stage 44 experimental connection: coordinate-first batches use the existing master orientation hook and actual primitive transitions. Legacy witnesses and scheduler are preserved, not certified independently emergent. The supplied connection is not a discovered law.
"""


# Stage 45: user-authorised shared learning connection. The master owns the
# original resources; descendant learning cursors are references, not copies.
Stage44Engine = Engine
_stage44_validate = validate_event
FAMILIES += ('universal_learning','learning_lineages')
REF_FIELDS.update(('learning_owner','learning_source','learning_binding',
    'learning_record','learning_parent','learning_counter','learning_token',
    'learning_predecessor','learning_shape','learning_witness'))
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'eie_foundation_v0_6_stage45_learning_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage45 (counter-expanded inherited learning)'

def validate_event(command,args):
    if command=='universal-learning-enable':
        if args:raise ValueError('Use universal-learning-enable')
    else:_stage44_validate(command,args)

class Engine(Stage44Engine):
    def __init__(self,*args,**kwargs):
        self.universal_learning=False
        self.learning_by_binding={}
        self.learning_lineage={}
        self.learning_token_owner={}
        self.learning_cursor={}
        self.learning_offers={}
        self.learning_open_shapes=[]
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='universal-learning-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.coordinate_first:raise ValueError('Enable coordinate-first first')
        if self.universal_learning:raise ValueError('Universal learning already enabled')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.universal_learning=True
        for shape in self.coordinate_contexts:self._inherit_learning(shape)
        if self.return_coverage_enabled:self._complete_returns()

    def _inherit_learning(self,shape):
        d=self._existing(shape)['data']
        if shape not in self.learning_open_shapes:self.learning_open_shapes.append(shape)
        for slot,token in zip(d['shape_slots'],d['capacity_resources']):
            if slot in self.learning_lineage:continue
            predecessor=self.learning_token_owner.get(token)
            link=self.emit('learning_lineages',canonical([shape,slot]),{
                'learning_owner':slot,'learning_parent':self.master_identity,
                'learning_predecessor':predecessor,'learning_counter':d['coordinate_counter'],
                'learning_token':token,'learning_shape':shape,
                'kind':'shared master inheritance; prior counter-unit lineage, not copied archive'})
            self.learning_lineage[slot]=link
            self.learning_token_owner[token]=slot
            # Existing reciprocal master walk, anchored to actual earned token;
            # descendants inherit the predecessor's current search position.
            self.learning_cursor[slot]=self.learning_cursor.get(predecessor,token)
            self.learning_offers[slot]=[]
            self._walk_edge(slot,self.master_identity,link)
            self._walk_edge(slot,token,link)
            if predecessor is not None:self._walk_edge(slot,predecessor,link)

    def _shape_split(self,g,capacity=None,components=None):
        shape=super()._shape_split(g,capacity=capacity,components=components)
        if self.universal_learning and shape in self.coordinate_contexts:
            self._inherit_learning(shape)
        return shape

    def _associate(self,slot,source,**details):
        # Universal common hook for genuine associations, regardless of family.
        # Coverage/registration is bookkeeping, not a fresh learning attempt.
        binding=super()._associate(slot,source,**details)
        if not self.universal_learning or details.get('return_coverage') or self.core_registering:return binding
        source=self._existing(binding)['data']['source_record']
        witness=self.walk_edges.get((slot,source)) or self.walk_edges.get((self.master_identity,source))
        l=self.emit('universal_learning',str(binding),{
            'learning_owner':slot,'learning_source':source,'learning_binding':binding,
            'learning_parent':self.master_identity,'learning_witness':witness,
            'kind':'actual association learning attempt; no asserted mathematical result'})
        self.learning_by_binding[binding]=l
        return binding

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        if self.universal_learning and binding in self.learning_by_binding:
            details.setdefault('learning_record',self.learning_by_binding[binding])
        return super()._return_zero(slot,binding,source,paths,mode,**details)

    def _learning_capacity_pass(self):
        # The newest earned splitter provides the active learning cohort.
        # Every slot attempts one independently inherited association, using
        # the SAME reciprocal walker as other workspaces. Earlier cohorts and
        # their original coordinate/frontier work remain live and archived.
        if not self.learning_open_shapes:return
        shape=self.learning_open_shapes[-1];d=self._existing(shape)['data']
        pending=[]
        for slot in d['shape_slots']:
            if slot in self.zero_active:continue
            previous=self.learning_cursor[slot]
            source=self.walk_next.get((self.master_identity,previous))
            if source is None:continue # resume when master expands
            self.learning_cursor[slot]=source
            self.recall_resource(slot,source)
            b=self._associate(slot,source,association_family=self._existing(source)['family'],learning_shape=shape)
            pending.append((slot,b,source))
            self.learning_offers[slot].append(source)
        # The binding itself is the executed association; do not claim that
        # recalling an arbitrary record executes its mathematical function.
        for slot,b,source in pending:
            paths=[source] if self._existing(source)['family']=='paths' else []
            self._return_zero(slot,b,source,paths,'inherited learning association return',learning_shape=shape)
            self._release_zero(slot)
        # Only coordinate-ready shapes can receive actual expression trials.
        # Publish learned options through the existing frontier, not a forced
        # shape or a new role-specific dispatcher. Nested explorer handles
        # role/operand combinations using its already witnessed mechanisms.
        for candidate in self.learning_open_shapes:
            if candidate not in self.coordinate_ready:continue
            slots=self._existing(candidate)['data']['shape_slots']
            for slot in slots:
                for source in self.learning_offers[slot]:
                    config=tuple(source if q==slot else 0 for q in slots)
                    self._walk_enqueue(candidate,config,seed=candidate)
                self.learning_offers[slot].clear()

    def _workspace_pass(self,local_paths=False):
        if not self.universal_learning:return super()._workspace_pass(local_paths=local_paths)
        # Reuse Stage44's coordinate pass, then the inherited Stage43 work.
        # Do not invoke Stage44 twice; the master orientation remains intact.
        if local_paths:
            self._coordinate_pass()
            self._learning_capacity_pass()
        return Stage43Engine._workspace_pass(self,local_paths=local_paths)

EMERGENCE_RULES += """49. The master Z0 grows through every actual discovery. Every descendant inherits the same expanding master resource view; local identity and history survive.
50. Every earned count expands learning as well as coordinate exploration. Existing splitter slots inherit the counter-unit lineage and use the same reciprocal resource walk. No independent mathematical learning counter.
51. Every genuine association participates in the common learning record before explicit return. Association is an actual attempted operation, not proof of a mathematical relationship. Archive coverage and registration are not independent learning evidence.
52. Earned resources are available in primitive ZN slots regardless of family or provisional status. A seed is a choice, never a compulsory coordinate candidate. Coordinate-first shape formation remains intact; learned choices enter the existing frontier and nested explorer.
53. Stage 45 is an experimental supplied connection of existing infrastructure. The master orientation order, previous records, earlier cohorts and pending alternatives survive. Universal availability is not universal executable-role certification.
"""


# Stage 46: reciprocal learning plus evidence-driven recovery adapter.
# Keep older event replay byte-compatible: activation is explicit.
Stage45Engine = Engine
_stage45_validate = validate_event
FAMILIES += ('recovery_learning',)
REF_FIELDS.update(('recovery_target','recovery_slot','recovery_counter','recovery_splitter',
                   'recovery_lineage','recovery_from','recovery_to','recovery_witnesses'))
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'eie_foundation_v0_6_stage46_recovery_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage46 (reciprocal learning / recovery exploration)'

def validate_event(command,args):
    if command=='reciprocal-learning-enable':
        if args:raise ValueError('Use reciprocal-learning-enable')
    elif command=='recovery-learning-import':
        if len(args)!=1 or not isinstance(args[0],dict):raise ValueError('Expected a recovery observation')
        d=args[0]
        if set(d)!={'recovery_target','recovery_slot','recovery_counter','recovery_splitter','recovery_lineage','recovery_from','recovery_to','recovery_witnesses','direction','route_kind','observation','source_head'}:raise ValueError('Bad recovery observation fields')
        for k in ('recovery_target','recovery_slot','recovery_counter','recovery_splitter','recovery_lineage','recovery_from','recovery_to'):
            if type(d[k]) is not int or d[k]<=0:raise ValueError('Bad recovery identity')
        if not isinstance(d['recovery_witnesses'],list) or any(type(x) is not int or x<=0 for x in d['recovery_witnesses']):raise ValueError('Bad recovery witnesses')
        if d['direction'] not in ('forward','backward') or d['route_kind'] not in ('anchor','reference','imprint','chronological','reciprocal-reference') or not isinstance(d['observation'],str) or not isinstance(d['source_head'],str):raise ValueError('Bad recovery observation')
    else:_stage45_validate(command,args)

class Engine(Stage45Engine):
    def __init__(self,*args,**kwargs):
        self.reciprocal_learning=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command=='reciprocal-learning-enable':
            validate_event(command,args)
            if not self.universal_learning or self.reciprocal_learning:raise ValueError('Requires unupgraded universal learning')
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            self.reciprocal_learning=True
            if self.return_coverage_enabled:self._complete_returns()
            return
        if command=='recovery-learning-import':
            validate_event(command,args)
            if not self.reciprocal_learning:raise ValueError('Enable reciprocal learning first')
            d=dict(args[0]); refs=references({'data':d})
            for gid in refs:self._existing(gid)
            sd=self._existing(d['recovery_splitter'])['data'];ld=self._existing(d['recovery_lineage'])['data']
            if (self._existing(d['recovery_splitter'])['family']!='shape_splits' or self._existing(d['recovery_lineage'])['family']!='learning_lineages'
                or sd.get('coordinate_counter')!=d['recovery_counter'] or d['recovery_slot'] not in sd['shape_slots']
                or ld['learning_owner']!=d['recovery_slot'] or ld['learning_shape']!=d['recovery_splitter']):raise ValueError('Recovery lineage mismatch')
            a,b=d['recovery_from'],d['recovery_to'];kind=d['route_kind']
            if kind in ('reference','reciprocal-reference') and not (a in references(self._existing(b)) or b in references(self._existing(a))):raise ValueError('Missing typed recovery link')
            if kind=='chronological' and abs(a-b)!=1:raise ValueError('Not adjacent archive identities')
            if kind=='anchor' and not a==b==d['recovery_target']:raise ValueError('Bad recovery root')
            key=canonical(d)
            if ('recovery_learning',key) in self.keys:return
            self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
            g=self.emit('recovery_learning',key,{**d,'kind':'recorded maintenance observation; not independent mathematics or original timestamp'})
            # Reuse common learning and explicit return when the master is free.
            # The imported observation is new maintenance knowledge, never a new
            # original timestamp or a proven general recovery law.
            if self.master_identity not in self.zero_active:
                b=self._associate(self.master_identity,g,association_family='recovery_learning')
                self._return_zero(self.master_identity,b,g,[],'imported recovery learning return')
                self._release_zero(self.master_identity)
            if self.return_coverage_enabled:self._complete_returns()
            return
        return super().event(command,args)

    def _learning_capacity_pass(self):
        if not self.reciprocal_learning:return super()._learning_capacity_pass()
        # Each already-earned cohort retains its original identity and cursor.
        # One existing master-resource successor per available slot, per pass.
        # Do not reset earlier cohorts or fill blank coordinate candidates.
        pending=[]
        for shape in tuple(self.learning_open_shapes):
            for slot in self._existing(shape)['data']['shape_slots']:
                if slot in self.zero_active:continue
                source=self.walk_next.get((self.master_identity,self.learning_cursor[slot]))
                if source is None:continue
                self.recall_resource(slot,source)
                b=self._associate(slot,source,association_family=self._existing(source)['family'],learning_shape=shape)
                self.learning_cursor[slot]=source
                self.learning_offers[slot].append(source)
                pending.append((shape,slot,b,source))
        for shape,slot,b,source in pending:
            self._return_zero(slot,b,source,[source] if self._existing(source)['family']=='paths' else [],
                              'inherited learning association return',learning_shape=shape)
            self._release_zero(slot)
        for shape in self.learning_open_shapes:
            if shape not in self.coordinate_ready:continue
            slots=self._existing(shape)['data']['shape_slots']
            for slot in slots:
                for source in self.learning_offers[slot]:
                    self._walk_enqueue(shape,tuple(source if q==slot else 0 for q in slots),seed=shape)
                self.learning_offers[slot].clear()


def recovery_capacity(survivors):
    """Recover capacity from actual surviving counter, S transitions, split slots
    and learning lineage records. Individual record hashes are candidate evidence,
    not certification of the whole damaged archive."""
    lineages={(r['data'].get('learning_shape'),r['data'].get('learning_owner')):r['gid']
              for r in survivors.values() if r['family']=='learning_lineages'}
    best=None
    for row in survivors.values():
        if row['family']!='shape_splits':continue
        d=row['data'];c=survivors.get(d.get('coordinate_counter'))
        if not c or c['family']!='counter':continue
        cd=c['data'];units=cd.get('units');tokens=d.get('capacity_resources',[]);slots=d.get('shape_slots',[])
        if not isinstance(units,str) or not units or set(units)!={'1'} or cd.get('recipe')!='S'*len(units):continue
        if len(tokens)!=len(units) or len(slots)!=len(tokens) or len(set(slots))!=len(slots):continue
        split=survivors.get(d.get('applied_role'))
        if not split or split['family']!='roles' or split['data'].get('name')!='split' or split['data'].get('evidence') not in survivors:continue
        valid=True;lanes=[];previous=None
        for n,(token,slot) in enumerate(zip(tokens,slots),1):
            p=survivors.get(token);z=survivors.get(slot);l=lineages.get((row['gid'],slot))
            if not p or p['family']!='paths' or not z or z['family']!='zn' or not l:valid=False;break
            pd=p['data'];zd=z['data'];ld=survivors[l]['data'];ex=survivors.get(pd.get('execution'));parent=survivors.get(pd.get('parent'))
            if not ex or ex['family']!='primitives' or not parent or parent['family']!='paths':valid=False;break
            ed=ex['data']
            if (pd.get('recipe')!='S'*n or pd.get('action')!='S' or parent['data'].get('recipe')!='S'*(n-1)
                or ed.get('action')!='S' or ed.get('before')!=parent['data'].get('state') or ed.get('after')!=pd.get('state')
                or list(S(tuple(parent['data']['state']))[0])!=pd.get('state')
                or (previous is not None and pd.get('parent')!=previous) or zd.get('capacity_resource')!=token
                or zd.get('shape_witness')!=c['gid'] or ld.get('learning_counter')!=c['gid'] or ld.get('learning_token')!=token):valid=False;break
            previous=token;lanes.append({'slot':slot,'token':token,'lineage':l})
        if not valid or cd.get('path')!=previous:continue
        # Duality is backed by actual recorded I and S role evidence.
        roles={r['data'].get('name'):r for r in survivors.values() if r['family']=='roles' and r['data'].get('name') in ('I','S')}
        if set(roles)!= {'I','S'}:continue
        if any(survivors.get(r['data'].get('evidence'),{}).get('family')!='primitives' or survivors[r['data']['evidence']]['data'].get('action')!=name for name,r in roles.items()):continue
        if best is None or len(lanes)>len(best['lanes']):best={'counter':c['gid'],'splitter':row['gid'],'lanes':lanes}
    return best


def _recovery_neighbours(g,limit,survivors,reverse,dbs):
    # Typed archive edges, reciprocal sheet imprints, and clearly labelled
    # neighbouring chronology (not an assertion of mathematical dependency).
    edges={}
    def add(peer,kind,witness):
        if type(peer) is int and 0<peer<=limit and peer!=g:
            edges.setdefault((peer,kind),set()).add(witness)
    if g in survivors:
        for peer in references(survivors[g]):add(peer,'reference',g)
    for child in reverse.get(g,()):add(child,'reference',child)
    for peer in (g-1,g+1):
        if peer in survivors:add(peer,'chronological',peer)
    for db in dbs:
        try:
            # A sheet can connect a participant to a later event or vice versa.
            for owner,event,peer in db.execute('SELECT owner,event,peer FROM imprint WHERE owner=? OR peer=? OR event=?',(g,g,g)):
                for x in (owner,event,peer):add(x,'imprint',event)
        except sqlite3.Error:pass
    return [(peer,kind,sorted(w for w in ws if 0<w<=limit)) for (peer,kind),ws in sorted(edges.items())]


def repair_expand(path,rounds=1):
    """One host-invoked round advances each earned recovery slot once.
    No fixed recipe enumeration ceiling. Preserve pending frontiers on disk.
    Offline recovery uses historical identities as capacity witnesses, not live
    ZN execution inside a broken archive. Never fabricate original records."""
    if type(rounds) is not int or rounds<1:raise ValueError('Positive host round count required')
    q=repair_scan(path);receipt,survivors=repair_inputs(path);n=receipt['count']
    for task in q['errors']:
        if task.get('status')=='exact-candidate' and good_record(task.get('record',{}),task['gid']):survivors[task['gid']]=task['record']
    # Exact copies can restore capacity evidence itself before opening a lane.
    for task in q['errors']:
        g=task['gid']
        if g in survivors:continue
        copies=witness_candidates(path,g);hashes={r['hash'] for _,r in copies}
        if len(hashes)==1:
            r=copies[0][1];survivors[g]=r;task.update(status='exact-candidate',record=r,original_stamp=r['stamp'],sources=[k for k,_ in copies])
        elif len(hashes)>1:task.update(status='conflict',reason='Witness copies disagree; preserve alternatives')
    capacity=recovery_capacity(survivors)
    q['expanded_recovery_capacity']=capacity
    q.pop('expanded_recovery_blocker',None)
    q['expanded_recovery_scope']='offline witness-based recovery; host traversal adapter; no original identity fabrication'
    reverse={}
    for g,r in survivors.items():
        for ref in references(r):
            if 0<ref<=n:reverse.setdefault(ref,[]).append(g)
    dbs=[]
    try:
        for kind in ('characters','discoveries'):
            db=witness_db(path,kind)
            if db is not None:dbs.append(db)
        if capacity:
            # All affected identities are retained even after direct-copy recovery;
            # their routes can teach the repaired archive how it was recovered.
            for task in q['errors']:
                target=task['gid'];lanes=task.setdefault('expanded_lanes',[])
                existing={l['slot'] for l in lanes}
                for pos,earned in enumerate(capacity['lanes']):
                    if earned['slot'] in existing:continue
                    direction='forward' if pos%2==0 else 'backward'
                    lanes.append({**earned,'counter':capacity['counter'],'splitter':capacity['splitter'],
                                  'direction':direction,'frontier':[[target,target,'anchor',[]]],'seen':[],'observations':[], 'witness_edges':{}})
                # Keep old cohorts and resume their pending work. Additional slots
                # inherit the same graph with different starting tangent ordering.
                for _ in range(rounds):
                    for pos,lane in enumerate(lanes):
                        frontier=deque(lane['frontier']);seen=set(lane['seen'])
                        while frontier and frontier[0][1] in seen:frontier.popleft()
                        if not frontier:lane['frontier']=[];continue
                        a,g,kind,ws=frontier.popleft();seen.add(g);lane['seen'].append(g)
                        record=survivors.get(g)
                        if record is None:
                            copies=witness_candidates(path,g);hashes={r['hash'] for _,r in copies}
                            if len(hashes)==1:
                                record=copies[0][1];survivors[g]=record
                                for ref in references(record):
                                    if 0<ref<=n:reverse.setdefault(ref,[]).append(g)
                        observation='surviving record observed' if record else 'missing or conflicting witness; unresolved'
                        lane['observations'].append({'recovery_target':target,'recovery_slot':lane['slot'],
                            'recovery_counter':lane['counter'],'recovery_splitter':lane['splitter'],'recovery_lineage':lane['lineage'],
                            'recovery_from':a,'recovery_to':g,'recovery_witnesses':ws,'direction':lane['direction'],
                            'route_kind':kind,'observation':observation,'source_head':receipt['head']})
                        edges=_recovery_neighbours(g,n,survivors,reverse,dbs)
                        # Retain ALL typed alternative edges, even if their endpoint
                        # has been visited or is already queued on another route.
                        lane.setdefault('witness_edges',{})[str(g)]=edges
                        forward=lane['direction']=='forward'
                        # Preferred orientation is chronological; actual typed
                        # links are retained in both directions for tangents.
                        edges.sort(key=lambda x:(not (x[0]>g if forward else x[0]<g),x[1]=='chronological',x[0] if forward else -x[0],x[1]))
                        if g==target and pos>=2 and edges:
                            # Later earned slots begin at alternative tangents;
                            # none of the other branches is discarded.
                            k=(pos//2)%len(edges);edges=edges[k:]+edges[:k]
                        queued={x[1] for x in frontier}
                        for peer,edge,proof in edges:
                            if peer not in seen and peer not in queued:
                                frontier.append([g,peer,edge,proof]);queued.add(peer)
                        lane['frontier']=list(frontier)
                # Retain structural evidence separately, never upgrade to exact.
                if target not in survivors and task.get('status')!='conflict':
                    recipes,states=path_evidence(survivors,target)
                    if len({canonical(s) for _,s in states})>1 or len({r for _,r,_ in recipes})>1:task.update(status='conflict',reason='Surviving path evidence disagrees')
                    elif recipes:
                        _,recipe,state=recipes[0];task.update(status='structural',recipe=recipe,state=state,sources=[x for x,_,_ in recipes],original_stamp=None)
                    else:task['status']='pending' if any(l['frontier'] for l in lanes) else 'unresolved'
                if target in survivors and good_record(survivors[target],target) and task.get('status')!='conflict':
                    task.update(status='exact-candidate',record=survivors[target],original_stamp=survivors[target]['stamp'],sources=task.get('sources',['surviving witness']))
        else:q['expanded_recovery_blocker']='No intact witnessed counter/splitter/learning lineage available; no capacity invented.'
    finally:
        for db in dbs:db.close()
    q['exact_archive_verified']=False;q.pop('verification_error',None)
    if len(survivors)==n:
        try:
            records=[survivors[g] for g in range(1,n+1)];verify_checkpoint(records,receipt);replay(records);q['exact_archive_verified']=True
        except (ValueError,KeyError) as ex:q['verification_error']=str(ex)
    write_atomic(path+'.z0-repair.json',q);return q


def import_recovery_learning(e,source):
    # Import only after the original archive has been independently verified;
    # the maintenance log is new information, never retroactively stamped.
    q=read_receipt(source)
    verify_checkpoint(e.records,q['receipt']);replay(e.records)
    if not q.get('exact_archive_verified'):raise ValueError('Recovery learning import requires a fully verified original prefix')
    n=q['receipt']['count']
    for task in q['errors']:
        for lane in task.get('expanded_lanes',[]):
            for obs in lane['observations']:
                if obs['source_head']!=q['receipt']['head'] or any(not 0<g<=n for g in references({'data':obs})):raise ValueError('Recovery observation outside verified prefix')
                e.event('recovery-learning-import',[obs])

EMERGENCE_RULES += """54. All previously earned learning cohorts retain ongoing access to the expanding master; their own associations return through the common learning hook.
55. Recovery capacity is witnessed by surviving counter, splitter, primitive transition and learning lineage records; do not invent capacity if they are missing.
56. Earned duality supports forward and backward recovery work; subsequent earned slots may explore alternative tangents. Preserve each frontier and observed route.
57. Recovery traverses actual typed references and reciprocal character/discovery imprints; chronological neighbours are labelled as such, not mathematical proof.
58. Recovery observations are retained even when unresolved. On an independently verified original prefix, import them as new maintenance knowledge through ordinary Z0 return and inheritance.
59. Exact recovery still requires original record hashes, trusted checkpoint and deterministic replay. Structural or unresolved evidence never replaces original identity or time.
60. Stage 46 recovery is an offline host adapter using earned capacity witnesses, not yet execution of a live ZN inside a damaged archive. Host rounds are resumable resource controls, not mathematical limits. Legacy repair remains separately available.
"""


# Stage 47: shared birth inheritance and witness-guided learning.
# This is a supplied connection of earned archive resources, not an emergent
# search law. Existing identity histories and ordinary exploration survive.
Stage46Engine = Engine
_stage46_validate = validate_event
REF_FIELDS.update(('birth_master','birth_parent','birth_anchors','birth_recovery',
                   'birth_lineage','birth_sources'))
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'eie_foundation_v0_6_stage47_birth_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage47 (parent / tangent / recovery inheritance)'

def validate_event(command,args):
    if command=='birth-inheritance-enable':
        if args:raise ValueError('Use birth-inheritance-enable')
    else:_stage46_validate(command,args)

class Engine(Stage46Engine):
    def __init__(self,*args,**kwargs):
        self.birth_inheritance=False
        self.birth_tangents=[]
        self.birth_recoveries=[]
        self.birth_scope_state={}
        self.birth_offered={}
        super().__init__(*args,**kwargs)

    def _birth_index(self,row):
        f=row['family'];d=row['data']
        if f=='recovery_learning':self.birth_recoveries.append(row['gid'])
        elif (f in ('tangents','route_comparisons','route_reuses','pattern_contexts','role_attempts','provisional_expressions','pattern_candidates','nested_candidates')
              or (f=='relations' and d.get('kind')=='tangent')):
            self.birth_tangents.append(row['gid'])

    def emit(self,family,key,data):
        existed=(family,key) in self.keys
        g=super().emit(family,key,data)
        if self.birth_inheritance and not existed:self._birth_index(self._existing(g))
        return g

    def event(self,command,args):
        if command!='birth-inheritance-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.reciprocal_learning or self.birth_inheritance:raise ValueError('Requires unupgraded reciprocal learning')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.birth_inheritance=True
        for row in self.records:self._birth_index(row)
        if self.return_coverage_enabled:self._complete_returns()

    def _open_zero(self,key,**details):
        if self.birth_inheritance:
            # No new resource is synthesized. Birth is a compact reference to
            # the existing master and actual parent/anchor identities, plus a
            # historical boundary. Later discoveries remain live via the master.
            parent=details.get('parent_zn')
            if type(parent) is not int or not 0<parent<=len(self.records):parent=self.master_identity
            anchors=sorted(g for g in references({'data':details}) if 0<g<=len(self.records))
            details.update(birth_master=self.master_identity,birth_parent=parent,
                           birth_anchors=anchors,birth_cutoff=len(self.records),
                           birth_recovery=self.birth_recoveries[-1] if self.birth_recoveries else None)
        return super()._open_zero(key,**details)

    def _birth_parent(self,slot):
        d=self._existing(slot)['data'];p=d.get('birth_parent',d.get('parent_zn'))
        return p if type(p) is int and 0<p<=len(self.records) else self.master_identity

    def birth_view(self,slot):
        row=self._existing(slot);d=row['data'];cutoff=d.get('birth_cutoff',slot-1)
        parent=self._birth_parent(slot)
        lineage=self.learning_lineage.get(slot)
        predecessor=self._existing(lineage)['data'].get('learning_predecessor') if lineage else None
        return {'birth_master':self.master_identity,'birth_parent':parent,
                'birth_anchors':d.get('birth_anchors',sorted(q for q in references(row) if 0<q<slot)),
                'birth_cutoff':cutoff,'birth_metadata_recorded':'birth_cutoff' in d,
                'birth_lineage':lineage,'counter_predecessor':predecessor,
                'birth_recovery':d.get('birth_recovery'),
                'recovery_witnesses_at_birth':[q for q in self.birth_recoveries if q<=cutoff],
                'live_recovery_witnesses':list(self.birth_recoveries),
                'tangent_witnesses_at_birth':[q for q in self.birth_tangents if q<=cutoff],
                'live_tangent_witnesses':list(self.birth_tangents),
                'parent_direct_resources':self._character_parts(parent),
                'scope':'Inherited resource addresses, not pre-filled association or certified executable laws. Older birth boundary is a derived view.'}

    def recall_character(self,owner):
        result=super().recall_character(owner)
        if self.birth_inheritance and self._existing(owner)['family'] in ('zn','zero_slots'):
            result['birth_inheritance']=self.birth_view(owner)
        return result

    def _birth_scopes(self,slot):
        p=self._birth_parent(slot);lineage=self.learning_lineage.get(slot)
        predecessor=self._existing(lineage)['data'].get('learning_predecessor') if lineage else None
        owners=list(dict.fromkeys(q for q in (p,predecessor,slot,self.master_identity) if q is not None))
        # Each scope is independently resumable. Master access remains complete;
        # parent, local, tangent and recovery witnesses can be reached directly.
        return [('walker',q) for q in owners]+[('tangent',None),('recovery',None)]

    def _birth_next(self,slot):
        if slot not in self.birth_scope_state:
            scopes=self._birth_scopes(slot)
            self.birth_scope_state[slot]=(deque(scopes),{s:(self.learning_cursor[slot] if s==('walker',self.master_identity) else (None if s[0]=='walker' else 0)) for s in scopes})
        scopes,cursors=self.birth_scope_state[slot];seen=self.birth_offered.setdefault(slot,set())
        for _ in range(len(scopes)):
            scope=scopes[0];scopes.rotate(-1);kind,owner=scope
            if kind=='walker':
                q=self.walk_next.get((owner,cursors[scope]))
                if q is None:continue
                cursors[scope]=q
                if owner==self.master_identity:self.learning_cursor[slot]=q
                if not q or q==slot:continue
                witness=self.walk_edges[owner,q]
            else:
                pool=self.birth_tangents if kind=='tangent' else self.birth_recoveries
                index=cursors[scope]
                if index>=len(pool):continue
                q=pool[index];cursors[scope]=index+1;witness=q
            # A repeated address within this slot is not new association work;
            # the original reciprocal links and alternate witness paths survive.
            if q in seen:continue
            seen.add(q)
            return q,kind,owner,witness
        return None

    def _learning_capacity_pass(self):
        if not self.birth_inheritance:return super()._learning_capacity_pass()
        pending=[]
        for shape in tuple(self.learning_open_shapes):
            for slot in self._existing(shape)['data']['shape_slots']:
                if slot in self.zero_active:continue
                item=self._birth_next(slot)
                if item is None:continue
                source,kind,owner,witness=item
                self.recall_resource(slot,source)
                b=self._associate(slot,source,association_family=self._existing(source)['family'],learning_shape=shape,
                                  birth_scope=kind,birth_sources=[x for x in (owner,witness) if x is not None])
                self.learning_offers[slot].append(source);pending.append((shape,slot,b,source))
        for shape,slot,b,source in pending:
            self._return_zero(slot,b,source,[source] if self._existing(source)['family']=='paths' else [],
                              'inherited learning association return',learning_shape=shape)
            self._release_zero(slot)
        for shape in self.learning_open_shapes:
            if shape not in self.coordinate_ready:continue
            slots=self._existing(shape)['data']['shape_slots']
            for slot in slots:
                for source in self.learning_offers[slot]:
                    self._walk_enqueue(shape,tuple(source if q==slot else 0 for q in slots),seed=shape)
                self.learning_offers[slot].clear()

EMERGENCE_RULES += """61. Every new ZN inherits master, actual parent, anchor and surviving recovery witness addresses at birth. Birth metadata records the available historical boundary; master knowledge continues to grow. No copied archive or compulsory association.
62. Parent, predecessor, local character, tangent and recovery witnesses remain independently recallable through existing resources. Unresolved tangents are available without being treated as verified outcomes.
63. Earned learning slots may recall these witness routes using the existing association/return and expression frontier. Preserve original coordinate-first exploration and alternative witness links. Repeated recall of an identical address in one slot is not required as new association work.
64. Stage 47's witness scope rotation and indexes are supplied host connections, not independently learned search optimisation or live recovery execution. Historical archives replay under their original activation states.
"""

# Stage 48: shared constructor recall and local witness reuse.
Stage47Engine=Engine
_stage47_validate=validate_event
FAMILIES += ('constructor_roots','constructor_local_steps')
REF_FIELDS.update(('birth_constructor','constructor_master','constructor_root','constructor_roles','constructor_owner','constructor_binding','constructor_source','constructor_peer','constructor_witness','constructor_previous','constructor_path','constructor_execution','constructor_learning','constructor_step'))
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'eie_foundation_v0_6_stage48_constructor_archive.json')
UI_VERSION='EIE Foundation v0.6-stage48 (shared constructor / local witness reuse)'

def validate_event(command,args):
    if command=='constructor-enable':
        if args:raise ValueError('Use constructor-enable')
    else:_stage47_validate(command,args)

class Engine(Stage47Engine):
    def __init__(self,*args,**kwargs):
        self.constructor_address=None
        self.constructor_local_cursor={}
        self.constructor_local_previous={}
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='constructor-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.birth_inheritance or self.constructor_address is not None:raise ValueError('Requires unupgraded birth inheritance')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.constructor_address=self.emit('constructor_roots','Z0-I-S',{
            'constructor_master':self.master_identity,'constructor_root':self.paths[''],
            'constructor_roles':[self.roles[k] for k in ('I','S') if k in self.roles],
            'kind':'shared recall address of existing foundation; supplied connection'})
        if self.return_coverage_enabled:self._complete_returns()

    def _open_zero(self,key,**details):
        if self.constructor_address is not None:details.setdefault('birth_constructor',self.constructor_address)
        return super()._open_zero(key,**details)

    def constructor_view(self,owner):
        row=self._existing(owner);d=row['data']
        return {'address':self.constructor_address,'owner':owner,'master':self.master_identity,
            'root':self.paths[''],'foundational_roles':{k:self.roles[k] for k in ('I','S') if k in self.roles},
            'birth_address':d.get('birth_constructor'),'historical_boundary':d.get('birth_cutoff',owner-1),
            'parent':d.get('birth_parent',d.get('parent_zn')),'live_access':self.constructor_address is not None,
            'scope':'shared live recall; historical birth evidence unchanged; not universal execution certification'}

    def recall_character(self,owner):
        view=super().recall_character(owner)
        if self.constructor_address is not None:view['constructor']=self.constructor_view(owner)
        return view

    def recall_resource(self,owner,source):
        view=super().recall_resource(owner,source)
        if self.constructor_address is not None:
            view['constructor']=self.constructor_view(owner)
            view['resource_constructor']=self.constructor_view(source)
        return view

    def _constructor_local_step(self,slot,binding,source):
        # Existing reciprocal walker, one edge per host pass. No invented path.
        if self.zero_active.get(slot)!=binding:raise ValueError('Local constructor requires active binding')
        self.constructor_view(slot)
        key=(slot,source);previous=self.constructor_local_cursor.get(key)
        while True:
            peer=self.walk_next.get((source,previous))
            if peer is None:return None
            self.constructor_local_cursor[key]=peer
            if peer and peer not in (slot,self.master_identity,self.constructor_address):break
            previous=peer
        witness=self.walk_edges[source,peer]
        self.recall_resource(slot,peer)
        p=self._existing(peer);d=p['data'];path=None;execution=None
        if p['family']=='paths' and d.get('action') in ('I','S'):
            old=self._existing(d['parent'])['data'];ex=self._existing(d['execution']);ed=ex['data']
            before=tuple(old['state']);action=d['action']
            after,cancelled=S(before) if action=='S' else (I(before),False)
            if (ex['family']!='primitives' or ed['action']!=action or ed['before']!=list(before)
                or ed['after']!=list(after) or d['state']!=list(after) or d['cancelled']!=cancelled
                or old['recipe']+action!=d['recipe']):raise ValueError('Local primitive witness mismatch')
            path=peer;execution=ex['gid']
        g=self.emit('constructor_local_steps',canonical([binding,source,peer]),{
            'constructor_root':self.constructor_address,'constructor_owner':slot,'constructor_binding':binding,
            'constructor_source':source,'constructor_peer':peer,'constructor_witness':witness,
            'constructor_previous':self.constructor_local_previous.get(slot),'constructor_path':path,
            'constructor_execution':execution,'constructor_learning':self.learning_by_binding.get(binding),
            'kind':'exact primitive transition rechecked locally' if path else 'local typed witness recall; unresolved execution'})
        self.constructor_local_previous[slot]=g
        return g

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        if (self.constructor_address is not None and not self.core_registering and not details.get('return_coverage')
            and mode=='inherited learning association return'):
            step=self._constructor_local_step(slot,binding,source)
            if step is not None:details['constructor_step']=step
        return super()._return_zero(slot,binding,source,paths,mode,**details)

EMERGENCE_RULES += """65. All original and emerged resources can recall a shared Z0/I/S constructor address; new ZN birth records preserve that address and their actual lineage. Existing historical records remain unchanged.
66. In earned learning slots, an active association may recall a reciprocal witness through the same constructor before its explicit return. Exact existing I/S path witnesses may be rechecked locally; other typed witnesses remain unresolved as executable laws.
67. Stage 48 is a supplied shared recall and bounded local witness adapter. Per-source cursors and alternative archive edges persist; this is not proof of unrestricted local recursion, independently earned scheduling or universal execution.
"""

# Stage 49: witnessed local directional continuation.
Stage48Engine=Engine
_stage48_validate=validate_event
FAMILIES += ('constructor_springs','constructor_transitions')
REF_FIELDS.update(('spring_owner','spring_binding','spring_source','spring_root','spring_anchor','spring_counter','spring_tokens','spring_previous','spring_role','spring_path','spring_execution','spring_token','spring_steps','spring_witness'))
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'eie_foundation_v0_6_stage49_directional_spring_archive.json')
UI_VERSION='EIE Foundation v0.6-stage49 (directional spring / pre-return continuation)'
def validate_event(command,args):
    if command=='directional-spring-enable':
        if args:raise ValueError('Use directional-spring-enable')
    else:_stage48_validate(command,args)
class Engine(Stage48Engine):
    def __init__(self,*args,**kwargs):
        self.directional_spring=False
        self.spring_continuations={}
        self.spring_active=set()
        super().__init__(*args,**kwargs)
    def event(self,command,args):
        if command!='directional-spring-enable':return super().event(command,args)
        validate_event(command,args)
        if self.constructor_address is None or self.directional_spring:raise ValueError('Requires unupgraded shared constructor')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.directional_spring=True
        if self.return_coverage_enabled:self._complete_returns()
    def _spring_local(self,slot,binding,source,local_step):
        if self.zero_active.get(slot)!=binding or slot in self.spring_active:return []
        lineage=self.learning_lineage.get(slot)
        if lineage is None:return []
        ld=self._existing(lineage)['data'];sd=self._existing(ld['learning_shape'])['data']
        tokens=sd['capacity_resources'];counter=sd['coordinate_counter']
        earned=self._earned_capacity(len(tokens))
        if earned is None or earned[0]!=counter or earned[1]!=tokens:raise ValueError('Local spring requires witnessed capacity')
        c=self.spring_continuations.get(slot)
        if c is None:
            anchor=source if self._existing(source)['family']=='paths' else None
            if anchor is None and local_step is not None:
                peer=self._existing(local_step)['data']['constructor_peer']
                if self._existing(peer)['family']=='paths':anchor=peer
            if anchor is None:return []
            c={'path':anchor,'origin':self._existing(anchor)['data']['state'][0], 'turned':False,'previous':None}
            c['spring']=self.emit('constructor_springs',str(binding),{
                'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':self.constructor_address,
                'spring_anchor':anchor,'spring_counter':counter,'spring_tokens':tokens,'spring_witness':local_step,
                'kind':'local continuation rooted in existing path witness; supplied connection'})
            self.spring_continuations[slot]=c
        return self._spring_transitions(slot,binding,source,c,tokens,counter)
    def _spring_transitions(self,slot,binding,source,c,tokens,counter):
        steps=[];self.spring_active.add(slot)
        try:
            for token in tokens:
                anchor=c['path'];pd=self._existing(anchor)['data'];before=tuple(pd['state'])
                # Existing complete I-cycle order, relative to the local anchor.
                action='S' if c['turned'] and before[0]==c['origin'] else 'I'
                role=self.roles[action];self.recall_resource(slot,anchor);self.recall_resource(slot,role)
                recipe=pd['recipe']+action;known=recipe in self.paths
                path,state=self.walk(recipe);d=self._existing(path)['data'];ex=self._existing(d['execution'])
                if d['parent']!=anchor or ex['data']['action']!=action or ex['data']['before']!=pd['state'] or ex['data']['after']!=list(state):raise ValueError('Local directional execution witness mismatch')
                g=self.emit('constructor_transitions',canonical([binding,token,anchor]),{
                    'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':c['spring'],
                    'spring_anchor':anchor,'spring_role':role,'spring_path':path,'spring_execution':ex['gid'],
                    'spring_token':token,'spring_previous':c['previous'],'spring_counter':counter,
                    'kind':'witnessed transition reused locally' if known else 'new local primitive transition'})
                self._shape_source(path);self._walk_edge(slot,path,g);self._walk_edge(anchor,path,g)
                c['path']=path;c['previous']=g;c['turned']=action=='I';steps.append(g)
        finally:self.spring_active.remove(slot)
        return steps
    def _return_zero(self,slot,binding,source,paths,mode,**details):
        if not self.directional_spring or self.core_registering or details.get('return_coverage') or mode!='inherited learning association return':
            return super()._return_zero(slot,binding,source,paths,mode,**details)
        local=self._constructor_local_step(slot,binding,source)
        if local is not None:details['constructor_step']=local
        steps=self._spring_local(slot,binding,source,local)
        if steps:details['spring_steps']=steps
        return Stage47Engine._return_zero(self,slot,binding,source,paths,mode,**details)
EMERGENCE_RULES += """68. Active earned learning slots may continue from a witnessed path before explicit return; each existing counter token permits a local transition attempt.
69. Local I direction completes its witnessed orientation cycle before S placement. Each resulting path becomes available to the same active character for its next transition. Preserve local continuation addresses across releases.
70. Non-path resources without a witnessed path remain unresolved; no invented graph-to-coordinate mapping. Stage 49 is a supplied local continuation adapter, not universal recursive execution or independently earned scheduling.
"""
# Stage 50: shared I/S location witnesses, not a multiplication law.
Stage49Engine=Engine
_stage49_validate=validate_event
FAMILIES += ('shared_locations','shared_location_uses')
REF_FIELDS.update(('shared_i_path','shared_i_anchor','shared_i_execution','shared_s_path',
 'shared_s_anchor','shared_s_execution','shared_roles','shared_location','shared_owner',
 'shared_binding','shared_trigger','shared_location_uses','shared_source','shared_shape'))
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'eie_foundation_v0_6_stage50_shared_location_archive.json')
UI_VERSION='EIE Foundation v0.6-stage50 (shared I/S location witnesses)'
def validate_event(command,args):
    if command=='shared-location-enable':
        if args:raise ValueError('Use shared-location-enable')
    else:_stage49_validate(command,args)
class Engine(Stage49Engine):
    def __init__(self,*args,**kwargs):
        self.shared_location_enabled=False
        self.shared_path_cursor=0
        self.shared_endpoints={}
        self.shared_published=set()
        super().__init__(*args,**kwargs)
    def event(self,command,args):
        if command!='shared-location-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.directional_spring or self.shared_location_enabled:raise ValueError('Requires unupgraded Stage 49')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.shared_location_enabled=True
        self._shared_index()
        if self.return_coverage_enabled:self._complete_returns()
    def _shared_transition(self,path):
        row=self._existing(path);d=row['data']
        if row['family']!='paths' or d.get('action') not in ('I','S'):return None
        parent=self._existing(d['parent']);p=parent['data'];ex=self._existing(d['execution']);ed=ex['data']
        action=d['action'];before=tuple(p['state']);after,cancelled=S(before) if action=='S' else (I(before),False)
        if (parent['family']!='paths' or ex['family']!='primitives' or ed['action']!=action
            or ed['before']!=list(before) or ed['after']!=list(after) or d['state']!=list(after)
            or ed['cancelled']!=cancelled or d['cancelled']!=cancelled or p['recipe']+action!=d['recipe']):
            raise ValueError('Shared location requires exact I/S path and execution witness')
        return action,parent['gid'],ex['gid'],before,after
    def _shared_index(self):
        # Exact structural banks; orientation and endpoint identity stay distinct.
        # First representative per endpoint class is an index, not compression.
        paths=self.archives['paths']
        while self.shared_path_cursor<len(paths):
            row=paths[self.shared_path_cursor];self.shared_path_cursor+=1
            path=row['gid'];info=self._shared_transition(path)
            if info is None:continue
            action,anchor,execution,before,after=info
            for end,state in (('departure',before),('arrival',after)):
                self.shared_endpoints.setdefault(tuple(state[1:]),{}).setdefault((action,end,state[0]),path)
    def _shared_offer(self,slot,binding,source,path):
        if self.zero_active.get(slot)!=binding:raise ValueError('Shared location requires active association')
        self._shared_index();info=self._shared_transition(path)
        if info is None or not all(k in self.roles for k in ('I','S')):return []
        action=info[0];other='S' if action=='I' else 'I';uses=[]
        for end,state in (('departure',info[3]),('arrival',info[4])):
            bank=tuple(state[1:]);peers=self.shared_endpoints[bank]
            for (peer_action,peer_end,peer_direction),peer in peers.items():
                if peer_action!=other:continue
                ip,sp=(path,peer) if action=='I' else (peer,path)
                ie,se=(end,peer_end) if action=='I' else (peer_end,end)
                key=canonical([ip,ie,sp,se])
                # Avoid quadratic historical path pairs. Original alternatives remain.
                local_key=(slot,bank,action,end,state[0],peer_end,peer_direction)
                if local_key in self.shared_published:continue
                ii=self._shared_transition(ip);si=self._shared_transition(sp)
                ist=ii[3] if ie=='departure' else ii[4];sst=si[3] if se=='departure' else si[4]
                if ist[1:]!=sst[1:]:raise ValueError('Shared location mismatch')
                roles=[self.roles['I'],self.roles['S']]
                loc=self.emit('shared_locations',key,{
                    'coordinate_units':list(bank),'shared_i_path':ip,'shared_i_anchor':ii[1],
                    'shared_i_execution':ii[2],'i_endpoint':ie,'i_orientation':ist[0],
                    'shared_s_path':sp,'shared_s_anchor':si[1],'shared_s_execution':si[2],
                    's_endpoint':se,'s_orientation':sst[0],'shared_roles':roles,
                    'same_oriented_state':ist==sst,
                    'kind':'shared structural placement; supplied witness connection, not a mathematical law'})
                shape=self.shape_owner.get(slot)
                use=self.emit('shared_location_uses',canonical([binding,loc]),{
                    'shared_location':loc,'shared_owner':slot,'shared_binding':binding,
                    'shared_source':source,'shared_trigger':path,'shared_shape':shape,
                    'kind':'local reciprocal I/S recall before explicit return; no product asserted'})
                self.shared_published.add(local_key)
                for q in (loc,use,ip,sp,*roles):self._shape_source(q)
                for q in (ip,sp,*roles):
                    self.recall_resource(slot,q);self._walk_edge(slot,q,use);self._walk_edge(loc,q,loc)
                self._walk_edge(ip,sp,loc);self._walk_edge(slot,loc,use);self._walk_edge(use,loc,use)
                # Existing splitter frontier gets alternatives; no forced product recipe.
                if shape in self.coordinate_ready:
                    slots=self._existing(shape)['data']['shape_slots']
                    for candidate in (ip,sp):
                        self._walk_enqueue(shape,tuple(candidate if q==slot else 0 for q in slots),seed=shape)
                elif slot in self.learning_offers:
                    # Preserve pending alternatives until coordinate-first readiness.
                    for candidate in (ip,sp):
                        if candidate not in self.learning_offers[slot]:self.learning_offers[slot].append(candidate)
                uses.append(use)
        return list(dict.fromkeys(uses))
    def _return_zero(self,slot,binding,source,paths,mode,**details):
        if (not self.shared_location_enabled or self.core_registering or details.get('return_coverage')
            or mode!='inherited learning association return'):
            return super()._return_zero(slot,binding,source,paths,mode,**details)
        local=self._constructor_local_step(slot,binding,source)
        if local is not None:details['constructor_step']=local
        steps=self._spring_local(slot,binding,source,local)
        if steps:details['spring_steps']=steps
        candidates=[]
        if self._existing(source)['family']=='paths':candidates.append(source)
        if local is not None:
            peer=self._existing(local)['data']['constructor_peer']
            if self._existing(peer)['family']=='paths':candidates.append(peer)
        candidates.extend(self._existing(g)['data']['spring_path'] for g in steps)
        uses=[]
        for path in dict.fromkeys(candidates):uses.extend(self._shared_offer(slot,binding,source,path))
        if uses:details['shared_location_uses']=list(dict.fromkeys(uses))
        return Stage47Engine._return_zero(self,slot,binding,source,paths,mode,**details)
EMERGENCE_RULES += """71. Stage 50 connects witnessed I and S endpoints sharing identical structural unit banks. Orientation, arrival/departure, original path IDs and execution IDs remain distinct.
72. Shared placement is an association, not path equivalence, multiplication, or an arithmetic result. Local active learning owners recall both witnessed resources before explicit return; existing earned splitter frontiers explore alternatives without supplied product formulas.
73. Endpoint indexing and reciprocal hookup are supplied host infrastructure; original paths remain. Unknown non-path execution, independently emerged scheduling, and mixed-coordinate products remain unproven. Historical replay is gated by explicit activation.
"""
# Stage 51: connect typed path references to the existing directional spring.
Stage50Engine=Engine
_stage50_validate=validate_event
FAMILIES += ('constructor_witness_links',)
REF_FIELDS.update(('typed_owner','typed_binding','typed_source','typed_peer','typed_local_step','typed_path','typed_execution','typed_chain','spring_typed_link'))
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'eie_foundation_v0_6_stage51_execution_links_archive.json')
UI_VERSION='EIE Foundation v0.6-stage51 (typed execution witness links)'
def validate_event(command,args):
    if command=='typed-execution-enable':
        if args:raise ValueError('Use typed-execution-enable')
    else:_stage50_validate(command,args)
class Engine(Stage50Engine):
    def __init__(self,*args,**kwargs):
        self.typed_execution_enabled=False
        self.typed_execution_paths={}
        self.typed_path_cursor=0
        super().__init__(*args,**kwargs)
    def event(self,command,args):
        if command!='typed-execution-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.shared_location_enabled or self.typed_execution_enabled:raise ValueError('Requires unupgraded Stage 50')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.typed_execution_enabled=True
        if self.return_coverage_enabled:self._complete_returns()
    def _typed_path_index(self):
        rows=self.archives['paths']
        while self.typed_path_cursor<len(rows):
            r=rows[self.typed_path_cursor];self.typed_path_cursor+=1
            ex=r['data'].get('execution')
            if ex is not None:self.typed_execution_paths.setdefault(ex,[]).append(r['gid'])
    def _typed_path(self,source):
        # Only explicit semantic references, not arbitrary graph links.
        chain=[];seen=set();current=source
        fields={'plane':'path','counter':'path','orientations':'path','operands_all':'path',
                'path_index':'path','compressions':'path','coordinate_executions':'coordinate_path',
                'constructor_transitions':'spring_path','constructor_local_steps':'constructor_path'}
        while current is not None and current not in seen:
            seen.add(current);chain.append(current)
            row=self._existing(current);d=row['data'];family=row['family']
            if family=='paths':
                info=self._shared_transition(current)
                if info is None:return None
                for q in chain[:-1]:
                    rr=self._existing(q);dd=rr['data']
                    field={'coordinate_executions':'coordinate_execution','constructor_transitions':'spring_execution',
                           'constructor_local_steps':'constructor_execution'}.get(rr['family'])
                    if field and dd.get(field)!=info[2]:return None
                    if rr['family']=='primitives' and q!=info[2]:return None
                    if 'state' in dd and dd['state']!=list(info[4]):return None
                return current,info[2],chain
            if family=='primitives':
                self._typed_path_index();matches=self.typed_execution_paths.get(current,[])
                if len(matches)!=1:return None
                current=matches[0]
            elif family=='roles' and d.get('name') in ('I','S'):
                ev=d.get('evidence');w=self._existing(ev) if ev is not None else None
                if w is None or w['family']!='primitives' or w['data']['action']!=d['name']:return None
                current=ev
            elif family in fields:current=d.get(fields[family])
            else:return None
        return None
    def _spring_local(self,slot,binding,source,local_step):
        if (self.typed_execution_enabled and self.zero_active.get(slot)==binding
            and slot not in self.spring_active and slot not in self.spring_continuations
            and slot in self.learning_lineage):
            peer=self._existing(local_step)['data']['constructor_peer'] if local_step is not None else None
            if self._existing(source)['family']!='paths' and (peer is None or self._existing(peer)['family']!='paths'):
                ld=self._existing(self.learning_lineage[slot])['data'];sd=self._existing(ld['learning_shape'])['data']
                tokens=sd['capacity_resources'];counter=sd['coordinate_counter'];earned=self._earned_capacity(len(tokens))
                if earned is None or earned[0]!=counter or earned[1]!=tokens:raise ValueError('Local spring requires witnessed capacity')
                for candidate in dict.fromkeys(q for q in (source,peer) if q is not None):
                    resolved=self._typed_path(candidate)
                    if resolved is None:continue
                    anchor,execution,chain=resolved
                    link=self.emit('constructor_witness_links',canonical([binding,candidate,anchor]),{
                        'typed_owner':slot,'typed_binding':binding,'typed_source':source,'typed_peer':candidate,
                        'typed_local_step':local_step,'typed_path':anchor,'typed_execution':execution,'typed_chain':chain,
                        'kind':'existing typed path reference rechecked; not a mathematical law'})
                    for q in dict.fromkeys([link,anchor,execution,*chain]):self._shape_source(q);self._walk_edge(link,q,link)
                    self.recall_resource(slot,anchor);self._walk_edge(slot,anchor,link)
                    c={'path':anchor,'origin':self._existing(anchor)['data']['state'][0],'turned':False,'previous':None}
                    c['spring']=self.emit('constructor_springs',str(binding),{
                        'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':self.constructor_address,
                        'spring_anchor':anchor,'spring_counter':counter,'spring_tokens':tokens,'spring_witness':local_step,
                        'spring_typed_link':link,'kind':'local continuation through existing typed path witness; supplied connection'})
                    self.spring_continuations[slot]=c
                    break
        return super()._spring_local(slot,binding,source,local_step)
EMERGENCE_RULES += """74. Stage 51 reconnects explicit typed path references to existing local directional continuation. No new arithmetic or scheduling rule. A missing or ambiguous execution remains unresolved.
75. The original binding and witness survive; the typed link records the verified path, execution and reference chain. Existing springs, historical activation and explicit return order are preserved.
"""

# Stage 52: reconnect the shared constructor to its earned core definitions.
# No additional discovery lane, primitive, mathematical counter or result law.
Stage51Engine = Engine
_stage51_validate = validate_event
ARCHIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'eie_foundation_v0_6_stage52_core_definitions_archive.json')
UI_VERSION = 'EIE Foundation v0.6-stage52 (Fix 2: Z0 core definition connectivity)'
ARCHIVE_FORMAT_VERSION = VERSION  # preserve Stage 31-return historical format
_CORE_DEFINITION_NAMES = ('I', 'S', 'full_turn', 'split', 'merge')

def validate_event(command,args):
    if command=='core-definitions-enable':
        if args:raise ValueError('Use core-definitions-enable')
    else:_stage51_validate(command,args)

class Engine(Stage51Engine):
    def __init__(self,*args,**kwargs):
        self.core_definitions_enabled=False
        self.core_definition_roles={}
        self.core_definition_functions=set()
        super().__init__(*args,**kwargs)

    def _connect_definition_role(self,name):
        # A role is unavailable until its original earned evidence exists.
        if name not in _CORE_DEFINITION_NAMES or name not in self.roles:return
        role=self.roles[name]
        if role in self.core_definition_roles:return
        row=self._existing(role);d=row['data'];w=d['evidence'];e=self._existing(w)
        if row['family']!='roles' or d['name']!=name:
            raise ValueError('Invalid core definition role')
        expected={'I':'primitives','S':'primitives','full_turn':'paths',
                  'split':'splitters','merge':'mergers'}[name]
        if e['family']!=expected:raise ValueError('Invalid core definition witness family')
        if name in ('I','S'):
            ed=e['data'];before=tuple(ed['before'])
            after,cancelled=S(before) if name=='S' else (I(before),False)
            if ed['action']!=name or list(after)!=ed['after'] or cancelled!=ed['cancelled']:
                raise ValueError('Core primitive definition failed structural validation')
        elif name=='full_turn':
            ed=e['data'];state=ROOT
            if ed['recipe']!='IIII':raise ValueError('Full turn lacks original cycle')
            for _ in ed['recipe']:state=I(state)
            if state!=ROOT or list(state)!=ed['state']:raise ValueError('Full turn witness mismatch')
        else:
            ed=e['data'];p=self._existing(ed['path'])
            if p['family']!='paths' or not ed.get('evidence'):
                raise ValueError('Core split/merge lacks original path evidence')
            for g in ed['evidence']:self._existing(g)
            if name=='split' and ''.join(ed['groups'])!=p['data']['recipe']:
                raise ValueError('Core split witness mismatch')
            if name=='merge':
                sp=self._existing(ed['splitter'])
                if sp['family']!='splitters' or sp['data']['path']!=p['gid'] or ed['symbols']!=p['data']['recipe']:
                    raise ValueError('Core merge witness mismatch')
        for g in (self.constructor_address,role,w):self._shape_source(g)
        self._walk_edge(self.constructor_address,role,role)
        self._walk_edge(role,w,role)
        self.core_definition_roles[role]=w

    def _connect_core_record(self,g):
        row=self._existing(g);d=row['data'];family=row['family']
        # Use the actual observation and its explicit typed dependencies, never
        # treat a recalled observation as an executable unseen-input rule.
        if family=='core_functions':
            if g in self.core_definition_functions:return
            self._shape_source(g)
            self._walk_edge(self.constructor_address,g,g)
            self.core_definition_functions.add(g)
            peers=d['core_events']
        elif family in ('core_observations','core_patterns'):
            f=d['core_function'];fr=self._existing(f)
            if fr['family']!='core_functions' or fr['data']['kind']!=d['kind']:
                raise ValueError('Core observation/function mismatch')
            self._connect_core_record(f)
            peers=[f]
            if family=='core_observations':
                peers+=d['core_events']+d['core_inputs']+d['core_outputs']+[d['core_context'],d['core_proof']]
            else:peers += [d['core_first'],d['core_repeat']]
        else:return
        self._shape_source(g)
        for q in dict.fromkeys(x for x in peers if x is not None):
            self._existing(q);self._shape_source(q);self._walk_edge(g,q,g)

    def role(self,name,evidence,rule):
        result=super().role(name,evidence,rule)
        if self.core_definitions_enabled:self._connect_definition_role(name)
        return result

    def emit(self,family,key,data):
        existed=(family,key) in self.keys
        g=super().emit(family,key,data)
        # No recursive record emission or new work allocation. All connections
        # use existing records and the established reciprocal witness walker.
        if self.core_definitions_enabled and not existed and family in ('core_functions','core_observations','core_patterns'):
            self._connect_core_record(g)
        return g

    def event(self,command,args):
        if command!='core-definitions-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.typed_execution_enabled or self.core_definitions_enabled or self.constructor_address is None:
            raise ValueError('Requires unupgraded Stage 51 constructor')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.core_definitions_enabled=True
        # Backfill only the existing definitions. Original root and historical
        # snapshot (constructor_roles) are immutable, including its missing S.
        for name in _CORE_DEFINITION_NAMES:self._connect_definition_role(name)
        for family in ('core_functions','core_observations','core_patterns'):
            for row in self.archives[family]:self._connect_core_record(row['gid'])

    def core_definition_view(self):
        definitions={}
        for name in _CORE_DEFINITION_NAMES:
            role=self.roles.get(name);w=self.core_definition_roles.get(role)
            definitions[name]={'role':role,'earned_witness':w,
                'constructor_link':self.walk_edges.get((self.constructor_address,role)),
                'witness_link':self.walk_edges.get((role,w)),
                'status':'not earned' if role is None else ('connected' if w is not None else 'not connected')}
        return {'build':BUILD_VERSION,'archive_format':ARCHIVE_FORMAT_VERSION,
                'enabled':self.core_definitions_enabled,'constructor':self.constructor_address,
                'master':self.master_identity,'definitions':definitions,
                'observed_function_addresses':sorted(self.core_definition_functions),
                'scope':'reciprocal definition/witness connectivity; not universal execution'}

    def constructor_view(self,owner):
        view=super().constructor_view(owner)
        if self.core_definitions_enabled:
            view['core_definition_roles']={name:self.roles[name] for name in _CORE_DEFINITION_NAMES
                    if name in self.roles and self.roles[name] in self.core_definition_roles}
        return view

_stage51_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['core-definitions']:
        print(json.dumps(e.core_definition_view(),indent=2));return
    _stage51_debug(e,parts)
    if not parts or parts==['help']:print('debug core-definitions | version')

EMERGENCE_RULES += """76. Stage 52 explicitly connects the existing shared constructor to earned I, S, full-turn, split and merge roles and their original evidence, including definitions earned after constructor birth. The historical root snapshot stays immutable.
77. Observed core functions, observations and provisional patterns retain their actual typed dependencies and become directly reachable from the same constructor. Connections use the existing reciprocal walker, not an additional discovery scheduler or mathematical operation. This is supplied connectivity, not autonomous execution or a proof of new laws.
"""

# Stage 53 — Fix 3. Reuse the existing role, coordinate and workspace systems.
# Z0 structure, earned role evidence and emerged results are distinct.
Stage52Engine=Engine
_stage52_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'eie_foundation_v0_6_stage53_operational_reuse_archive.json')
UI_VERSION='EIE Foundation v0.6-stage53 (Fix 3: universal operational reuse)'
FAMILIES += ('operational_primitive_uses',)
REF_FIELDS.update(('operation_shape','operation_trial','operation_owner','operation_role',
    'operation_source','operation_anchor','operation_path','operation_execution',
    'operation_binding','operation_definition','operation_return'))

def validate_event(command,args):
    if command=='operational-reuse-enable':
        if args:raise ValueError('Use operational-reuse-enable')
    else:_stage52_validate(command,args)

class Engine(Stage52Engine):
    def __init__(self,*args,**kwargs):
        self.operational_reuse_enabled=False
        self.operational_roles=set()
        self.operational_coordinate_sources=set()
        self.operational_catchup=False
        super().__init__(*args,**kwargs)

    def _operational_role(self,name):
        role=self.roles.get(name)
        if role is None or role in self.operational_roles:return
        d=self._existing(role)['data'];w=d['evidence'];self._existing(w)
        # Direct availability is not certification of general execution.
        for q in (role,w,self.constructor_address):self._shape_source(q)
        self._walk_edge(self.constructor_address,role,role)
        self._walk_edge(role,w,role)
        self.operational_roles.add(role)

    def role(self,name,evidence,rule):
        result=super().role(name,evidence,rule)
        if self.operational_reuse_enabled:self._operational_role(name)
        return result

    def _operational_coordinate(self,g):
        if g in self.operational_coordinate_sources:return
        row=self._existing(g);d=row['data'];family=row['family']
        if family=='coordinate_executions':
            shape=d['coordinate_shape'];slot=d['coordinate_slot'];path=d['coordinate_path']
            info=self._shared_transition(path)
            if info is None or info[1]!=d['coordinate_anchor'] or info[2]!=d['coordinate_execution'] or self.roles[info[0]]!=d['coordinate_role']:
                raise ValueError('Splitter coordinate requires original I/S witness')
            peers=[g,slot,path,info[1],info[2],d['coordinate_role']]
        elif family=='shared_location_uses':
            shape=d['shared_shape'];slot=d['shared_owner'];loc=self._existing(d['shared_location'])
            if shape is None:return
            ld=loc['data'];peers=[g,slot,loc['gid'],ld['shared_i_path'],ld['shared_s_path'],
                                  ld['shared_i_execution'],ld['shared_s_execution'],*ld['shared_roles']]
        else:return
        if self._existing(shape)['family']!='shape_splits' or slot not in self._existing(shape)['data']['shape_slots']:
            raise ValueError('Operational coordinate must belong to earned splitter')
        split=self.roles['split'];self._shape_source(shape);self._shape_source(split)
        for q in dict.fromkeys(peers):
            self._existing(q);self._shape_source(q);self._walk_edge(shape,q,g);self._walk_edge(slot,q,g)
        # The earned splitter can recall the same local I/S resources as its
        # slots; this does not populate an unfinished coordinate workspace.
        self._walk_edge(split,shape,g);self._walk_edge(split,g,g)
        self.operational_coordinate_sources.add(g)

    def emit(self,family,key,data):
        existed=(family,key) in self.keys
        g=super().emit(family,key,data)
        if self.operational_reuse_enabled and not existed and family in ('coordinate_executions','shared_location_uses'):
            self._operational_coordinate(g)
        return g

    def event(self,command,args):
        if command!='operational-reuse-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.core_definitions_enabled or self.operational_reuse_enabled:
            raise ValueError('Requires unupgraded Stage 52')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.operational_reuse_enabled=True
        for name in self.roles:self._operational_role(name)
        for family in ('coordinate_executions','shared_location_uses'):
            for row in self.archives[family]:self._operational_coordinate(row['gid'])

    def _operational_action(self,role,source):
        # Only the existing earned foundational actions support a new path
        # operand here. All other roles keep their existing exact witness or
        # structural workspace requirements. Never use a result as a formula.
        if role not in self.core_definition_roles:return None
        name=self._existing(role)['data']['name']
        if name not in ('I','S') or self.roles.get(name)!=role:return None
        row=self._existing(source)
        if row['family']=='paths':return name,source
        if row['family'] not in ('plane','operands_all','path_index','coordinate_executions'):return None
        field='coordinate_path' if row['family']=='coordinate_executions' else 'path'
        anchor=row['data'].get(field)
        if anchor is None:return None
        p=self._existing(anchor)
        if p['family']!='paths' or p['data']['state']!=row['data'].get('state'):return None
        if row['family']=='coordinate_executions' and p['data']['execution']!=row['data']['coordinate_execution']:return None
        return name,anchor

    def _workspace_offer(self,shape,trial,seq,parent,start,stop,role,inputs,route=None):
        if self.operational_reuse_enabled and len(inputs)==1:
            source=inputs[0];op=self._operational_action(role,source)
            if op is not None:
                # Existing exact witness is already offered by _nested_tick.
                # A live attempt goes through the same existing workspace queue.
                key=(role,source)
                if not self.shape_known_all.get(canonical([role,inputs])) and key not in self.live_done and key not in self.live_wait_seen:
                    self.live_wait_seen.add(key)
                    self.live_waiting.append((shape,trial,role,source,self.core_definition_roles[role],route))
                return
        return super()._workspace_offer(shape,trial,seq,parent,start,stop,role,inputs,route)

    def catchup(self,budget):
        # Preserve manual backlog-only mode: new primitive paths wait for
        # ordinary exploration. Already witnessed transitions remain usable.
        previous=self.operational_catchup;self.operational_catchup=True
        try:return super().catchup(budget)
        finally:self.operational_catchup=previous

    def _workspace_live(self):
        if not self.operational_reuse_enabled or not self.live_waiting:return super()._workspace_live()
        shape,trial,role,source,definition,route=self.live_waiting[0]
        op=self._operational_action(role,source) if type(source) is int else None
        if op is None:return super()._workspace_live()
        self.live_waiting.popleft();key=(role,source)
        if key in self.live_done:return
        if self.shape_known_all.get(canonical([role,[source]])):
            self.live_done.add(key);return
        slots=self._existing(shape)['data']['shape_slots']
        if shape in self.coordinate_contexts and shape not in self.coordinate_ready:
            self.live_waiting.append((shape,trial,role,source,definition,route));return
        free=next((q for q in slots if q not in self.zero_active),None)
        if free is None or self.master_identity in self.zero_active:
            self.live_waiting.append((shape,trial,role,source,definition,route));return
        action,anchor=op;p=self._existing(anchor)['data'];recipe=p['recipe']+action
        if self.operational_catchup and recipe not in self.paths:
            self.live_waiting.append((shape,trial,role,source,definition,route));return
        self.recall_resource(free,role);self.recall_resource(free,source)
        self.recall_resource(free,anchor)
        b=self._associate(free,source,association_family=self._existing(source)['family'],shape_record=shape)
        known=recipe in self.paths
        path,state=self.walk(recipe)
        info=self._shared_transition(path)
        if info is None or info[0]!=action or info[1]!=anchor:raise ValueError('Live I/S workspace transition mismatch')
        x=self.emit('operational_primitive_uses',canonical([role,source]),{
            'operation_shape':shape,'operation_trial':trial,'operation_owner':free,
            'operation_role':role,'operation_source':source,'operation_anchor':anchor,
            'operation_definition':definition,'operation_binding':b,'operation_path':path,
            'operation_execution':info[2],'state':list(state),
            'kind':'existing I/S transition recalled' if known else 'foundational I/S transition executed locally'})
        for q in (role,source,anchor,path,info[2],x):self._shape_source(q);self._walk_edge(free,q,x)
        self._return_zero(free,b,path,[path],'operational primitive workspace return',operation_witness=x)
        self._release_zero(free);self.live_done.add(key)
        # The actual output can participate in the existing nested evaluator.
        # Preserve the primitive witness and its original coordinate identity.
        self._part_index(x,role,[source],[path],False)

    def operational_reuse_view(self):
        indexed={r for r,_,_ in self.shape_by_witness.values()}
        return {'build':BUILD_VERSION,'enabled':self.operational_reuse_enabled,
                'earned_roles':len(self.roles),'connected_roles':len(self.operational_roles),
                'roles_with_indexed_witnesses':len(indexed),
                'splitter_coordinate_connections':len(self.operational_coordinate_sources),
                'live_primitive_uses':len(self.archives['operational_primitive_uses']),
                'scope':'earned role availability, existing exact/structural execution, live foundational I/S; not unseen-input generalisation of every role'}

REF_FIELDS.add('operation_witness')
_stage52_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['operational-reuse']:
        print(json.dumps(e.operational_reuse_view(),indent=2));return
    _stage52_debug(e,parts)
    if not parts or parts==['help']:print('debug operational-reuse')

EMERGENCE_RULES += """78. Stage 53 connects every earned role to the existing Z0 constructor and its evidence; availability alone does not establish executable generality.
79. An earned splitter and its own slots have reciprocal access to actual coordinate executions and shared I/S location witnesses, retaining distinct orientations and source records. Unfinished coordinate-first workspaces stay unfilled.
80. The existing nested workspace may invoke the already-earned I/S action on an actual path or explicit coordinate witness. Execute/reuse the original primitive transition in an earned slot, record it before explicit return, and offer the witnessed output through the existing role index. No multiplication formula, additional discovery lane or changed master orientation order. Other roles retain their existing exact/structural execution requirements.
"""


# Stage 54 — Fix 4. Execute earned split on witnessed paths, then reopen
# the same splitter frontier for their independently witnessed components.
Stage53Engine=Engine
_stage53_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'eie_foundation_v0_6_stage54_recursive_splitter_archive.json')
UI_VERSION='EIE Foundation v0.6-stage54 (Fix 4: recursive splitter execution)'
FAMILIES += ('recursive_splitter_uses',)
REF_FIELDS.update(('split_source','split_path','split_parts','split_capacity','split_trial',
    'split_bindings','split_executions','split_role','split_witness','split_parent'))

def validate_event(command,args):
    if command=='recursive-splitter-enable':
        if args:raise ValueError('Use recursive-splitter-enable')
    else:_stage53_validate(command,args)

class Engine(Stage53Engine):
    def __init__(self,*args,**kwargs):
        self.recursive_splitter_enabled=False
        self.recursive_splitter_pending=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='recursive-splitter-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.operational_reuse_enabled or self.recursive_splitter_enabled:
            raise ValueError('Requires unupgraded Stage 53')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.recursive_splitter_enabled=True
        # Reoffer already witnessed nested requests to the existing live queue.
        # Do not create new trials or change historical return records.
        for items in tuple(self.nested_waiting.values()):
            for shape,trial,seq,parent,start,stop,role,inputs in tuple(items):
                if role==self.roles.get('split') and len(inputs)==1:
                    self._workspace_offer(shape,trial,seq,parent,start,stop,role,list(inputs))

    def _split_path(self,source):
        row=self._existing(source)
        if row['family']=='paths':return source
        # Reuse Stage 53's validated typed coordinate-to-path connection.
        role=self.roles.get('I')
        if role is None:return None
        op=self._operational_action(role,source)
        return op[1] if op is not None else None

    def _split_options(self,path):
        # Literal prefix/suffix cuts only. Both parts must have independently
        # arrived at Z0; a local coordinate is not a root-relative suffix.
        d=self._existing(path)['data'];recipe=d['recipe']
        for cut in range(1,len(recipe)):
            left,right=recipe[:cut],recipe[cut:]
            if left in self.paths and right in self.paths:
                yield self.paths[left],self.paths[right]

    def _workspace_offer(self,shape,trial,seq,parent,start,stop,role,inputs,route=None):
        if self.recursive_splitter_enabled and role==self.roles.get('split') and len(inputs)==1:
            source=inputs[0];path=self._split_path(source)
            if path is not None and len(self._existing(path)['data']['recipe'])>1:
                # Distinct tag from inherited closed-expression split requests.
                key=(role,source)
                if key not in self.recursive_splitter_pending:
                    options=list(self._split_options(path))
                    if any(('recursive_splitter_uses',canonical([source,*parts])) not in self.keys for parts in options) or len(options)<len(self._existing(path)['data']['recipe'])-1:
                        self.recursive_splitter_pending.add(key)
                        self.live_waiting.append((shape,trial,role,('recursive-path',source),self.core_definition_roles[role],route))
                return
        return super()._workspace_offer(shape,trial,seq,parent,start,stop,role,inputs,route)

    def _workspace_live(self):
        if not self.recursive_splitter_enabled or not self.live_waiting:return super()._workspace_live()
        shape,trial,role,source,witness,route=self.live_waiting[0]
        if not (isinstance(source,tuple) and len(source)==2 and source[0]=='recursive-path'):
            return super()._workspace_live()
        self.live_waiting.popleft();source=source[1];key=(role,source)
        path=self._split_path(source);options=list(self._split_options(path))
        todo=[parts for parts in options if ('recursive_splitter_uses',canonical([source,*parts])) not in self.keys]
        if todo:
            parts=todo[0]
            capacity=self._available_shape(len(parts),trial,list(parts)) if self.master_identity not in self.zero_active else None
            if capacity is not None:
                self._execute_recursive_split(source,path,parts,capacity,trial,role,witness)
        # Missing suffix evidence or occupied/unfinished capacity is pending,
        # not a failed operation. One witnessed cut per existing live tick.
        if len(options)<len(self._existing(path)['data']['recipe'])-1 or any(('recursive_splitter_uses',canonical([source,*parts])) not in self.keys for parts in options):
            self.live_waiting.append((shape,trial,role,('recursive-path',source),witness,route))
        else:self.recursive_splitter_pending.discard(key)

    def _execute_recursive_split(self,source,path,parts,capacity,trial,role,witness):
        if role!=self.roles.get('split') or witness!=self.core_definition_roles.get(role):raise ValueError('Earned splitter required')
        if self._split_path(source)!=path or tuple(parts) not in self._split_options(path):raise ValueError('Independently witnessed literal split required')
        slots=self._existing(capacity)['data']['shape_slots']
        if len(slots)!=len(parts) or any(q in self.zero_active for q in slots):raise ValueError('Free earned splitter capacity required')
        if capacity in self.coordinate_contexts and capacity not in self.coordinate_ready:raise ValueError('Unfinished coordinate splitter')
        # Recheck actual primitive ancestry of each independently witnessed
        # path and the whole. No walk() call, missing suffix creation or reset.
        executions=[]
        for q in (path,*parts):
            cursor=q;chain=[]
            while cursor!=self.paths['']:
                info=self._shared_transition(cursor)
                if info is None:raise ValueError('Split requires actual primitive ancestry')
                chain.append(info[2]);cursor=info[1]
            executions.append(list(reversed(chain)))
        bindings=[]
        for slot,part in zip(slots,parts):
            self.recall_resource(slot,role);self.recall_resource(slot,source);self.recall_resource(slot,part)
            bindings.append(self._associate(slot,part,association_family='paths',shape_record=capacity,split_source=source))
        g=self.emit('recursive_splitter_uses',canonical([source,*parts]),{
            'split_source':source,'split_path':path,'split_parts':list(parts),'split_capacity':capacity,
            'split_trial':trial,'split_role':role,'split_witness':witness,'split_bindings':bindings,
            'split_execution_chains':executions,
            'split_executions':list(dict.fromkeys(q for chain in executions for q in chain)),
            'shape_slots':list(slots),
            'kind':'earned splitter applied to independently witnessed literal path parts; not coordinate arithmetic'})
        for slot,b,part in zip(slots,bindings,parts):
            for q in (g,role,source,path,part):self._shape_source(q);self._walk_edge(slot,q,g)
            self._return_zero(slot,b,part,[part],'recursive splitter component return',split_parent=g)
            self._release_zero(slot)
        self._part_index(g,role,[source],list(parts),False)
        # The original split operation can now be associated with either
        # smaller witnessed component through the same existing frontier.
        # Strictly shorter literal recipes prevent self-recursive split seeds.
        for part in dict.fromkeys(parts):
            if len(self._existing(part)['data']['recipe'])>1:
                self._walk_enqueue(capacity,(role,part),parent=trial,seed=g)
        return g

    def recursive_splitter_view(self):
        return {'build':BUILD_VERSION,'enabled':self.recursive_splitter_enabled,
                'executed_splits':len(self.archives['recursive_splitter_uses']),
                'pending_path_sources':len(self.recursive_splitter_pending),
                'scope':'literal witnessed I/S path decomposition and recursive frontier reuse; no inferred coordinate product'}

_stage53_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['recursive-splitter']:
        print(json.dumps(e.recursive_splitter_view(),indent=2));return
    _stage53_debug(e,parts)
    if not parts or parts==['help']:print('debug recursive-splitter')

EMERGENCE_RULES += """81. Stage 54 allows the earned splitter to execute on actual witnessed I/S paths and validated coordinate path references. Only independently arrived literal parts qualify; missing parts remain pending. Original orientation, identity and primitive ancestry are retained.
82. The existing live queue and earned capacity handle each witnessed cut. Local bindings and split evidence precede explicit component returns. Each shorter nonprimitive component is offered back to the same splitter frontier, and actual outputs enter the existing nested witness index. No new mathematical operation, supplied product, automatic reset, or independent scheduler.
"""

# Stage 55 — Fix 5. Return independently witnessed ordered joins to the
# existing nested evaluator as path outputs, not merely symbolic closures.
Stage54Engine=Engine
_stage54_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'eie_foundation_v0_6_stage55_recursive_merger_archive.json')
UI_VERSION='EIE Foundation v0.6-stage55 (Fix 5: recursive merger execution)'
FAMILIES += ('recursive_merger_uses',)
REF_FIELDS.update(('merge_sources','merge_paths','merge_path','merge_capacity','merge_trial',
    'merge_role','merge_witness','merge_join','merge_bindings','merge_executions','merge_parent'))

def validate_event(command,args):
    if command=='recursive-merger-enable':
        if args:raise ValueError('Use recursive-merger-enable')
    else:_stage54_validate(command,args)

class Engine(Stage54Engine):
    def __init__(self,*args,**kwargs):
        self.recursive_merger_enabled=False
        self.recursive_merger_pending=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='recursive-merger-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.recursive_splitter_enabled or self.recursive_merger_enabled:
            raise ValueError('Requires unupgraded Stage 54')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.recursive_merger_enabled=True
        for items in tuple(self.nested_waiting.values()):
            for shape,trial,seq,parent,start,stop,role,inputs in tuple(items):
                if role==self.roles.get('merge'):
                    self._merger_offer(shape,trial,role,inputs)
        for row in tuple(self.archives['recursive_splitter_uses']):
            d=row['data'];self._merger_offer(d['split_capacity'],d['split_trial'],self.roles['merge'],d['split_parts'])
        # Historical actual path trials remain eligible, without rewriting them.
        for row in tuple(self.archives['shape_trials']):
            d=row['data'];parts=d.get('shape_sources',[])
            if all(q is not None and self._existing(q)['family']=='paths' for q in parts):
                self._merger_offer(d['shape_record'],row['gid'],self.roles.get('merge'),parts)

    def _merger_offer(self,shape,trial,role,inputs,route=None):
        if not self.recursive_merger_enabled or role is None or role!=self.roles.get('merge') or len(inputs)<2:return
        if any(q is None for q in inputs):return
        parts=tuple(inputs);paths=tuple(self._split_path(q) for q in parts)
        if any(q is None for q in paths):return
        key=canonical([role,list(parts)])
        if key in self.recursive_merger_pending or ('recursive_merger_uses',key) in self.keys:return
        self.recursive_merger_pending.add(key)
        self.live_waiting.append((shape,trial,role,('recursive-merge',parts),self.core_definition_roles[role],route))

    def _workspace_offer(self,shape,trial,seq,parent,start,stop,role,inputs,route=None):
        # Preserve the existing structural closure branch as a separate outcome.
        super()._workspace_offer(shape,trial,seq,parent,start,stop,role,inputs,route)
        self._merger_offer(shape,trial,role,inputs,route)

    def _shape_candidate(self,shape,sources,**progress):
        trial=super()._shape_candidate(shape,sources,**progress)
        if self.recursive_merger_enabled and all(q is not None and self._existing(q)['family']=='paths' for q in sources):
            self._merger_offer(shape,trial,self.roles.get('merge'),sources)
        return trial

    def _execute_recursive_split(self,source,path,parts,capacity,trial,role,witness):
        g=super()._execute_recursive_split(source,path,parts,capacity,trial,role,witness)
        self._merger_offer(capacity,trial,self.roles.get('merge'),parts)
        return g

    def _workspace_live(self):
        if not self.recursive_merger_enabled or not self.live_waiting:return super()._workspace_live()
        shape,trial,role,tag,witness,route=self.live_waiting[0]
        if not (isinstance(tag,tuple) and len(tag)==2 and tag[0]=='recursive-merge'):
            return super()._workspace_live()
        self.live_waiting.popleft();sources=tag[1];key=canonical([role,list(sources)])
        if ('recursive_merger_uses',key) in self.keys:
            self.recursive_merger_pending.discard(key);return
        paths=tuple(self._split_path(q) for q in sources)
        recipe=''.join(self._existing(q)['data']['recipe'] for q in paths)
        # Do not execute an invented gap or insert a reset between parts.
        # The already existing exploration must independently reach the whole.
        if recipe in self.paths and self.master_identity not in self.zero_active:
            capacity=self._available_shape(len(paths),trial,list(paths))
            if capacity is not None:
                self._execute_recursive_merge(sources,paths,self.paths[recipe],capacity,trial,role,witness)
                self.recursive_merger_pending.discard(key);return
        self.live_waiting.append((shape,trial,role,tag,witness,route))

    def _merge_chain(self,path):
        chain=[];cursor=path
        while cursor!=self.paths['']:
            info=self._shared_transition(cursor)
            if info is None:raise ValueError('Merger requires actual primitive ancestry')
            chain.append(info[2]);cursor=info[1]
        return list(reversed(chain))

    def _execute_recursive_merge(self,sources,paths,path,capacity,trial,role,witness):
        if role!=self.roles.get('merge') or witness!=self.core_definition_roles.get(role):raise ValueError('Earned merger required')
        if len(sources)<2 or tuple(self._split_path(q) for q in sources)!=tuple(paths):raise ValueError('Typed witnessed paths required')
        recipe=''.join(self._existing(q)['data']['recipe'] for q in paths)
        if self.paths.get(recipe)!=path:raise ValueError('Independent arrival at ordered join required')
        slots=self._existing(capacity)['data']['shape_slots']
        if len(slots)!=len(paths) or any(q in self.zero_active for q in slots) or self.master_identity in self.zero_active:raise ValueError('Free earned merger capacity required')
        if capacity in self.coordinate_contexts and capacity not in self.coordinate_ready:raise ValueError('Unfinished coordinate splitter')
        chains=[self._merge_chain(q) for q in (*paths,path)]
        # Reuse the original observed literal join and its exact shape identity.
        join_trial=self._shape_candidate(capacity,list(paths),parent_trial=trial)
        join=self.keys.get(('shape_merges',canonical(['substitution',canonical([capacity,list(paths)])])))
        if join is None:
            self._shape_queue_join(capacity,list(paths))
            join=self.keys.get(('shape_merges',canonical(['substitution',canonical([capacity,list(paths)])])))
        if join is None or self._existing(join)['data'].get('result_path')!=path:raise ValueError('Existing literal join witness required')
        bindings=[]
        for slot,source in zip(slots,sources):
            self.recall_resource(slot,role);self.recall_resource(slot,source)
            bindings.append(self._associate(slot,source,association_family=self._existing(source)['family'],shape_record=capacity,merge_join=join))
        g=self.emit('recursive_merger_uses',canonical([role,list(sources)]),{
            'merge_sources':list(sources),'merge_paths':list(paths),'merge_path':path,
            'merge_capacity':capacity,'merge_trial':join_trial,'merge_parent':trial,
            'merge_role':role,'merge_witness':witness,'merge_join':join,'merge_bindings':bindings,
            'merge_execution_chains':chains,'merge_executions':list(dict.fromkeys(q for chain in chains for q in chain)),
            'shape_slots':list(slots),'kind':'earned merger reuses independently witnessed ordered literal join; no reset or numerical law'})
        for slot,b in zip(slots,bindings):
            for q in (g,role,join,path,*sources):self._shape_source(q);self._walk_edge(slot,q,g)
            self._return_zero(slot,b,path,[path],'recursive merger result return',merge_parent=g)
            self._release_zero(slot)
        self._part_index(g,role,list(sources),[path],False)
        # Output is now eligible for normal recursive split/merge and nested
        # role evaluation. No arbitrary extra operand is generated here.
        split=self.roles.get('split')
        if split is not None and len(recipe)>1 and len(slots)==2:
            self._walk_enqueue(capacity,(split,path),parent=trial,seed=g)
        return g

    def recursive_merger_view(self):
        return {'build':BUILD_VERSION,'enabled':self.recursive_merger_enabled,
                'executed_merges':len(self.archives['recursive_merger_uses']),
                'pending_ordered_joins':len(self.recursive_merger_pending),
                'scope':'actual witnessed literal path joins returned as reusable path outputs; unvisited joins remain pending'}

_stage54_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['recursive-merger']:
        print(json.dumps(e.recursive_merger_view(),indent=2));return
    _stage54_debug(e,parts)
    if not parts or parts==['help']:print('debug recursive-merger')

EMERGENCE_RULES += """83. Stage 55 offers witnessed splitter outputs, existing path trials and typed nested merger inputs to the existing live workspace. Structural closure remains distinct from an executed path result.
84. A literal ordered join is usable only after the whole independently arrives through I/S; retain original primitive ancestry, orientation, ordered parts and existing join witness. Unvisited joins remain pending. No new gap generator, reset, arithmetic rule or scheduler.
85. The witnessed merger output is indexed as a path for subsequent nested evaluation and splitter frontier reuse. Local binding and merger evidence precede explicit result return; inherited immediate master imprints remain unchanged.
"""

# Stage 56 — Fix 6. Reuse the existing directional spring at actual
# operation-result boundaries, while the originating slot remains bound.
Stage55Engine=Engine
_stage55_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'eie_foundation_v0_6_stage56_local_pre_return_archive.json')
UI_VERSION='EIE Foundation v0.6-stage56 (Fix 6: local pre-return exploration)'
FAMILIES += ('local_pre_return_uses',)
REF_FIELDS.update(('local_owner','local_binding','local_shape','local_origin_witness',
    'local_anchor','local_tokens','local_counter','local_spring','local_steps',
    'local_paths','local_final_path','local_pre_return','local_shared_uses'))
_LOCAL_RESULT_MODES={
    'operational primitive workspace return':('operation_witness','operational_primitive_uses','operation_path'),
    'recursive splitter component return':('split_parent','recursive_splitter_uses','split_parts'),
    'recursive merger result return':('merge_parent','recursive_merger_uses','merge_path'),
}

def validate_event(command,args):
    if command=='local-pre-return-enable':
        if args:raise ValueError('Use local-pre-return-enable')
    else:_stage55_validate(command,args)

class Engine(Stage55Engine):
    def __init__(self,*args,**kwargs):
        self.local_pre_return_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='local-pre-return-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.recursive_merger_enabled or self.local_pre_return_enabled:
            raise ValueError('Requires unupgraded Stage 55')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.local_pre_return_enabled=True

    def _local_result_capacity(self,slot,shape):
        # Use original earned slot capacity. A counter-born cohort keeps the
        # same token budget as its existing spring. A legacy literal splitter
        # has one actual component per slot; only that component licenses one
        # local transition, not a fabricated counter or extra slot.
        d=self._existing(shape)['data'];slots=d['shape_slots']
        if slot not in slots or d.get('applied_role')!=self.roles.get('split'):return None
        if shape in self.coordinate_contexts and shape not in self.coordinate_ready:return None
        tokens=d.get('capacity_resources');counter=d.get('coordinate_counter')
        if tokens:
            lineage=self.learning_lineage.get(slot)
            if lineage is None or self._existing(lineage)['data']['learning_shape']!=shape:return None
            earned=self._earned_capacity(len(tokens))
            if earned is None or earned!=(counter,tokens):raise ValueError('Local result requires original earned counter capacity')
            return counter,list(tokens)
        components=d.get('shape_components',[])
        if len(components)!=len(slots):return None
        component=components[slots.index(slot)]
        if not component or self._existing(component)['family']!='paths' or self._shared_transition(component) is None:return None
        return None,[component]

    def _continue_local_result(self,slot,binding,source,paths,mode,details):
        if self.zero_active.get(slot)!=binding or slot in self.spring_active:return None
        # Backlog-only mode must not create fresh local primitive paths.
        if self.operational_catchup:return None
        if self.keys.get(('zero_returns',str(binding))) is not None:return None
        spec=_LOCAL_RESULT_MODES.get(mode)
        if spec is None:return None
        field,family,result_field=spec;witness=details.get(field)
        if witness is None:return None
        row=self._existing(witness);d=row['data']
        if row['family']!=family:raise ValueError('Local result witness family mismatch')
        if source not in paths or self._existing(source)['family']!='paths':return None
        if family=='operational_primitive_uses':
            shape=d['operation_shape'];valid=d['operation_owner']==slot and d['operation_binding']==binding and d[result_field]==source
        else:
            prefix='split' if family=='recursive_splitter_uses' else 'merge'
            shape=d[prefix+'_capacity'];slots=d['shape_slots'];bindings=d[prefix+'_bindings']
            valid=slot in slots and bindings[slots.index(slot)]==binding
            valid=valid and (d[result_field][slots.index(slot)]==source if prefix=='split' else d[result_field]==source)
        if not valid:raise ValueError('Local result owner/binding/witness mismatch')
        if not all(self.roles.get(name) in self.core_definition_roles for name in ('I','S')):return None
        cap=self._local_result_capacity(slot,shape)
        if cap is None:return None
        counter,tokens=cap
        # Reuse the actual result, not a previous unrelated spring anchor.
        # Keep the inherited-learning spring's continuation untouched.
        self.recall_resource(slot,source)
        self._walk_edge(slot,source,witness)
        c={'path':source,'origin':self._existing(source)['data']['state'][0],'turned':False,'previous':None}
        c['spring']=self.emit('constructor_springs',str(binding),{
            'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':self.constructor_address,
            'spring_anchor':source,'spring_counter':counter,'spring_tokens':tokens,'spring_witness':witness,
            'kind':'operation result reused by same active slot; existing directional spring'})
        steps=self._spring_transitions(slot,binding,source,c,tokens,counter)
        local_paths=[self._existing(g)['data']['spring_path'] for g in steps]
        uses=[]
        for path in local_paths:uses.extend(self._shared_offer(slot,binding,source,path))
        g=self.emit('local_pre_return_uses',str(binding),{
            'local_owner':slot,'local_binding':binding,'local_shape':shape,'local_origin_witness':witness,
            'local_anchor':source,'local_tokens':tokens,'local_counter':counter,'local_spring':c['spring'],
            'local_steps':steps,'local_paths':local_paths,'local_final_path':c['path'],
            'local_shared_uses':list(dict.fromkeys(uses)),
            'kind':'actual same-binding directional continuation before explicit operation result return'})
        self._shape_source(g);self._walk_edge(slot,g,g)
        # Retain actual local results in the existing splitter frontier. Do not
        # change the original operation output or publish a substitute result.
        if shape not in self.coordinate_contexts or shape in self.coordinate_ready:
            slots=self._existing(shape)['data']['shape_slots']
            for path in dict.fromkeys(local_paths):
                self._walk_enqueue(shape,tuple(path if q==slot else 0 for q in slots),seed=g)
        return g

    def _return_zero(self,slot,binding,source,paths,mode,**details):
        if (self.local_pre_return_enabled and not self.core_registering and not details.get('return_coverage')
                and mode in _LOCAL_RESULT_MODES):
            g=self._continue_local_result(slot,binding,source,paths,mode,details)
            if g is not None:details['local_pre_return']=g
        return super()._return_zero(slot,binding,source,paths,mode,**details)

    def local_pre_return_view(self):
        rows=self.archives['local_pre_return_uses'];by_family={}
        for r in rows:
            family=self._existing(r['data']['local_origin_witness'])['family']
            by_family[family]=by_family.get(family,0)+1
        return {'build':BUILD_VERSION,'enabled':self.local_pre_return_enabled,'local_uses':len(rows),
                'by_operation':by_family,'local_transitions':sum(len(r['data']['local_steps']) for r in rows),
                'scope':'same active binding, existing directional spring; immediate shared imprints remain enabled'}

_stage55_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['local-pre-return']:
        print(json.dumps(e.local_pre_return_view(),indent=2));return
    _stage55_debug(e,parts)
    if not parts or parts==['help']:print('debug local-pre-return')

EMERGENCE_RULES += """86. Stage 56 connects actual live I/S, recursive splitter and recursive merger path outputs to the existing directional spring while the originating slot is still bound. Original operation result and inherited-learning continuation remain unchanged.
87. Counter-born slots use their existing earned spring tokens. Legacy witnessed literal splitter slots may use their own actual path component for one local continuation; no independent mathematical count is created. Unfinished capacity is not filled.
88. Local transitions, shared-location associations and continuation evidence precede the original explicit result return. The resulting paths enter the existing splitter frontier. Immediate shared discovery imprints remain active; isolation and master-update semantics are not certified by Fix 6.
"""

# Stage 57: explicit handover through the original Z0 return, not a second
# archive or a replacement for immediate character-sheet imprints.
Stage56Engine=Engine
_stage56_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'eie_foundation_v0_6_stage57_master_update_archive.json')
UI_VERSION='EIE Foundation v0.6-stage57 (Fix 7: master Z0 update)'
REF_FIELDS.update(('master_update_resources','master_update_paths','master_update_steps','master_update_owner'))

def validate_event(command,args):
    if command=='master-update-enable':
        if args:raise ValueError('Use master-update-enable')
    else:_stage56_validate(command,args)

class Engine(Stage56Engine):
    def __init__(self,*args,**kwargs):
        self.master_update_enabled=False
        self.master_update_returns={}
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='master-update-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.local_pre_return_enabled or self.master_update_enabled:
            raise ValueError('Requires unupgraded Stage 56')
        if not self.resource_availability_enabled:raise ValueError('Existing character sheets required')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.master_update_enabled=True

    def _master_update_bundle(self,d):
        owner=d['slot_record'];binding=d['binding_record']
        if owner==self.master_identity or d.get('return_coverage') or d.get('operation_registration'):return None
        local=d.get('local_pre_return');steps=list(d.get('spring_steps',[]));shared=list(d.get('shared_location_uses',[]))
        resources=[];paths=[]
        if local is not None:
            row=self._existing(local);ld=row['data']
            if row['family']!='local_pre_return_uses' or (ld['local_owner'],ld['local_binding'],ld['local_anchor'])!=(owner,binding,d['source_record']):
                raise ValueError('Master update local result identity mismatch')
            steps.extend(ld['local_steps']);shared.extend(ld['local_shared_uses']);resources.extend([local,ld['local_spring'],ld['local_origin_witness']])
        if not steps and not shared:return None
        if self.zero_active.get(owner)!=binding:raise ValueError('Master update requires original active binding')
        steps=list(dict.fromkeys(steps))
        for g in steps:
            row=self._existing(g);t=row['data']
            if row['family']!='constructor_transitions' or (t['spring_owner'],t['spring_binding'])!=(owner,binding):raise ValueError('Foreign master update step')
            path=t['spring_path'];info=self._shared_transition(path)
            if info is None or (info[1],info[2])!=(t['spring_anchor'],t['spring_execution']):raise ValueError('Master update transition mismatch')
            if self.roles.get(info[0])!=t['spring_role']:raise ValueError('Master update action mismatch')
            resources.extend([g,t['spring_root'],path,t['spring_execution']]);paths.append(path)
        for g in dict.fromkeys(shared):
            row=self._existing(g);t=row['data']
            if row['family']!='shared_location_uses' or (t['shared_owner'],t['shared_binding'])!=(owner,binding):raise ValueError('Foreign master update association')
            location=t['shared_location'];lr=self._existing(location)
            if lr['family']!='shared_locations':raise ValueError('Invalid shared location witness')
            resources.extend([g,location])
        if local is not None and paths!=ld['local_paths']:raise ValueError('Master update local path order mismatch')
        return {'master_update_owner':owner,'master_update_resources':list(dict.fromkeys(resources)),
                'master_update_paths':list(dict.fromkeys(paths)),'master_update_steps':steps}

    def emit(self,family,key,data):
        if (self.master_update_enabled and family=='zero_returns' and (family,key) not in self.keys):
            bundle=self._master_update_bundle(data)
            if bundle is not None:data={**data,**bundle}
        return super().emit(family,key,data)

    def _resource_links(self,ret):
        super()._resource_links(ret)
        d=self._existing(ret)['data'];resources=d.get('master_update_resources')
        if not self.master_update_enabled or resources is None:return
        owner=d['master_update_owner'];self.master_update_returns[ret]=tuple(resources)
        for q in resources:
            # Actual return carries explicit resource references; use the same
            # original stamped addresses on master and returning owner sheets.
            master=self.sheet_master_returns.setdefault(q,[])
            if ret not in master:master.append(ret)
            local=self.sheet_local_returns.setdefault(owner,{}).setdefault(q,[])
            if ret not in local:local.append(ret)
            self._shape_source(q);self._walk_edge(self.master_identity,q,ret);self._walk_edge(owner,q,ret)
        # Existing first-return path reuse queue; no new scheduler or path.
        for path in d['master_update_paths']:
            if path not in self.zero_return_seen:
                self.zero_return_seen.add(path);self.returned_path_records.setdefault(path,[]).append(ret)
                for witness in self.witnessed_slots.get(path,[]):self._queue_return_reuse(ret,witness)

    def master_update_view(self):
        return {'build':BUILD_VERSION,'enabled':self.master_update_enabled,
                'handover_returns':len(self.master_update_returns),
                'distinct_resources':len({q for rs in self.master_update_returns.values() for q in rs}),
                'path_references':sum(len(self._existing(g)['data']['master_update_paths']) for g in self.master_update_returns),
                'scope':'explicit return links existing local witnesses to master; immediate imprints remain active'}

_stage56_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['master-update']:
        print(json.dumps(e.master_update_view(),indent=2));return
    _stage56_debug(e,parts)
    if not parts or parts==['help']:print('debug master-update')

EMERGENCE_RULES += """89. Stage 57 connects actual same-binding local continuation steps and shared-location uses to the original explicit Z0 return; the master and originating slot receive the same original stamped addresses. Original source and returned_paths are retained.
90. Local path handovers enter the existing witnessed first-return reuse queue. Only recorded primitive transitions and explicit shared-location evidence are admitted; unresolved executions do not become results.
91. Immediate master and character imprints remain active. Explicit handover is an additional lifecycle connection, not a transaction, isolation boundary, new mathematical law or replacement scheduler.
"""

# Stage 58 — Fix 8: explicit master handover becomes a birth resource.
Stage57Engine=Engine
_stage57_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage58_zn_inheritance_archive.json')
UI_VERSION='EIE Foundation v0.6-stage58 (Fix 8: ZN inheritance and continuation)'
FAMILIES += ('zn_inheritance_uses',)
REF_FIELDS.update(('inherit_owner','inherit_lineage','inherit_predecessor','inherit_origin','inherit_return','inherit_binding','inherit_path','inherit_spring','inherit_steps','inherit_outputs','inherit_use'))

def validate_event(command,args):
    if command=='zn-inheritance-enable':
        if args:raise ValueError('Use zn-inheritance-enable')
    else:_stage57_validate(command,args)

class Engine(Stage57Engine):
    def __init__(self,*args,**kwargs):
        self.zn_inheritance_enabled=False
        self.inherited_handover_paths=[]
        self.inherited_use_by_binding={}
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='zn-inheritance-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.master_update_enabled or self.zn_inheritance_enabled:raise ValueError('Requires unupgraded Stage 57')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.zn_inheritance_enabled=True
        for ret in sorted(self.master_update_returns):self._inherit_index(ret)

    def _inherit_index(self,ret):
        for path in self._existing(ret)['data']['master_update_paths']:
            self.inherited_handover_paths.append((ret,path))

    def _resource_links(self,ret):
        already=ret in self.master_update_returns
        super()._resource_links(ret)
        if self.zn_inheritance_enabled and not already and ret in self.master_update_returns:self._inherit_index(ret)

    def _birth_next(self,slot):
        if not self.zn_inheritance_enabled:return super()._birth_next(slot)
        cutoff=self._existing(slot)['data'].get('birth_cutoff',slot-1)
        # Retain existing scope rotation; add one resumable birth scope.
        if slot not in self.birth_scope_state:
            scopes=self._birth_scopes(slot)
            if self.inherited_handover_paths and self.inherited_handover_paths[0][0]<=cutoff:scopes.append(('handover',None))
            self.birth_scope_state[slot]=(deque(scopes),{s:(self.learning_cursor[slot] if s==('walker',self.master_identity) else (None if s[0]=='walker' else 0)) for s in scopes})
        scopes,cursors=self.birth_scope_state[slot];seen=self.birth_offered.setdefault(slot,set())
        for _ in range(len(scopes)):
            scope=scopes[0];scopes.rotate(-1);kind,owner=scope
            if kind=='handover':
                if self.operational_catchup:continue
                index=cursors[scope]
                if index>=len(self.inherited_handover_paths):continue
                ret,q=self.inherited_handover_paths[index]
                if ret>cutoff:continue
                cursors[scope]=index+1
                owner=self._existing(ret)['data']['master_update_owner'];witness=ret
                if owner==slot:continue
            elif kind=='walker':
                q=self.walk_next.get((owner,cursors[scope]))
                if q is None:continue
                cursors[scope]=q
                if owner==self.master_identity:self.learning_cursor[slot]=q
                if not q or q==slot:continue
                witness=self.walk_edges[owner,q]
            else:
                pool=self.birth_tangents if kind=='tangent' else self.birth_recoveries
                index=cursors[scope]
                if index>=len(pool):continue
                q=pool[index];cursors[scope]=index+1;witness=q
            if q in seen:continue
            seen.add(q)
            return q,kind,owner,witness
        return None

    def _spring_local(self,slot,binding,source,local_step):
        bd=self._existing(binding)['data']
        if not self.zn_inheritance_enabled or bd.get('birth_scope')!='handover':return super()._spring_local(slot,binding,source,local_step)
        if self.operational_catchup or self.zero_active.get(slot)!=binding or slot in self.spring_active:return []
        origin,ret=bd['birth_sources'];rd=self._existing(ret)['data']
        cutoff=self._existing(slot)['data'].get('birth_cutoff',slot-1)
        lineage=self.learning_lineage.get(slot)
        if lineage is None:return []
        ld=self._existing(lineage)['data'];shape=ld['learning_shape']
        if (ret not in self.master_update_returns or origin!=rd['master_update_owner'] or origin==slot or ret>cutoff or not origin<ret<slot<binding or source not in rd['master_update_paths'] or self._shared_transition(source) is None or ld['learning_owner']!=slot):raise ValueError('Invalid inherited handover provenance')
        sd=self._existing(shape)['data'];tokens=sd['capacity_resources'];counter=sd['coordinate_counter']
        if self._earned_capacity(len(tokens))!=(counter,tokens):raise ValueError('Inherited execution requires earned capacity')
        self.recall_resource(slot,source);self._walk_edge(slot,source,ret)
        # Independent branch from actual inherited path; retain previous spring.
        c={'path':source,'origin':self._existing(source)['data']['state'][0],'turned':False,'previous':None}
        c['spring']=self.emit('constructor_springs',str(binding),{'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':self.constructor_address,'spring_anchor':source,'spring_counter':counter,'spring_tokens':tokens,'spring_witness':ret,'kind':'inherited master handover path; independent local directional continuation'})
        steps=self._spring_transitions(slot,binding,source,c,tokens,counter)
        outputs=[self._existing(g)['data']['spring_path'] for g in steps]
        g=self.emit('zn_inheritance_uses',str(binding),{'inherit_owner':slot,'inherit_lineage':lineage,'inherit_predecessor':ld['learning_predecessor'],'inherit_origin':origin,'inherit_return':ret,'inherit_binding':binding,'inherit_path':source,'inherit_spring':c['spring'],'inherit_steps':steps,'inherit_outputs':outputs,'kind':'actual directional continuation from prior explicit master handover'})
        self.inherited_use_by_binding[binding]=g
        self._shape_source(g);self._walk_edge(slot,g,g)
        for path in outputs:
            if path not in self.learning_offers[slot]:self.learning_offers[slot].append(path)
        return steps

    def emit(self,family,key,data):
        if self.zn_inheritance_enabled and family=='zero_returns':
            g=self.inherited_use_by_binding.get(data['binding_record'])
            if g is not None:data={**data,'inherit_use':g}
        return super().emit(family,key,data)

    def zn_inheritance_view(self):
        rows=self.archives['zn_inheritance_uses']
        return {'build':BUILD_VERSION,'enabled':self.zn_inheritance_enabled,'handover_path_references':len(self.inherited_handover_paths),'executed_inheritances':len(rows),'distinct_owners':len({r['data']['inherit_owner'] for r in rows}),'primitive_steps':sum(len(r['data']['inherit_steps']) for r in rows),'scope':'birth-eligible explicit handover paths; existing earned spring; not universal inheritance'}

_stage57_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['zn-inheritance']:
        print(json.dumps(e.zn_inheritance_view(),indent=2));return
    _stage57_debug(e,parts)
    if not parts or parts==['help']:print('debug zn-inheritance')

EMERGENCE_RULES += """92. Stage 58 offers explicit handover paths available at a later learning slot's birth via one additional scope in the existing learning rotation; all original scopes remain. Preserve origin, return, birth boundary and lineage.
93. Accepted inherited paths anchor an independent local spring using earned capacity; record transitions before explicit return, preserve prior spring, offer outputs through existing learning frontier.
94. Handover scope skips backlog-only catchup; arbitrary role execution, direct predecessor execution and publication isolation are not certified. Historical replay remains activation-gated.
"""

# Stage 59 — Fix 9: revisit unresolved local execution through the original
# learning slot, with exact witnessed path evidence and append-only provenance.
Stage58Engine=Engine
_stage58_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage61_emergence_audit_archive.json')
UI_VERSION='EIE Foundation v0.6-stage61 (Fix 11: emergence audit)'
FAMILIES += ('execution_recovery_uses',)
REF_FIELDS.update(('repair_request','repair_owner','repair_original_binding','repair_binding','repair_source','repair_peer','repair_witness','repair_chain','repair_path','repair_execution','repair_spring','repair_steps','repair_outputs','execution_recovery_use'))

def validate_event(command,args):
    if command=='execution-recovery-enable':
        if args:raise ValueError('Use execution-recovery-enable')
    else:_stage58_validate(command,args)

class Engine(Stage58Engine):
    def __init__(self,*args,**kwargs):
        self.execution_recovery_enabled=False
        self.execution_pending={}
        self.execution_recovered={}
        self.execution_recovery_by_binding={}
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='execution-recovery-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.zn_inheritance_enabled or self.execution_recovery_enabled:raise ValueError('Requires unupgraded Stage 58')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.execution_recovery_enabled=True
        for r in self.archives['constructor_local_steps']:self._remember_unresolved(r['gid'])

    def _remember_unresolved(self,g):
        d=self._existing(g)['data']
        if d['constructor_path'] is None and d['constructor_execution'] is None:
            self.execution_pending.setdefault(d['constructor_owner'],deque()).append(g)

    def _constructor_local_step(self,slot,binding,source):
        if self.execution_recovery_enabled and self._existing(binding)['data'].get('birth_scope')=='execution-recovery':return None
        g=super()._constructor_local_step(slot,binding,source)
        if self.execution_recovery_enabled and g is not None:self._remember_unresolved(g)
        return g

    def _recovery_witness(self,g):
        # Recover an exact executable path, not arbitrary graph equivalence.
        # The unresolved peer may acquire a typed path witness on a later pass.
        row=self._existing(g);d=row['data']
        if row['family']!='constructor_local_steps' or d['constructor_path'] is not None or d['constructor_execution'] is not None:return None
        peer=d['constructor_peer'];source=d['constructor_source']
        resolved=self._typed_path(peer)
        if resolved is not None:
            path,ex,chain=resolved
            return peer,path,ex,chain
        # A tangent's original operand can be the root (which has no primitive
        # execution). Its recorded result is an existing, executable I/S path.
        # Require exact direct ancestry and matching recorded recipe/state;
        # do not reinterpret a general relation as a mathematical law.
        for relation,operand in ((source,peer),(peer,source)):
            r=self._existing(relation);rd=r['data']
            if r['family']!='relations' or rd.get('kind')!='tangent' or rd.get('operand_paths')!=[operand]:continue
            path=rd.get('result_path')
            if path is None:continue
            info=self._shared_transition(path)
            if info is None or info[1]!=operand:continue
            pd=self._existing(path)['data']
            if rd.get('expanded_recipe')!=pd['recipe'] or rd.get('result_recipe')!=pd['recipe'] or rd.get('result_state')!=pd['state']:continue
            return relation,path,info[2],[relation,path]
        return None

    def _birth_next(self,slot):
        if self.execution_recovery_enabled and not self.operational_catchup and slot in self.learning_lineage:
            queue=self.execution_pending.get(slot)
            if queue:
                g=queue[0]
                # One retry check within the existing slot pass; no extra
                # discovery lane, no unbounded scan, unresolved work rotates.
                if self._recovery_witness(g) is not None:
                    d=self._existing(g)['data']
                    return d['constructor_source'],'execution-recovery',slot,g
                queue.rotate(-1)
        return super()._birth_next(slot)

    def _spring_local(self,slot,binding,source,local_step):
        bd=self._existing(binding)['data']
        if not self.execution_recovery_enabled or bd.get('birth_scope')!='execution-recovery':return super()._spring_local(slot,binding,source,local_step)
        if self.operational_catchup or self.zero_active.get(slot)!=binding or slot in self.spring_active:raise ValueError('Recovery requires active ordinary learning slot')
        owner,g=bd['birth_sources'];d=self._existing(g)['data'];queue=self.execution_pending.get(slot)
        if owner!=slot or d['constructor_owner']!=slot or d['constructor_source']!=source or not queue or queue[0]!=g or g in self.execution_recovered:raise ValueError('Recovery request identity mismatch')
        resolved=self._recovery_witness(g)
        if resolved is None:raise ValueError('Recovery witness unavailable')
        witness,anchor,execution,chain=resolved
        ld=self._existing(self.learning_lineage[slot])['data'];sd=self._existing(ld['learning_shape'])['data'];tokens=sd['capacity_resources'];counter=sd['coordinate_counter']
        if not tokens or self._earned_capacity(len(tokens))!=(counter,tokens):raise ValueError('Recovery requires earned capacity')
        self.recall_resource(slot,anchor);self._walk_edge(slot,anchor,witness)
        c={'path':anchor,'origin':self._existing(anchor)['data']['state'][0],'turned':False,'previous':None}
        c['spring']=self.emit('constructor_springs',str(binding),{'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':self.constructor_address,'spring_anchor':anchor,'spring_counter':counter,'spring_tokens':tokens,'spring_witness':g,'kind':'retry of unresolved association through exact witnessed path'})
        steps=self._spring_transitions(slot,binding,source,c,tokens,counter)
        outputs=[self._existing(q)['data']['spring_path'] for q in steps]
        use=self.emit('execution_recovery_uses',str(g),{'repair_request':g,'repair_owner':slot,'repair_original_binding':d['constructor_binding'],'repair_binding':binding,'repair_source':source,'repair_peer':d['constructor_peer'],'repair_witness':witness,'repair_chain':chain,'repair_path':anchor,'repair_execution':execution,'repair_spring':c['spring'],'repair_steps':steps,'repair_outputs':outputs,'kind':'unresolved local association revisited from verified path; original record preserved'})
        self.execution_recovered[g]=use;self.execution_recovery_by_binding[binding]=use;queue.popleft()
        self._shape_source(use);self._walk_edge(slot,use,use);self._walk_edge(g,use,use)
        for path in outputs:
            if path not in self.learning_offers[slot]:self.learning_offers[slot].append(path)
        return steps

    def emit(self,family,key,data):
        if self.execution_recovery_enabled and family=='zero_returns':
            use=self.execution_recovery_by_binding.get(data['binding_record'])
            if use is not None:data={**data,'execution_recovery_use':use}
        return super().emit(family,key,data)

    def _master_update_bundle(self,d):
        bundle=super()._master_update_bundle(d)
        use=d.get('execution_recovery_use')
        if self.execution_recovery_enabled and use is not None:
            r=self._existing(use)['data']
            if bundle is None or (r['repair_owner'],r['repair_binding'])!=(d['slot_record'],d['binding_record']):raise ValueError('Recovery return mismatch')
            bundle['master_update_resources']=list(dict.fromkeys(bundle['master_update_resources']+[use,r['repair_request'],r['repair_witness'],r['repair_path'],r['repair_execution']]))
        return bundle

    def execution_recovery_view(self):
        return {'build':BUILD_VERSION,'enabled':self.execution_recovery_enabled,'pending':sum(map(len,self.execution_pending.values())),'recovered':len(self.execution_recovered),'recovery_records':list(self.execution_recovered.values()),'scope':'original learning owner; exact typed peer or witnessed direct tangent; no restoration of deleted archive records'}

_stage58_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['execution-recovery']:
        print(json.dumps(e.execution_recovery_view(),indent=2));return
    _stage58_debug(e,parts)
    if not parts or parts==['help']:print('debug execution-recovery')

EMERGENCE_RULES += """95. Stage 59 retains unresolved constructor step identities as pending work. The same earned learning slot can revisit one pending request per existing ordinary pass; unresolved requests rotate without manufacturing results. Backlog-only mode does not execute the new retry route.
96. Only an exact typed peer path or a direct witnessed tangent result with matching original operand, recipe and state can anchor recovery. The original unresolved record survives. The existing directional spring uses earned capacity and returns original recovery provenance and actual outputs through master Z0.
97. This is execution-witness reconnection, not missing-record reconstruction, arbitrary role execution or an independently emerged scheduling law. Historical replay remains activation-gated.
"""

# Stage 61 / Fix 11: read-only audit of finite mathematical witnesses.
# Host arithmetic below is an independent verification oracle ONLY. It is never
# called by exploration, emitted as an earned result, or fed into the engine.
def emergence_audit(e, detail=False):
    counts={}; failed=[]; proofs=[]; unsupported=[]; relation_kinds={}
    def count(k):counts[k]=counts.get(k,0)+1
    def check(ok,g,kind,why):
        if ok:
            count(kind)
            if detail:proofs.append({'id':g,'type':kind,'witness':why})
        else:failed.append({'id':g,'type':kind,'reason':why})
    def independent(recipe):
        x=y=t=0
        for a in recipe:
            if a=='I':t=(t+1)%4
            elif a=='S':
                dx,dy=((1,0),(0,1),(-1,0),(0,-1))[t];x+=dx;y+=dy
            else:raise ValueError('Non I/S action')
        return (x,y,t)
    def decode(state):
        direction,p,i,n,j=state
        if any(set(v)-{'1'} for v in (p,i,n,j)) or (p and n) or (i and j):raise ValueError('Noncanonical unit banks')
        return (len(p)-len(n),len(i)-len(j),DIRECTIONS.index(direction))
    def row(g):return e.records[g-1] if type(g) is int and 0<g<=len(e.records) and e.records[g-1]['gid']==g else None
    paths={}; valid=set()
    for r in e.archives['paths']:
        g=r['gid'];d=r['data'];q=d['recipe'];paths[g]=d
        try:
            ok=independent(q)==decode(d['state'])
            if q:
                parent=row(d['parent']);ex=row(d['execution']);pd=parent['data'];ed=ex['data']
                ok=ok and parent['gid'] in valid and ex['family']=='primitives' and parent['gid']<ex['gid']<g and pd['recipe']+d['action']==q and ed['action']==d['action']==q[-1] and ed['before']==pd['state'] and ed['after']==d['state'] and ed['cancelled']==d['cancelled']
                if q[-1]=='S':
                    x,y,t=decode(pd['state']);dx,dy=((1,0),(0,1),(-1,0),(0,-1))[t]
                    ok=ok and d['cancelled']==(x*dx+y*dy<0)
                else:ok=ok and not d['cancelled']
            else:ok=ok and d['parent'] is None and d['action']=='Z0'
        except (KeyError,TypeError,ValueError,IndexError):ok=False
        check(ok,g,'finite_path_proofs','independent displacement/orientation and recorded primitive ancestry')
        if ok:valid.add(g)
    for r in e.archives['relations']:
        g=r['gid'];d=r['data'];k=d.get('kind');relation_kinds[k]=relation_kinds.get(k,0)+1
        target=d.get('result_path');ins=d.get('operand_paths',[])
        if target is None:unsupported.append({'id':g,'kind':k,'reason':'no asserted result'});continue
        if target not in valid or any(q not in valid for q in ins):failed.append({'id':g,'type':k,'reason':'missing verified path'});continue
        out=paths[target];q=out['recipe'];v=independent(q);a=[independent(paths[j]['recipe']) for j in ins]
        ok=d.get('result_state')==out['state'] and d.get('result_recipe')==q
        if k=='slot':ok=ok and ''.join(paths[j]['recipe'] for j in ins)==q
        elif k in ('tangent','cancellation'):
            ok=ok and len(ins)==1 and out['parent']==ins[0]
            if k=='cancellation':ok=ok and out['cancelled'] and d.get('execution')==out['execution']
        elif k in ('addition','difference','group'):
            ok=ok and len(a)==2 and all(t==v[2] for _,_,t in a) and (sum(x for x,y,t in a),sum(y for x,y,t in a))==v[:2]
        elif k=='repeat':
            factors=d.get('factor_paths',[]);blocks=d.get('blocks',[])
            ok=ok and len(factors)==2 and all(j in valid for j in factors) and bool(blocks) and len(blocks)==len(ins) and all(j==factors[0] for j in ins)
            if ok:
                b,c=[independent(paths[j]['recipe']) for j in factors]
                if d.get('component_merge_witness') is not None:
                    merge=row(d['component_merge_witness']);md=merge['data']
                    ok=(merge['family']=='recursive_merger_uses' and md['merge_paths']==ins and md['merge_path']==target and bool(md.get('component_trials'))
                        and c==(len(blocks),0,0) and b[2]==v[2]==0 and all(z==paths[factors[0]]['recipe'] for z in blocks)
                        and ''.join(blocks)==q and (b[0]*c[0],b[1]*c[0],0)==v)
                else:
                    ok=c==(len(blocks),0,0) and all(z==blocks[0] for z in blocks) and len(blocks[0])==abs(b[0])+abs(b[1]) and (b[0]*c[0],b[1]*c[0],b[2])==v
        else:unsupported.append({'id':g,'kind':k,'reason':'no independent validator for this relation type'});continue
        check(ok,g,'relation_'+k,'finite typed relation; actual operand and result paths')
    for r in e.archives['recursive_merger_uses']:
        d=r['data'];ins=d['merge_paths'];out=d['merge_path'];ok=out in valid and all(g in valid for g in ins)
        check(ok and ''.join(paths[g]['recipe'] for g in ins)==paths[out]['recipe'],r['gid'],'literal_merger_proofs','ordered path composition')
    for r in e.archives['recursive_splitter_uses']:
        d=r['data'];ins=d['split_parts'];out=d['split_path'];ok=out in valid and all(g in valid for g in ins)
        check(ok and ''.join(paths[g]['recipe'] for g in ins)==paths[out]['recipe'],r['gid'],'literal_splitter_proofs','ordered path decomposition')
    for r in e.archives['constructor_transitions']:
        d=r['data'];out=d['spring_path'];anchor=d['spring_anchor'];ok=out in valid and anchor in valid and paths[out]['parent']==anchor and paths[out]['execution']==d['spring_execution']
        check(ok,r['gid'],'constructor_transition_proofs','verified local transition reference (may reuse an existing proof)')
    targets={e.roles.get(n):n for n in ('I','S','split','merge')}
    requests={n:0 for n in targets.values()};eligible={n:0 for n in targets.values()}
    for items in e.nested_waiting.values():
        for shape,trial,seq,parent,start,stop,role,inputs in items:
            if role not in targets:continue
            n=targets[role];requests[n]+=1
            if n in ('I','S'):ok=len(inputs)==1 and e._operational_action(role,inputs[0]) is not None
            elif n=='split':ok=len(inputs)==1 and e._split_path(inputs[0]) is not None and len(paths[e._split_path(inputs[0])]['recipe'])>1
            else:ok=len(inputs)>1 and all(e._split_path(g) is not None for g in inputs)
            if ok:eligible[n]+=1
    result={'build':BUILD_VERSION,'archive_records':len(e.records),'counts':counts,'relation_kinds':relation_kinds,'failed':failed,'unvalidated_relations':unsupported,'nested_requests_by_role':requests,'eligible_path_requests_by_role':eligible,'live_queue_size':len(e.live_waiting),'coordinate_contexts':len(e.coordinate_contexts),'coordinate_ready':len(e.coordinate_ready),'pending_recursive_split':len(e.recursive_splitter_pending),'pending_recursive_merge':len(e.recursive_merger_pending),'natural_route_uses':{f:len(e.archives[f]) for f in ('recursive_splitter_uses','recursive_merger_uses','operational_primitive_uses')},'scope':'finite path and typed relationship proofs under the defined I/S rules; no general theorem or all-family validator; audit never feeds discovery'}
    if detail:result['proof_witnesses']=proofs
    return result

_stage60_debug=debug_lookup
def debug_lookup(e,parts):
    if parts in (['emergence-audit'],['emergence-audit','all']):
        print(json.dumps(emergence_audit(e,len(parts)>1),indent=2));return
    _stage60_debug(e,parts)
    if not parts or parts==['help']:print('debug emergence-audit [all]')

EMERGENCE_RULES += "98. Stage 61 read-only verification counts finite path and typed relation proof witnesses. Independent host arithmetic is confined to verification and never used as a discovery resource. No exploration rules changed.\n"

# Stage 62 / Fix 12. Storage infrastructure only. No new discovery records.
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage62_archive_recovery_archive.json')
UI_VERSION='EIE Foundation v0.6-stage62 (Fix 12: archive and recovery)'
_stage61_witness_sync=witness_sync

def _archive_lock(path):
    lock=path+'.lock'
    try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError:raise ValueError('Archive locked by another writer or interrupted save; inspect lock before manual removal')
    try:
        os.write(fd,canonical({'pid':os.getpid(),'wall_ns':time.time_ns(),'build':BUILD_VERSION}).encode())
        os.fsync(fd)
    except BaseException:
        os.close(fd);os.unlink(lock);raise
    os.close(fd)
    return lock

def _sidecar_prefix(e,path,kind,deep=False):
    name=path+'.'+kind+'.sqlite'
    if not os.path.exists(name):return {'state':'missing','count':0}
    db=witness_db(path,kind)
    try:
        if deep and db.execute('PRAGMA integrity_check').fetchall()!=[('ok',)]:raise ValueError(kind+' SQLite integrity check failed')
        tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {'metadata','witness','imprint'}<=tables:raise ValueError(kind+' incomplete sidecar schema')
        row=db.execute("SELECT value FROM metadata WHERE key='receipt'").fetchone()
        n,lo,hi=db.execute('SELECT COUNT(*),MIN(gid),MAX(gid) FROM witness').fetchone()
        if not row:
            if n or db.execute('SELECT 1 FROM imprint LIMIT 1').fetchone():raise ValueError(kind+' sidecar missing receipt')
            return {'state':'empty','count':0}
        receipt=json.loads(row[0]);verify_checkpoint(e.records,receipt)
        if n!=receipt['count'] or lo!=1 or hi!=n:raise ValueError(kind+' witness count/IDs disagree with receipt')
        for g,payload in db.execute('SELECT gid,payload FROM witness ORDER BY gid'):
            if canonical(e.records[g-1])!=payload:raise ValueError(kind+' witness history conflict at #'+str(g))
        out={'state':'current' if n==len(e.records) else 'lagging','count':n}
        if deep:
            total=0
            for owner,event,peer,snapshot in db.execute('SELECT owner,event,peer,snapshot FROM imprint'):
                if not (1<=owner<=event<=n and 1<=peer<=event and snapshot==canonical(stamped_id(e.records[peer-1]))):raise ValueError(kind+' invalid imprint at event #'+str(event))
                total+=1
            out['imprints']=total
        return out
    finally:db.close()

def archive_integrity(path,deep=False):
    """Offline diagnostic; never clears a lock or modifies discovery records."""
    path=os.path.abspath(path)
    e=load(path)
    result={'build':BUILD_VERSION,'archive':path,'count':len(e.records),'head':e.records[-1]['hash'], 'lock_present':os.path.exists(path+'.lock'),'sidecars':{}}
    if os.path.exists(path+'.head.json'):
        result['checkpoint_count']=read_receipt(path+'.head.json')['count']
    for kind in ('characters','discoveries'):
        try:result['sidecars'][kind]=_sidecar_prefix(e,path,kind,deep)
        except (ValueError,sqlite3.Error,KeyError,TypeError) as ex:result['sidecars'][kind]={'state':'conflict','error':str(ex)}
    return result

def save(e,path):
    path=os.path.abspath(path);lock=_archive_lock(path)
    try:
        # A lagging sidecar is a recoverable prefix; a divergent or ahead one is not.
        # Compare against the on-disk committed archive before writing any new data.
        if os.path.exists(path):
            with open(path,encoding='utf8') as f:old=json.load(f)
            verify_checkpoint(e.records,checkpoint(old['records']))
            limit=len(old['records']);del old
        else:limit=0
        for kind in ('characters','discoveries'):
            state=_sidecar_prefix(e,path,kind)
            if state['count']>limit:raise ValueError(kind+' sidecar ahead of committed archive; preserve files for repair')
        _save_json_locked(e,path)
        _stage61_witness_sync(e,path)
    finally:os.unlink(lock)

def witness_sync(e,path):
    # Startup previously bypassed the save lock. Check the committed head too.
    path=os.path.abspath(path);lock=_archive_lock(path)
    try:
        with open(path,encoding='utf8') as f:obj=json.load(f)
        if obj['count']!=len(e.records) or obj['head']!=e.records[-1]['hash']:raise ValueError('Archive changed since load; restart before syncing')
        del obj
        for kind in ('characters','discoveries'):_sidecar_prefix(e,path,kind)
        _stage61_witness_sync(e,path)
    finally:os.unlink(lock)

_stage61_main=main
def main():
    if '--archive-check' in sys.argv or '--archive-resync' in sys.argv:
        path=sys.argv[sys.argv.index('--archive')+1] if '--archive' in sys.argv else ARCHIVE
        if '--archive-resync' in sys.argv:
            # Normal save checks historical prefix, then advances receipt and sidecars.
            # Never automatically removes stale locks, rewrites conflicts or guesses timestamps.
            e=load(path);save(e,path)
        print(json.dumps(archive_integrity(path,'--deep' in sys.argv),indent=2));return
    return _stage61_main()

EMERGENCE_RULES += '99. Stage 62 holds the archive lock across JSON, receipt and both SQLite sidecars; verifies surviving witness prefixes; lagging verified sidecars can be resynchronized. No discovery rule changed.\n'

# Stage 63 / Fix 13: read-only trace of existing coordinate and expression work.
# No extra discovery pass, forced pair, role, slot, event or schedule change.
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage63_coordinate_readiness_archive.json')
UI_VERSION='EIE Foundation v0.6-stage63 (Fix 13: coordinate readiness)'

def coordinate_readiness(e,detail=False):
    """Inspect the existing queues without advancing any of them.

    Archive IDs and record distances are provenance/host diagnostics, not
    mathematical counters or scheduling decisions. Pending is not failure.
    """
    def shape_status(g):
        d=e._existing(g)['data'];slots=d['shape_slots']
        if any(q in e.zero_active for q in slots):return 'occupied'
        if g in e.coordinate_contexts and g not in e.coordinate_ready:return 'coordinate exploration incomplete'
        if d.get('capacity_resources') and g not in e.coordinate_ready:return 'capacity not coordinate-ready'
        return 'available'
    def capacities(width):
        return [r['gid'] for r in e.archives['shape_splits'] if len(r['data']['shape_slots'])==width and shape_status(r['gid'])=='available']
    pending=list(e.coordinate_pending);contexts=[]; ready=list(sorted(e.coordinate_ready)); head=len(e.records)
    for shape,cs in e.coordinate_contexts.items():
        slots=[]
        for c in cs:
            p=e._existing(c['path'])['data'];visits=c['visits'];done=bool(c.get('done'))
            action=None if done else (c['first'] if not c['started'] else ('S' if c['turn']=='IIII' else 'I'))
            slots.append({'slot':c['slot'],'path':c['path'],'recipe':p['recipe'],'state':p['state'],'first_action':c['first'],'turn_history':c['turn'],'next_action':action,'done':done,'active_binding':e.zero_active.get(c['slot']),'visits':len(visits),'last_visit':visits[-1] if visits else None,'records_since_visit':head-(visits[-1] if visits else shape),'retained_learning_offers':len(e.learning_offers.get(c['slot'],()))})
        contexts.append({'shape':shape,'width':len(cs),'counter':e._existing(shape)['data']['coordinate_counter'],'ready':shape in e.coordinate_ready,'pending_position':pending.index(shape) if shape in pending else None,'records_since_birth':head-shape,'status':shape_status(shape),'frontier_configurations':len(e.shape_frontiers.get(shape,())),'slots':slots})
    nested={};eligible={};admission={};requests=[]
    targets={e.roles[n]:n for n in ('I','S','split','merge') if n in e.roles}
    for items in e.nested_waiting.values():
        for shape,trial,seq,parent,start,stop,role,inputs in items:
            if role not in targets:continue
            name=targets[role];nested[name]=nested.get(name,0)+1
            if name in ('I','S'):
                ok=len(inputs)==1 and e._operational_action(role,inputs[0]) is not None
                why='typed path operand' if ok else 'requires one typed path operand'
            elif name=='split':
                path=e._split_path(inputs[0]) if len(inputs)==1 else None
                ok=path is not None and len(e._existing(path)['data']['recipe'])>1
                why='decomposable typed path' if ok else 'requires one witnessed nontrivial path'
            else:
                ok=len(inputs)>1 and all(e._split_path(q) is not None for q in inputs)
                why='ordered typed paths' if ok else 'requires multiple typed paths'
            if ok:eligible[name]=eligible.get(name,0)+1
            k=name+': '+why;admission[k]=admission.get(k,0)+1
            if detail:requests.append({'shape':shape,'trial':trial,'role':name,'inputs':list(inputs),'typed_eligible':ok,'reason':why})
    live=[];reasons={}
    for shape,trial,role,source,witness,route in e.live_waiting:
        name=e._existing(role)['data'].get('name');reason='existing lifecycle/structural route; inspect witness'
        if isinstance(source,tuple) and len(source)==2 and source[0]=='recursive-path':
            path=e._split_path(source[1]);opts=list(e._split_options(path));todo=[x for x in opts if ('recursive_splitter_uses',canonical([source[1],*x])) not in e.keys]
            reason=('waiting for independent suffix or remaining cut' if not todo else ('ready witnessed cut' if capacities(2) and e.master_identity not in e.zero_active else 'waiting for free two-slot capacity/master'))
        elif isinstance(source,tuple) and len(source)==2 and source[0]=='recursive-merge':
            paths=[e._split_path(q) for q in source[1]];recipe=''.join(e._existing(q)['data']['recipe'] for q in paths)
            reason=('waiting for independently witnessed join' if recipe not in e.paths else ('ready witnessed join' if capacities(len(paths)) and e.master_identity not in e.zero_active else 'waiting for free matching capacity/master'))
        elif type(source) is int and e._operational_action(role,source) is not None:
            reason=('exact witness already indexed' if e.shape_known_all.get(canonical([role,[source]])) else ('coordinate exploration incomplete' if shape in e.coordinate_contexts and shape not in e.coordinate_ready else ('waiting for free slot/master' if all(q in e.zero_active for q in e._existing(shape)['data']['shape_slots']) or e.master_identity in e.zero_active else 'eligible live I/S transition')))
        reasons[reason]=reasons.get(reason,0)+1
        if detail:live.append({'shape':shape,'trial':trial,'role':name,'source':source,'witness':witness,'reason':reason,'records_since_trial':head-trial})
    result={'build':BUILD_VERSION,'archive_records':head,'master_units':e.ordered_units,'master_turn':e.ordered_turn,'master_stage':e.ordered_stage,'coordinate_pending_order':pending,'coordinate_ready':ready,'contexts':contexts,'available_two_slot_shapes':capacities(2),'available_five_slot_shapes':capacities(5),'nested_queue_size':len(e.nested_queue),'shape_trial_queue_size':len(e.shape_trials_queue),'nested_requests':nested,'typed_eligible_requests':eligible,'nested_admission_reasons':admission,'live_queue_size':len(e.live_waiting),'live_queue_reasons':reasons,'natural_route_uses':{f:len(e.archives[f]) for f in ('recursive_splitter_uses','recursive_merger_uses','operational_primitive_uses')},'scope':'read-only queue snapshot, not a new scheduler; record distance is not elapsed wall time; eligibility does not guarantee next dispatch'}
    if detail:result.update(nested_request_detail=requests,live_request_detail=live)
    return result

_stage62_debug=debug_lookup
def debug_lookup(e,parts):
    if parts in (['coordinate-readiness'],['coordinate-readiness','all']):
        print(json.dumps(coordinate_readiness(e,len(parts)>1),indent=2));return
    _stage62_debug(e,parts)
    if not parts or parts==['help']:print('debug coordinate-readiness [all]')

EMERGENCE_RULES += '100. Stage 63 exposes the existing coordinate context and expression admission states without modifying their discovery rules, priorities or archive records.\n'

# Stage 64 / Fix 13B. The old route and reciprocal walker remain intact.
Stage63Engine=Engine
_stage63_validate=validate_event
FAMILIES += ('witnessed_operand_admissions',)
REF_FIELDS.update(('admission_shape','admission_route','admission_path','admission_role',
                   'admission_edge','admission_trial','admission_slot','admission_definition'))
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage64_witnessed_operands_archive.json')
UI_VERSION='EIE Foundation v0.6-stage64 (Fix 13B: witnessed operand admission)'

def validate_event(command,args):
    if command=='witnessed-operand-enable':
        if args:raise ValueError('Use witnessed-operand-enable')
    else:_stage63_validate(command,args)

class Engine(Stage63Engine):
    def __init__(self,*args,**kwargs):
        self.witnessed_operand_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='witnessed-operand-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.execution_recovery_enabled or self.witnessed_operand_enabled:
            raise ValueError('Requires unupgraded Stage 63')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.witnessed_operand_enabled=True

    def _route_trial(self,role,path,capacity):
        super()._route_trial(role,path,capacity)
        if not self.witnessed_operand_enabled:return
        # The route itself already witnessed this path and selected an earned
        # slot. Retain its role-only configuration. Offer independent typed
        # alternatives using existing reciprocal role/path links, not a new
        # Cartesian operand search or a target result.
        route=self.keys['workspace_routes',canonical([role,path,capacity])]
        self._admit_route_path(route)

    def _admit_route_path(self,route):
        rd=self._existing(route)['data'];shape=rd['route_capacity'];path=rd['route_path']
        sd=self._existing(shape)['data'];slots=sd['shape_slots']
        if len(slots)!=2 or any(q in self.zero_active for q in slots) or self.master_identity in self.zero_active:return
        if (shape in self.coordinate_contexts or sd.get('capacity_resources')) and shape not in self.coordinate_ready:return
        if self._existing(path)['family']!='paths':return
        # Snapshot before offering: new trial bookkeeping must not supply its
        # own eligibility. Use the existing typed executor contracts; roles
        # with no unary path implementation remain in the ordinary frontier.
        candidates=[]
        for r in self.core_definition_roles:
            edge=self.walk_edges.get((r,path))
            if edge is None or self.walk_edges.get((path,r)) is None:continue
            if self._operational_action(r,path) is None and not (r==self.roles.get('split') and len(self._existing(path)['data']['recipe'])>1):continue
            candidates.append((r,edge))
        for r,edge in candidates:
            slot=rd['route_slot'];config=tuple(path if q==slot else r for q in slots)
            key=canonical([shape,list(config)])
            if ('witnessed_operand_admissions',key) in self.keys:continue
            # The ordinary candidate method performs the association/return,
            # closure, and nested enqueue. No primitive is called here.
            g=self.emit('witnessed_operand_admissions',key,{'admission_shape':shape,
                'admission_route':route,'admission_path':path,'admission_role':r,
                'admission_edge':edge,'admission_slot':slot,
                'admission_definition':self.core_definition_roles[r],
                'shape_sources':list(config),'kind':'witnessed role/path offer; not an asserted result'})
            trial=self._shape_candidate(shape,list(config),source_visit=self.source_visit,workspace_route=route,operand_admission=g)
            self._shape_source(g);self._walk_edge(g,trial,g)
            if config not in self.shape_config_seen.setdefault(shape,set()):
                self.shape_config_seen[shape].add(config)
                for q,source in zip(slots,config):
                    self.walk_expanders.setdefault(shape,deque()).append((config,trial,q,source,None))
            # Like the original route, submit to the same live queue now;
            # the nested evaluator separately processes the recorded candidate.
            # Never use the old role-only route as a slot execution constraint.
            self._workspace_offer(shape,trial,config,None,0,2,r,[path])

    def operand_admission_view(self):
        return {'build':BUILD_VERSION,'enabled':self.witnessed_operand_enabled,
                'offers':len(self.archives['witnessed_operand_admissions']),
                'live_primitive_uses':len(self.archives['operational_primitive_uses']),
                'recursive_split_uses':len(self.archives['recursive_splitter_uses']),
                'scope':'existing reciprocal path/role offers; no asserted mathematical result'}

REF_FIELDS.add('operand_admission')
_stage63_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['operand-admission']:
        print(json.dumps(e.operand_admission_view(),indent=2));return
    _stage63_debug(e,parts)
    if not parts or parts==['help']:print('debug operand-admission | debug family witnessed_operand_admissions')

EMERGENCE_RULES += '101. Stage 64 retains role-only workspace routes and offers reciprocal witnessed path/role alternatives through existing earned capacity and typed execution. No new mathematical rule, target or replacement I/S schedule.\n'

# Stage 65 / Fix 14: an earned slot IS the persistent holder identity.
# u is a state/denotation, not a new mathematical operand or resource address.
Stage64Engine=Engine
_stage64_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage65_unassigned_slots_archive.json')
UI_VERSION='EIE Foundation v0.6-stage65 (Fix 14: unassigned slot identity)'

def validate_event(command,args):
    if command=='unassigned-slots-enable':
        if args:raise ValueError('Use unassigned-slots-enable')
    else:_stage64_validate(command,args)

class Engine(Stage64Engine):
    def __init__(self,*args,**kwargs):
        self.unassigned_slots_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='unassigned-slots-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.witnessed_operand_enabled or self.unassigned_slots_enabled:
            raise ValueError('Requires unupgraded Stage 64')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.unassigned_slots_enabled=True

    def _earned_holder(self,slot):
        # The original split-born ZN is the holder, not its currently bound value.
        # During a literal splitter's initial association the owner index may
        # not yet exist, but its immutable birth witness is already present.
        r=self._existing(slot)
        return r['family'] in ('zn','zero_slots') and (slot in self.shape_owner or 'shape_witness' in r['data'])

    def _holder_source(self,source):
        # The old reciprocal walker uses address 0 for None. Neither denotes
        # the real zero path, which has a positive archive record identity.
        if source is None or (type(source) is int and source==0) or source=='u':return None
        self._existing(source)
        return source

    def _shape_candidate(self,shape,sources,**progress):
        if self.unassigned_slots_enabled:
            sources=[self._holder_source(q) for q in sources]
        return super()._shape_candidate(shape,sources,**progress)

    def emit(self,family,key,data):
        if getattr(self,'zero_holder_enabled',False) and (family,key) not in self.keys:
            data=self._zero_holder_metadata(family,data)
        elif self.unassigned_slots_enabled and (family,key) not in self.keys:
            # Add lifecycle information to existing events instead of minting
            # new resources that would enter the reciprocal discovery queue.
            if family in ('zn','zero_slots') and 'shape_witness' in data:
                data={**data,'holder_initial_state':'u'}
            elif family in ('zero_bindings','zero_returns','zero_releases') and self._earned_holder(data['slot_record']):
                if family=='zero_bindings':
                    data={**data,'holder_before':'u','holder_after':'bound'}
                elif family=='zero_returns':
                    data={**data,'holder_state':'bound'}
                else:
                    data={**data,'holder_before':'bound','holder_after':'u'}
            elif family=='shape_trials':
                slots=data['shape_slots'];sources=data['shape_sources']
                if len(slots)!=len(sources):raise ValueError('Holder capacity mismatch')
                data={**data,'holder_states':['u' if q is None else 'bound' for q in sources]}
        return super().emit(family,key,data)

    def holder_state(self,slot,history=False):
        if not self._earned_holder(slot):raise ValueError('Expected an existing earned splitter slot ID')
        d=self._existing(slot)['data'];shape=self.shape_owner.get(slot)
        binding=self.zero_active.get(slot)
        source=self._existing(binding)['data']['source_record'] if binding is not None else None
        # This is a live view of the existing association, not an independent
        # state store. A real zero-valued path remains an assigned resource.
        result={'slot':slot,'shape':shape,'birth_witness':d.get('shape_witness'),
                'state':'u' if binding is None else 'bound','binding':binding,'source':source,
                'source_family':None if source is None else self._existing(source)['family'],
                'accept_family':d.get('accept_family','*'),'mode':d.get('mode'),
                'position':None if shape is None else self._existing(shape)['data']['shape_slots'].index(slot),
                'coordinate_ready':None if shape not in self.coordinate_contexts else shape in self.coordinate_ready,
                'pending_frontier_configurations':len(self.shape_frontiers.get(shape,())),
                'retained_learning_offers':len(self.learning_offers.get(slot,()))}
        if history:
            result['history']=[{'record':r['gid'],'family':r['family'],'binding':r['data'].get('binding_record',r['gid']),'source':r['data'].get('source_record'),'state':'u' if r['family']=='zero_releases' else 'bound'}
                for r in self.records if r['family'] in ('zero_bindings','zero_returns','zero_releases') and r['data']['slot_record']==slot]
            result['partial_trials']=[r['gid'] for r in self.archives['shape_trials'] if slot in r['data']['shape_slots'] and r['data']['shape_sources'][r['data']['shape_slots'].index(slot)] is None]
        return result

    def holder_view(self,shape=None):
        if shape is not None:
            r=self._existing(shape)
            if r['family']!='shape_splits':raise ValueError('Expected earned splitter shape ID')
            return {'shape':shape,'holders':[self.holder_state(q) for q in r['data']['shape_slots']]}
        slots=list(self.shape_owner)
        return {'build':BUILD_VERSION,'enabled':self.unassigned_slots_enabled,
                'earned_holders':len(slots),'unassigned':sum(q not in self.zero_active for q in slots),
                'assigned':sum(q in self.zero_active for q in slots),
                'five_slot_shapes':[r['gid'] for r in self.archives['shape_splits'] if len(r['data']['shape_slots'])==5],
                'explicit_trial_states':sum('holder_states' in r['data'] for r in self.archives['shape_trials']),
                'partial_trials':sum(None in r['data']['shape_sources'] for r in self.archives['shape_trials']),
                'scope':'existing earned holder identities; u is not a numerical resource; no operator or equality denotation supplied'}

_stage64_debug=debug_lookup
def debug_lookup(e,parts):
    if parts and parts[0]=='holders' and len(parts)<=2:
        print(json.dumps(e.holder_view(int(parts[1].lstrip('#')) if len(parts)==2 else None),indent=2));return
    if len(parts)==2 and parts[0]=='holder':
        print(json.dumps(e.holder_state(int(parts[1].lstrip('#')),history=True),indent=2));return
    _stage64_debug(e,parts)
    if not parts or parts==['help']:print('debug holders [SHAPE_ID] | debug holder SLOT_ID')

EMERGENCE_RULES += '102. Stage 65 records u as the unassigned state of each existing earned splitter slot; its original identity, compatible resource, binding, return, release and partial trial remain separate. All positions use the same lifecycle; no extra resource, slot allocator or mathematical rule.\n'

# Stage 66: the unassigned holder is its own earned ZN at its existing zero
# origin. 0u is a contextual denotation, u its short readout. None/address 0
# remain host encodings of absence of an explicit association, not entities.
# Historical Stage 65 annotations are replayed unchanged until activation.
Stage65Engine=Engine
_stage65_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage66_zero_holders_archive.json')
UI_VERSION='EIE Foundation v0.6-stage66 (Fix 14 correction: Z0-rooted holders)'

def validate_event(command,args):
    if command=='zero-holder-enable':
        if args:raise ValueError('Use zero-holder-enable')
    else:_stage65_validate(command,args)

class Engine(Stage65Engine):
    def __init__(self,*args,**kwargs):
        self.zero_holder_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='zero-holder-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.unassigned_slots_enabled or self.zero_holder_enabled:
            raise ValueError('Requires unupgraded Stage 65')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.zero_holder_enabled=True

    def _holder_source(self,source):
        if self.zero_holder_enabled and source=='0u':return None
        return super()._holder_source(source)

    def _zero_holder_origin(self,slot):
        if not self._earned_holder(slot):raise ValueError('Expected earned ZN holder')
        origin=self._existing(slot)['data']['zero_origin']
        if origin!=self.paths['']:raise ValueError('Holder must retain original zero path')
        return origin

    def _zero_holder_metadata(self,family,data):
        # No second state map, no new slot, no counter or synthetic resource.
        # Only the old annotation changes. Existing source_record is the
        # authoritative association; an empty holder refers to its own ZN.
        if family in ('zn','zero_slots') and 'shape_witness' in data:
            if data['zero_origin']!=self.paths['']:raise ValueError('Invalid holder zero origin')
            return {**data,'holder_initial_state':'0u'}
        if family in ('zero_bindings','zero_returns','zero_releases') and self._earned_holder(data['slot_record']):
            slot=data['slot_record'];self._zero_holder_origin(slot)
            if family=='zero_bindings':return {**data,'holder_before':'0u','holder_after':'bound'}
            if family=='zero_returns':return {**data,'holder_state':'bound'}
            return {**data,'holder_before':'bound','holder_after':'0u'}
        if family=='shape_trials':
            slots=data['shape_slots'];sources=data['shape_sources']
            if len(slots)!=len(sources):raise ValueError('Holder capacity mismatch')
            for q in slots:self._zero_holder_origin(q)
            return {**data,'holder_states':['0u' if q is None else 'bound' for q in sources]}
        return data

    def holder_state(self,slot,history=False):
        view=super().holder_state(slot,history)
        if not self.zero_holder_enabled:return view
        d=self._existing(slot)['data'];shape=view['shape'];origin=self._zero_holder_origin(slot)
        shape_data={} if shape is None else self._existing(shape)['data']
        source=view['source'];unassigned=view['binding'] is None
        view.update(state='0u' if unassigned else 'bound',
                    denotation='u' if unassigned else None,
                    zero_origin=origin,holder_identity=slot,
                    effective_resource=slot if unassigned else source,
                    association_kind='unassigned' if unassigned else 'self' if source==slot else 'zero' if source==origin else 'resource',
                    capacity_witness=d.get('capacity_resource'),
                    coordinate_counter=shape_data.get('coordinate_counter'),
                    zero_master=d.get('birth_master',self.master_identity))
        # History retains the actual record annotation from its own version;
        # don't relabel a Stage 65 record as if it were written by Stage 66.
        if history:
            for item in view['history']:
                rd=self._existing(item['record'])['data']
                item['state']=rd.get('holder_after',rd.get('holder_state',item['state']))
        return view

    def holder_view(self,shape=None):
        view=super().holder_view(shape)
        if self.zero_holder_enabled and shape is None:
            view.update(zero_holder_enabled=True,zero_origin=self.paths[''],
                scope='each earned ZN is its own 0u holder, rooted in its original zero; u is short display; explicit associations may include zero or the same ZN')
        return view

_stage65_debug=debug_lookup
def debug_lookup(e,parts):
    if len(parts)==2 and parts[0]=='zero-holder':
        print(json.dumps(e.holder_state(int(parts[1].lstrip('#')),history=True),indent=2));return
    _stage65_debug(e,parts)
    if not parts or parts==['help']:print('debug zero-holder SLOT_ID | debug holders [SHAPE_ID]')

EMERGENCE_RULES += '103. Stage 66: each earned ZN holder retains its original zero origin and own identity. 0u denotes that zero in unassigned context, displayed as u. Binding to the same identity or root zero uses the existing association cycle. No new zero resource, counter or scheduler; original records and their versioned annotations remain unchanged.\n'

# Stage 67 / Fix 15: symbolic notation belongs to the earned ZN sheet.
# Existing birth, trial, bind, return and release records carry the payload.
# The existing reciprocal character imprints own those records. No second
# symbol resource, registry, independent counter or mathematical executor.
Stage66Engine=Engine
_stage66_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage67_symbolic_wabbits_archive.json')
UI_VERSION='EIE Foundation v0.6-stage67 (Fix 15: symbolic Wabbit imprints)'

def validate_event(command,args):
    if command=='symbolic-wabbits-enable':
        if args:raise ValueError('Use symbolic-wabbits-enable')
    else:_stage66_validate(command,args)

class Engine(Stage66Engine):
    def __init__(self,*args,**kwargs):
        self.symbolic_wabbits_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='symbolic-wabbits-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.zero_holder_enabled or self.symbolic_wabbits_enabled:
            raise ValueError('Requires unupgraded Stage 66')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.symbolic_wabbits_enabled=True

    def _symbolic_label(self,slot,shape):
        # Supplied display alphabet only; the identity/capacity is earned.
        # Position is the original ordered slot list, not a new counter.
        slots=self._existing(shape)['data']['shape_slots']
        pos=slots.index(slot)
        alphabet=('a','b','c','x','d','e','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','y','z')
        return alphabet[pos] if pos<len(alphabet) else 'h'+str(slot)

    def emit(self,family,key,data):
        if self.symbolic_wabbits_enabled and (family,key) not in self.keys:
            if family in ('zn','zero_slots') and 'shape_witness' in data:
                # Birth witnesses earned capacity, not first operational use.
                # The first actual unassigned association/trial is separately
                # recoverable from the existing Wabbit's direct imprints.
                data={**data,'symbolic_birth':{'transform':'Z0 to 0u','denotation':'u','phase':'origin','identity':'own earned ZN'}}
            elif family=='shape_trials':
                slots=data['shape_slots'];sources=data['shape_sources'];shape=data['shape_record']
                if len(slots)!=len(sources) or slots!=self._existing(shape)['data']['shape_slots']:
                    raise ValueError('Symbolic trial must use its original earned shape')
                data={**data,'symbolic_occurrences':[{'holder':q,'scope':shape,'name':self._symbolic_label(q,shape),
                      'display':'u' if src is None else self._symbolic_label(q,shape),
                      'state':'0u' if src is None else 'bound','resource':q if src is None else src,
                      'phase':'exploration'} for q,src in zip(slots,sources)],
                      # Existing shape_slots are earned availability, not a proof
                      # of the capacity required to finish an expression. Fix 16
                      # must obtain demand from a separate expression witness.
                      'symbolic_needed_capacity':data.get('symbolic_needed_capacity')}
                if getattr(self,'path_shapes_enabled',False):
                    data={**data,'symbolic_occurrences':[self._path_symbol_occurrence(o,src) for o,src in zip(data['symbolic_occurrences'],sources)]}
            elif family in ('zero_bindings','zero_returns','zero_releases') and self._earned_holder(data['slot_record']):
                if not data.get('return_coverage') and not (family=='zero_releases' and self._existing(data['binding_record'])['data'].get('return_coverage')) and not getattr(self,'core_registering',False):
                    q=data['slot_record'];phase={'zero_bindings':'use','zero_returns':'update','zero_releases':'release'}[family]
                    data={**data,'symbolic_interaction':{'holder':q,'phase':phase,
                        'from_zero':family=='zero_bindings','to_zero':family=='zero_releases',
                        'denotation':'u' if family=='zero_releases' else None}}
        return super().emit(family,key,data)

    def symbolic_sheet(self,owner):
        """Read the actual Wabbit's own birth and direct character imprints.

        No global scan, label registry, shadow symbolic store or new state.
        First occurrence and later updates are existing immutable records.
        """
        if not self._earned_holder(owner):raise ValueError('Expected existing earned ZN holder')
        birth=self._existing(owner);direct=self.sheet_local_returns.get(owner,{})
        rows=[];first=None;name=None;scope=None;first_u=None
        if 'symbolic_birth' in birth['data']:
            rows.append({'record':owner,'family':birth['family'],'imprint':birth['data']['symbolic_birth']})
        # Direct links are the pre-existing per-character sheet, not a global
        # list. Exact payload is retained in the original stamped event.
        for gid in sorted(direct):
            if gid==owner:continue
            r=self._existing(gid);d=r['data'];items=[]
            for occurrence in d.get('symbolic_occurrences',()):
                if occurrence['holder']==owner:
                    items.append(occurrence)
                    if name is None:name=occurrence['name'];scope=occurrence['scope'];first=gid
                    elif (name,scope)!=(occurrence['name'],occurrence['scope']):
                        if occurrence.get('path_symbol_mode') and scope==occurrence['scope']:
                            name=occurrence['name'];first=gid # explicit new display epoch; old imprints retained
                        else:raise ValueError('Conflicting scoped denotation')
                    if occurrence['state']=='0u' and first_u is None:first_u=gid
            item=d.get('symbolic_interaction')
            if item and item['holder']==owner:
                items.append(item)
                if first_u is None and (item['from_zero'] or item['to_zero']):first_u=gid
            for item in items:rows.append({'record':gid,'family':r['family'],'imprint':item})
        return {'owner':owner,'zero_origin':birth['data']['zero_origin'],'capacity_witness':birth['data'].get('capacity_resource'),
                'birth_imprint':owner if 'symbolic_birth' in birth['data'] else None,
                'first_u_imprint':first_u,'first_denotation_imprint':first,'name':name,'scope':scope,
                'earned_shape':self.shape_owner.get(owner),
                'needed_expression_capacity':None, # no expression-demand witness yet
                'capacity_scope':'earned availability is not expression demand',
                'current':self.holder_state(owner),'imprints':rows,
                'authority':'existing ZN birth and direct reciprocal character imprints; original stamped records'}

    def symbolic_view(self):
        sheets=[self.symbolic_sheet(q) for q in self.shape_owner]
        return {'build':BUILD_VERSION,'enabled':self.symbolic_wabbits_enabled,'holders':len(sheets),
                'zero_imprinted':sum(v['first_u_imprint'] is not None for v in sheets),
                'symbolic_births':sum(v['birth_imprint'] is not None for v in sheets),
                'known_expression_capacity_needs':0,
                'named_in_trial':sum(v['first_denotation_imprint'] is not None for v in sheets),
                'owned_imprints':sum(len(v['imprints']) for v in sheets),
                'names_are':'scoped display labels, not earned mathematical operators or variable laws'}

_stage66_historical_sheet=historical_sheet
def historical_sheet(e,path,gid,character=False):
    d=_stage66_historical_sheet(e,path,gid,character)
    if character and e.symbolic_wabbits_enabled and e._earned_holder(gid):
        d['symbolic_wabbit']=e.symbolic_sheet(gid)
    return d

_stage66_debug=debug_lookup
def debug_lookup(e,parts):
    if parts and parts[0]=='symbolic-wabbits' and len(parts)<=2:
        print(json.dumps(e.symbolic_sheet(int(parts[1].lstrip('#'))) if len(parts)==2 else e.symbolic_view(),indent=2));return
    _stage66_debug(e,parts)
    if not parts or parts==['help']:print('debug symbolic-wabbits [SLOT_ID]')

EMERGENCE_RULES += '104. Stage 67: earned ZN births retain zero origin; first actual unassigned use and scoped symbolic occurrences are witnessed by existing interactions. Character sheets own those witness references. Earned capacity does not establish expression demand; unknown demand stays unknown until witnessed. Host notation labels do not assert an operation or mathematical law. No separate concept registry, mathematical counter or scheduler.\n'

# Stage 68: reuse the existing relation index as expression demand, and the
# original splitter, master recall and association workspace as its import.
# These receipts are links to original stamped records, not a symbol store.
Stage67Engine=Engine
_stage67_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage68_expression_import_archive.json')
UI_VERSION='EIE Foundation v0.6-stage68 (Fix 16: expression demand and master import)'
FAMILIES += ('expression_imports',)
REF_FIELDS.update(('expression_witness','expression_resources','expression_holders','expression_shape','expression_trial','expression_prior'))

def validate_event(command,args):
    if command=='expression-import-enable':
        if args:raise ValueError('Use expression-import-enable')
    else:_stage67_validate(command,args)

class Engine(Stage67Engine):
    def __init__(self,*args,**kwargs):
        self.expression_import_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='expression-import-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.symbolic_wabbits_enabled or self.expression_import_enabled:
            raise ValueError('Requires unupgraded Stage 67')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.expression_import_enabled=True

    def _expression_components(self,witness):
        # Demand is the five occurrences of an independently witnessed binary
        # relation, not the size of a splitter. The relation itself occupies
        # position four; '=' is notation, not a newly supplied executable role.
        row=self._existing(witness);info=self.shape_by_witness.get(witness)
        if row['family']!='relations' or info is None:return None
        role,inputs,outputs=info
        if len(inputs)!=2 or len(outputs)!=1:return None
        if role not in self.operational_roles:return None
        if row['data'].get('kind') not in ('addition','subtraction','multiplication','repeat','division','difference'):return None
        if any(self._existing(q)['family']!='paths' for q in list(inputs)+list(outputs)):return None
        components=[inputs[0],role,inputs[1],witness,outputs[0]]
        if any(q not in self.sheet_master_returns for q in components):return None
        return components

    def _expression_compatible_shapes(self,components):
        # Existing slot descriptors and coordinate readiness remain authority.
        # Prefer exact fit, then any sufficient existing shape, otherwise the
        # greatest compatible earned prefix. Extra holders remain untouched.
        width=len(components);eligible=[]
        for row in self.archives['shape_splits']:
            shape=row['gid'];d=row['data'];slots=d['shape_slots']
            if not slots or any(q in self.zero_active for q in slots):continue
            if (shape in self.coordinate_contexts or d.get('capacity_resources')) and shape not in self.coordinate_ready:continue
            if any(self._slot_descriptor(q).get('mode')!='general' or self._slot_descriptor(q).get('accept_family','*') not in ('*',self._existing(src)['family']) for q,src in zip(slots,components)):continue
            eligible.append((shape,len(slots)))
        return sorted(eligible,key=lambda item:(0 if item[1]==width else 1 if item[1]>width else 2,abs(item[1]-width),item[0]))

    def _expression_import(self,witness,components):
        needed=len(components)
        previous=[self.keys.get(('expression_imports',canonical([witness,n]))) for n in range(needed+1)]
        if previous[-1] is not None:return None
        prior=next((q for q in reversed(previous) if q is not None),None)
        prior_count=0 if prior is None else self._existing(prior)['data']['imported_positions']
        options=self._expression_compatible_shapes(components)
        # Use the existing counter splitter for an exact-capacity request if
        # none is ready. Its normal coordinate exploration is not bypassed.
        if not options or options[0][1]!=needed:
            self._available_shape(needed,witness,components)
            options=self._expression_compatible_shapes(components)
        shape,available=options[0] if options else (None,0)
        used=min(needed,available)
        if prior is not None and used<=prior_count:return None
        if shape is not None:
            slots=self._existing(shape)['data']['shape_slots']
            holders=list(slots[:used]);sources=list(components[:used])+[None]*(available-used)
            for holder,source in zip(holders,components):
                self._validate_binding(holder,source)
                recall=self.recall_resource(holder,source)
                if recall['record']['gid']!=source or source not in self.sheet_master_returns:
                    raise ValueError('Expression requires existing master resource')
            trial=self._shape_candidate(shape,sources,expression_witness=witness,symbolic_needed_capacity=needed)
        else:holders=[];trial=None
        return self.emit('expression_imports',canonical([witness,used]),{
            'expression_witness':witness,'expression_resources':components,'expression_holders':holders,
            'expression_shape':shape,'expression_trial':trial,'expression_prior':prior,
            'needed_capacity':needed,'earned_available_capacity':available,'imported_positions':used,
            'pending_positions':list(range(used,needed)),'spare_capacity':available-used,
            'position_kinds':['operand','operation','operand','relation','operand'],
            'kind':'existing witnessed binary expression import; equality notation only; not new proof',
            'status':'complete association' if used==needed else 'pending capacity'})

    def _shape_compose(self):
        super()._shape_compose()
        if not self.expression_import_enabled:return
        # The existing composition pass admits one additional witnessed
        # expression. Its own archive receipts identify unfinished work;
        # no independent counter, scheduler, task queue or symbol database.
        for witness in tuple(self.shape_by_witness):
            components=self._expression_components(witness)
            if components is None:continue
            if self._expression_import(witness,components) is not None:break

    def expression_view(self,owner=None):
        if owner is None:rows=self.archives['expression_imports']
        else:
            self._existing(owner)
            rows=[self._existing(q) for q in self.sheet_local_returns.get(owner,{}) if self._existing(q)['family']=='expression_imports']
        return {'records':[{'record':r['gid'],**r['data']} for r in rows],
                'imports':len(rows),'complete':sum(r['data']['status']=='complete association' for r in rows),
                'pending':sum(r['data']['status']=='pending capacity' for r in rows)}

    def expression_readout(self,receipt):
        # Read existing stamped data; no new coordinates, operations or paths
        # are used by the explorer. Missing positions have no invented ZN.
        row=self._existing(receipt)
        if row['family']!='expression_imports':raise ValueError('Expected expression import receipt')
        d=row['data'];positions=[]
        for pos,src in enumerate(d['expression_resources']):
            holder=d['expression_holders'][pos] if pos<d['imported_positions'] else None
            resource=self._existing(src);rd=resource['data']
            entry={'position':pos+1,'kind':d['position_kinds'][pos],'holder':holder,'required_resource':src,
                   'bound_resource':src if holder is not None else None,'display':'u'}
            if holder is not None:
                if resource['family']=='paths':
                    entry.update(display=number_name(coordinates(rd['state'])),recipe=rd['recipe'],
                        state=rd['state'],orientation=rd['state'][0],parent=rd.get('parent'),execution=rd.get('execution'))
                elif resource['family']=='roles':
                    entry.update(display={'add':'+','subtract':'-','multiply':'*','divide':'/'}.get(rd['name'],rd['name']),role=rd['name'],role_evidence=rd['evidence'])
                elif resource['family']=='relations':entry.update(display='=',relation_kind=rd['kind'])
            positions.append(entry)
        return {'record':receipt,'expression_witness':d['expression_witness'],'expression':' '.join(p['display'] for p in positions),
                'positions':positions,'needed_capacity':d['needed_capacity'],'earned_available_capacity':d['earned_available_capacity'],
                'status':d['status'],'notation':'readout only; original witness is authority, not a supplied equation solver'}

    def symbolic_view(self):
        view=super().symbolic_view()
        if self.expression_import_enabled:
            rows=self.archives['expression_imports']
            view['known_expression_capacity_needs']=len({r['data']['expression_witness'] for r in rows})
        return view

    def symbolic_sheet(self,owner):
        result=super().symbolic_sheet(owner)
        if self.expression_import_enabled:
            imports=self.expression_view(owner)['records'];result['expression_imports']=imports
            # Each request has its own demand; a holder may participate in more
            # than one expression. No invented universal scalar demand.
            result['needed_expression_capacity']=None if not imports else imports[-1]['needed_capacity']
        return result

_stage67_debug=debug_lookup
def debug_lookup(e,parts):
    if parts and parts[0]=='expression-imports' and len(parts)<=2:
        print(json.dumps(e.expression_view(int(parts[1].lstrip('#')) if len(parts)==2 else None),indent=2));return
    if len(parts)==2 and parts[0]=='expression-import':
        print(json.dumps(e.expression_readout(int(parts[1].lstrip('#'))),indent=2));return
    _stage67_debug(e,parts)
    if not parts or parts==['help']:print('debug expression-imports [WABBIT_OR_WITNESS_ID] | debug expression-import RECEIPT_ID')

EMERGENCE_RULES += '105. Stage 68: existing witnessed binary relations supply five occurrence demands independently of earned capacity. Existing free compatible splitter holders import original path, role and relation resources from master Z0. Partial imports retain missing positions and previous receipts; unused excess slots stay blank. Equality notation is not a new mathematical role. No new answer, counter or scheduler.\n'

# Stage 69 / Fix 17: connect existing counter workspaces and symbolic closure
# resources. No new mathematical evaluator, counter, allocator or work queue.
Stage68Engine=Engine
_stage68_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage69_recursive_workspace_archive.json')
UI_VERSION='EIE Foundation v0.6-stage69 (Fix 17: recursive symbolic workspace and counter expansion)'
REF_FIELDS.update(('workspace_counter_parent','workspace_counter_owner','workspace_prior_slots',
    'expression_search_owner','expression_origin_import','workspace_search_owner',
    'workspace_outer_import','workspace_inner_closure','workspace_boundary_witness',
    'workspace_split_witness','workspace_merge_witness','workspace_origin_trial',
    'workspace_expanded_trial','workspace_expanded_sources'))

def validate_event(command,args):
    if command=='recursive-workspace-enable':
        if args:raise ValueError('Use recursive-workspace-enable')
    else:_stage68_validate(command,args)

class Engine(Stage68Engine):
    def __init__(self,*args,**kwargs):
        self.recursive_workspace_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='recursive-workspace-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.expression_import_enabled or self.recursive_workspace_enabled:
            raise ValueError('Requires unupgraded Stage 68')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.recursive_workspace_enabled=True

    def emit(self,family,key,data):
        if self.recursive_workspace_enabled and (family,key) not in self.keys:
            if family=='shape_splits' and data.get('coordinate_counter'):
                # Same actual earned counter prefix, new wider existing
                # coordinate-first splitter. Prior sheets are not rewritten.
                tokens=data['capacity_resources'];prior=None
                for r in self.archives['shape_splits']:
                    d=r['data'];old=d.get('capacity_resources',[])
                    if d.get('coordinate_counter') and old and len(old)<len(tokens) and tokens[:len(old)]==old:
                        if prior is None or len(old)>len(prior['data']['capacity_resources']):prior=r
                if prior is None:
                    owner=data['shape_slots'][0];oldslots=[];parent=None
                else:
                    pd=prior['data'];owner=pd.get('workspace_counter_owner',pd['shape_slots'][0]);oldslots=pd['shape_slots'];parent=prior['gid']
                data={**data,'workspace_counter_parent':parent,'workspace_counter_owner':owner,
                      'workspace_prior_slots':list(oldslots)}
            elif family=='expression_imports' and data.get('expression_holders'):
                prior=data.get('expression_prior');old=None if prior is None else self._existing(prior)['data']
                owner=data['expression_holders'][0] if old is None or not old.get('expression_holders') else old.get('expression_search_owner',old['expression_holders'][0])
                origin=None if prior is None else (old.get('expression_origin_import') or prior)
                data={**data,'expression_search_owner':owner,'expression_origin_import':origin}
        return super().emit(family,key,data)

    def _expression_import(self,witness,components):
        receipt=super()._expression_import(witness,components)
        if not self.recursive_workspace_enabled or receipt is None:return receipt
        d=self._existing(receipt)['data'];owner=d.get('expression_search_owner')
        if owner is not None and d['expression_prior'] is not None and owner not in self.zero_active:
            # The original holder participates in the wider import by the
            # existing character association/return cycle, not by copying slots.
            b=self._associate(owner,receipt,association_family='expression_imports',shape_record=self.shape_owner[owner])
            self._return_zero(owner,b,receipt,[],'original search Wabbit continuation',expression_prior=d['expression_prior'])
            self._release_zero(owner)
        return receipt

    def _recursive_symbolic_offer(self):
        # A closed expression's independently indexed boundary result can be
        # admitted as an operand only where that exact path was witnessed.
        # The existing nested evaluator, not this admission, resolves it.
        boundary=self.roles.get('boundary');split=self.roles.get('split');merge=self.roles.get('merge')
        if None in (boundary,split,merge) or self.master_identity in self.zero_active:return
        imports=self.archives['expression_imports']
        for w,(role,inputs,outputs) in tuple(self.shape_by_witness.items()):
            if role!=boundary or len(inputs)!=1 or len(outputs)!=1:continue
            owner=inputs[0];whole=self._closed_record(owner)
            if whole is None or owner in self.zero_active:continue
            if self._existing(outputs[0])['family']!='paths':continue
            wd=self._existing(whole)['data'];parts=wd['shape_components'];inner=wd['shape_application']
            if len(parts)<2:continue
            for r in imports:
                d=r['data']
                if d['status']!='complete association' or d['expression_trial']==inner:continue
                for pos in (0,2):
                    components=d['expression_resources']
                    if components[pos]!=outputs[0]:continue
                    # No separate task queue; the original trial records are
                    # the duplicate guard and the character owns their imprint.
                    seq=list(components);seq[pos]=owner
                    options=self._expression_compatible_shapes(seq)
                    capacity=next((q for q,n in options if n==len(seq)),None)
                    if capacity is None:continue
                    key=canonical([capacity,seq])
                    if ('shape_trials',key) in self.keys:continue
                    if any(t['data'].get('workspace_outer_import')==r['gid'] and t['data'].get('workspace_inner_closure')==whole and t['data'].get('workspace_operand_position')==pos for t in self.archives['shape_trials']):continue
                    # Reuse the original structural splitter and exact merger
                    # with original ordered parts. No numerical evaluation.
                    sc=self._available_shape(len(parts),whole,parts)
                    if sc is None:continue
                    k=canonical([whole,parts])
                    if ('core_splits',k) not in self.keys:self._part_split_merge(whole,parts,sc)
                    sp=self.keys[('core_splits',k)];mg=self.keys[('core_merges',k)]
                    trial=self._shape_candidate(capacity,seq,workspace_search_owner=owner,
                        workspace_outer_import=r['gid'],workspace_inner_closure=whole,
                        workspace_origin_trial=inner,workspace_boundary_witness=w,
                        workspace_split_witness=sp,workspace_merge_witness=mg,
                        workspace_operand_position=pos,
                        workspace_expanded_sources=seq[:pos]+list(parts)+seq[pos+1:],
                        workspace_expanded_needed=len(seq)-1+len(parts),
                        symbolic_needed_capacity=len(seq))
                    # Existing boundary evaluation is invoked on the actual
                    # nested trial; it can only reuse indexed witnesses.
                    self._closed_operand_trial(capacity,trial,tuple(seq),None)
                    # The existing closure character itself takes part in the
                    # new rabbit hole; both earlier and later records survive.
                    b=self._associate(owner,trial,association_family='shape_trials',shape_record=capacity)
                    self._return_zero(owner,b,trial,[],'available Wabbit recursive workspace participation')
                    self._release_zero(owner)
                    return trial

    def _recursive_symbolic_expand(self):
        # The old trial carries the demand even while no larger shape exists.
        # Use actual earned placements; retain the original grouped closure.
        for row in self.archives['shape_trials']:
            d=row['data'];seq=d.get('workspace_expanded_sources')
            if seq is None:continue
            key=canonical(['symbolic-expansion',row['gid']])
            if ('workspace_continuations',key) in self.keys:continue
            owner=d['workspace_search_owner']
            if owner in self.zero_active:continue
            options=self._expression_compatible_shapes(seq)
            capacity=next((q for q,n in options if n>=len(seq)),None)
            if capacity is None:
                self._available_shape(len(seq),row['gid'],seq)
                continue
            slots=self._existing(capacity)['data']['shape_slots']
            sources=list(seq)+[None]*(len(slots)-len(seq))
            # This flat placement is a candidate for exploration, not a proof
            # that an unparenthesized expression has the same value. Its group
            # boundary and original closed expression remain explicit.
            trial=self._shape_candidate(capacity,sources,parent_trial=row['gid'],symbolic_needed_capacity=len(seq))
            pos=d['workspace_operand_position'];parts=self._existing(d['workspace_inner_closure'])['data']['shape_components']
            g=self.emit('workspace_continuations',key,{'workspace_trial':row['gid'],
                'workspace_parent':d['workspace_origin_trial'],'workspace_capacity':capacity,
                'workspace_slots':slots,'workspace_outputs':list(seq),
                'workspace_expanded_trial':trial,'workspace_search_owner':owner,
                'workspace_inner_closure':d['workspace_inner_closure'],
                'workspace_outer_import':d['workspace_outer_import'],
                'workspace_group_span':[pos,pos+len(parts)],'needed_capacity':len(seq),
                'earned_available_capacity':len(slots),'master_identity':self.master_identity,
                'kind':'expanded symbolic placement candidate; original grouping retained; no equivalence asserted'})
            b=self._associate(owner,g,association_family='workspace_continuations',shape_record=capacity)
            self._return_zero(owner,b,g,[],'same Wabbit expanded symbolic workspace return');self._release_zero(owner)
            return g

    def _shape_compose(self):
        super()._shape_compose()
        if self.recursive_workspace_enabled:
            if self._recursive_symbolic_expand() is None:self._recursive_symbolic_offer()

    def recursive_workspace_view(self,owner=None):
        shapes=[r for r in self.archives['shape_splits'] if 'workspace_counter_owner' in r['data']]
        trials=[r for r in self.archives['shape_trials'] if 'workspace_search_owner' in r['data']]
        imports=[r for r in self.archives['expression_imports'] if r['data'].get('expression_origin_import') is not None]
        def view(rows,field):return [{'record':r['gid'],**r['data']} for r in rows if owner is None or r['data'].get(field)==owner]
        return {'counter_workspaces':view(shapes,'workspace_counter_owner'),'recursive_trials':view(trials,'workspace_search_owner'),
                'continued_imports':view(imports,'expression_search_owner'),
                'expanded_workspaces':view([r for r in self.archives['workspace_continuations'] if 'workspace_expanded_trial' in r['data']],'workspace_search_owner')}

_stage68_debug=debug_lookup
def debug_lookup(e,parts):
    if parts and parts[0]=='recursive-workspace' and len(parts)<=2:
        print(json.dumps(e.recursive_workspace_view(int(parts[1].lstrip('#')) if len(parts)==2 else None),indent=2));return
    _stage68_debug(e,parts)
    if not parts or parts==['help']:print('debug recursive-workspace [WABBIT_ID]')

EMERGENCE_RULES += '106. Stage 69: successive earned counter splitter workspaces retain the original counter prefix and owner reference. Existing closed-expression boundary witnesses can enter compatible outer slots; use original structural split/merge and nested evaluation. Partial imports retain the original owner reference and use its association cycle. No independent counter, slot allocator or mathematical result.\n'

# Fix 18: existing expression path occurrences enter the original I/S and
# splitter executor. No complex arithmetic, new resource store or allocator.
Stage69Engine=Engine
_stage69_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage70_four_plane_workspace_archive.json')
UI_VERSION='EIE Foundation v0.6-stage70 (Fix 18: four-plane workspace composition)'
REF_FIELDS.update(('plane_import','plane_source_path','plane_operation','plane_search_owner','plane_definition','plane_origin_trial'))

def validate_event(command,args):
    if command=='four-plane-workspace-enable':
        if args:raise ValueError('Use four-plane-workspace-enable')
    else:_stage69_validate(command,args)

class Engine(Stage69Engine):
    def __init__(self,*args,**kwargs):
        self.four_plane_workspace_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='four-plane-workspace-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.recursive_workspace_enabled or self.four_plane_workspace_enabled:
            raise ValueError('Requires unupgraded Stage 69')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.four_plane_workspace_enabled=True

    def _four_plane_offer(self):
        if self.master_identity in self.zero_active:return
        # Actual witnessed expression imports, not an enumerated result table.
        # Shared foundational I/S definitions do not require a prior result
        # on this exact path. Other operations retain their existing contracts.
        offered={(r['data']['plane_operation'],r['data']['plane_source_path'])
                 for r in self.archives['shape_trials'] if 'plane_import' in r['data']}
        for row in self.archives['expression_imports']:
            d=row['data']
            if d['status']!='complete association':continue
            owner=d.get('expression_search_owner',d['expression_holders'][0])
            if owner in self.zero_active:continue
            for path in dict.fromkeys(d['expression_resources'][i] for i in (0,2,4)):
                p=self._existing(path)
                if p['family']!='paths' or path not in self.sheet_master_returns:continue
                for role in self.core_definition_roles:
                    if (role,path) in offered or role not in self.sheet_master_returns:continue
                    if self._operational_action(role,path) is None and not (role==self.roles.get('split') and len(p['data']['recipe'])>1):continue
                    opts=self._expression_compatible_shapes([role,path])
                    shape=next((q for q,n in opts if n>=2),None)
                    if shape is None:continue
                    slots=self._existing(shape)['data']['shape_slots'];seq=[role,path]+[None]*(len(slots)-2)
                    if ('shape_trials',canonical([shape,seq])) in self.keys:continue
                    for slot,src in zip(slots,seq):
                        if src is not None:self.recall_resource(slot,src)
                    trial=self._shape_candidate(shape,seq,plane_import=row['gid'],plane_source_path=path,
                        plane_operation=role,plane_search_owner=owner,plane_definition=self.core_definition_roles[role],
                        plane_origin_trial=d['expression_trial'],symbolic_needed_capacity=2)
                    # Exact known reductions and live primitive requests use
                    # the existing nested witness machinery and live queue.
                    item=(shape,trial,tuple(seq),None,0,2,role,(path,));k=canonical([role,[path]])
                    waiting=self.nested_waiting.setdefault(k,[])
                    if item not in waiting:waiting.append(item)
                    for w,outputs in tuple(self.shape_known_all.get(k,())):self._nested_match(item,w,outputs)
                    self._workspace_offer(shape,trial,tuple(seq),None,0,2,role,[path])
                    b=self._associate(owner,trial,association_family='shape_trials',shape_record=shape)
                    self._return_zero(owner,b,trial,[],'four-plane expression workspace participation');self._release_zero(owner)
                    return trial

    def _shape_compose(self):
        super()._shape_compose()
        if self.four_plane_workspace_enabled:self._four_plane_offer()

    def four_plane_view(self):
        result=[]
        for r in self.archives['shape_trials']:
            d=r['data']
            if 'plane_import' not in d:continue
            p=self._existing(d['plane_source_path'])['data'];role=self._existing(d['plane_operation'])['data']['name']
            uses=[x['gid'] for x in self.archives['operational_primitive_uses'] if x['data']['operation_trial']==r['gid']]
            splits=[x['gid'] for x in self.archives['recursive_splitter_uses'] if x['data']['split_trial']==r['gid']]
            reductions=[x['gid'] for x in self.archives['nested_reuses'] if x['data']['nested_trial']==r['gid']]
            result.append({'trial':r['gid'],'import':d['plane_import'],'owner':d['plane_search_owner'],
                'path':d['plane_source_path'],'recipe':p['recipe'],'orientation':p['state'][0],'role':role,
                'primitive_uses':uses,'split_uses':splits,'reductions':reductions})
        return result

_stage69_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['four-plane-workspace']:
        print(json.dumps(e.four_plane_view(),indent=2));return
    _stage69_debug(e,parts)
    if not parts or parts==['help']:print('debug four-plane-workspace')

EMERGENCE_RULES += '107. Stage 70: completed witnessed expression imports expose actual path occurrences to existing I/S and literal splitter definitions across all orientations, via compatible earned workspace and original search-owner association. Exact indexed reductions and live requests retain original witnesses. One additional offer on the existing composition pass; no supplied complex formula or new scheduler.\n'

# Stage 71: replace the Stage 70 core-only admission branch for new work.
# Historical activation and implementation remain for deterministic replay.
Stage70Engine=Engine
_stage70_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage71_earned_function_reuse_archive.json')
UI_VERSION='EIE Foundation v0.6-stage71 (Fix 19 prerequisite: automatic earned-function reuse)'
REF_FIELDS.update(('emerged_function_witness',))

def validate_event(command,args):
    if command=='emerged-function-reuse-enable':
        if args:raise ValueError('Use emerged-function-reuse-enable')
    else:_stage70_validate(command,args)

class Engine(Stage70Engine):
    def __init__(self,*args,**kwargs):
        self.emerged_function_reuse_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='emerged-function-reuse-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.four_plane_workspace_enabled or self.emerged_function_reuse_enabled:
            raise ValueError('Requires unupgraded Stage 70')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.emerged_function_reuse_enabled=True

    def _four_plane_offer(self):
        if not self.emerged_function_reuse_enabled:return super()._four_plane_offer()
        if self.master_identity in self.zero_active:return
        # Existing indexed witness is the executable contract. No named role
        # whitelist, separate registry, generated operands or supplied formula.
        # Previously applied witnesses already entered the existing workspace.
        used={r['data']['relation_witness'] for r in self.archives['shape_applications']}
        for witness,(role,inputs,outputs) in self._earned_function_candidates():
            if witness in used or not inputs or not outputs:continue
            if role not in self.operational_roles:continue
            sources=[role,*inputs]
            if any(q not in self.sheet_master_returns for q in [witness,*sources,*outputs]):continue
            # Existing slot compatibility and coordinate readiness are binding.
            # Unavailable witnesses remain in master and are revisited next pass.
            shape=next((q for q,n in self._expression_compatible_shapes(sources) if n>=len(sources)),None)
            if shape is None:continue
            slots=self._existing(shape)['data']['shape_slots']
            seq=sources+[None]*(len(slots)-len(sources))
            for slot,src in zip(slots,sources):self.recall_resource(slot,src)
            trial=self._shape_candidate(shape,seq,emerged_function_witness=witness,
                                        symbolic_needed_capacity=len(sources))
            # Use the original nested application protocol and exact recorded
            # outputs, including multi-output witnesses. A proof replay is not
            # a new rule for an unwitnessed input. Ordinary nested exploration
            # still calls existing live execution contracts for new inputs.
            item=(shape,trial,tuple(seq),None,0,len(sources),role,tuple(inputs))
            key=canonical([role,inputs]);waiting=self.nested_waiting.setdefault(key,[])
            if item not in waiting:waiting.append(item)
            self._nested_match(item,witness,outputs)
            return trial

    def _earned_function_candidates(self):
        return tuple(self.shape_by_witness.items())

    def emerged_function_view(self):
        # Read-only diagnostic: the authoritative knowledge stays in its
        # original witness, master and character sheets, not in this overview.
        applications={}
        for r in self.archives['shape_applications']:
            applications.setdefault(r['data']['relation_witness'],[]).append(r['gid'])
        return [{'witness':w,'role':r,'name':self._existing(r)['data']['name'],
                 'inputs':ins,'outputs':outs,'published':all(q in self.sheet_master_returns for q in [w,r,*ins,*outs]),
                 'applications':applications.get(w,[])} for w,(r,ins,outs) in self.shape_by_witness.items()]

_stage70_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['emerged-functions']:
        print(json.dumps(e.emerged_function_view(),indent=2));return
    _stage70_debug(e,parts)
    if not parts or parts==['help']:print('debug emerged-functions')

EMERGENCE_RULES += '108. Stage 71: replace core-only expression offer with automatic exact indexed-witness admission using existing master publication, earned slots and nested application; preserve historical behavior for replay. No general executable formula inferred from a witness. Existing live contracts and ordinary exploration remain.\n'

# Stage 72: exact proof reuse does not replace foundational live exploration.
Stage71Engine=Engine
_stage71_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage72_z0_restoration_archive.json')
UI_VERSION='EIE Foundation v0.6-stage72 (Z0 live exploration restoration)'

def validate_event(command,args):
    if command=='z0-restoration-enable':
        if args:raise ValueError('Use z0-restoration-enable')
    else:_stage71_validate(command,args)

class Engine(Stage71Engine):
    def __init__(self,*args,**kwargs):
        self.z0_restoration_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='z0-restoration-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.emerged_function_reuse_enabled or self.z0_restoration_enabled:
            raise ValueError('Requires unupgraded Stage 71')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.z0_restoration_enabled=True

    def _four_plane_offer(self):
        if not self.z0_restoration_enabled:return super()._four_plane_offer()
        # Keep both established routes, not a new evaluator or registry.
        live=Stage70Engine._four_plane_offer(self)
        exact=super()._four_plane_offer()
        return live if live is not None else exact

EMERGENCE_RULES += '109. Stage 72: restore the earlier live path workspace offer alongside generic exact-witness reuse on the existing composition pass. Historical activation and proof records retained. No new mathematical rule, counter, storage or scheduler.\n'

# Stage 73: early witnessed shortcuts and partial expressions. The existing
# witness index, association lifecycle and nested evaluator remain authority.
Stage72Engine=Engine
_stage72_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage73_mixed_order_archive.json')
UI_VERSION='EIE Foundation v0.6-stage73 (Fix 19 partial: witnessed mixed order)'
REF_FIELDS.update(('mixed_order_origin','mixed_order_witness','mixed_order_holders','shortcut_counter','shortcut_count_path','shortcut_repeated_path','shortcut_expanded_path','shortcut_operands','shortcut_earned_shape','shortcut_expanded_sources','shortcut_origin_trial'))

def validate_event(command,args):
    if command=='mixed-order-enable':
        if args:raise ValueError('Use mixed-order-enable')
    else:_stage72_validate(command,args)

class Engine(Stage72Engine):
    def __init__(self,*args,**kwargs):
        self.mixed_order_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='mixed-order-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.z0_restoration_enabled or self.mixed_order_enabled:raise ValueError('Requires unupgraded Stage 72')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.mixed_order_enabled=True

    def _shortcut_evidence(self,witness):
        # Already independently indexed repeated blocks, not a new formula.
        row=self._existing(witness);d=row['data'];info=self.shape_by_witness.get(witness)
        if row['family']!='relations' or info is None:return None
        role,ins,outs=info;blocks=d.get('blocks',[]);operands=d.get('operand_paths',[])
        if len(ins)!=2 or len(outs)!=1 or len(blocks)<2 or d.get('factor_paths')!=ins:return None
        if any(b!=blocks[0] for b in blocks) or operands!=[ins[0]]*len(blocks):return None
        if d.get('result_path')!=outs[0]:return None
        count=self._existing(ins[1])['data']['state'][1]
        counter=self.counters.get(count)
        # A witnessed count path can precede the formal master counter.
        # Neither the count path nor the shortcut grants additional capacity.
        operator=d.get('operator_record')
        if operator is None:return None
        add=self._existing(operator)['data'].get('role')
        if add not in self.operational_roles:return None
        expanded=[]
        for operand in operands:
            if expanded:expanded.append(add)
            expanded.append(operand)
        expanded.extend((witness,outs[0]))
        # Width is a display demand derived from witnessed operand occurrences,
        # not a capacity grant or mathematical counter. Preserve expanded path.
        return {'shortcut_counter':counter,'shortcut_count_path':ins[1],'shortcut_repeated_path':ins[0],
                'shortcut_expanded_path':outs[0],'shortcut_operands':list(operands),
                'shortcut_expanded_sources':expanded,'shortcut_expanded_needed':len(expanded),
                'shortcut_compact_needed':len(ins)+3}

    def _earned_function_candidates(self):
        rows=super()._earned_function_candidates()
        if not self.mixed_order_enabled:return rows
        # Prefer proven repeated-block witnesses in the existing offer, not a
        # second queue. Unused other witnesses retain their original order.
        return tuple(sorted(rows,key=lambda item:self._shortcut_evidence(item[0]) is None))

    def _shape_candidate(self,shape,sources,**progress):
        if self.mixed_order_enabled and 'emerged_function_witness' in progress:
            evidence=self._shortcut_evidence(progress['emerged_function_witness'])
            if evidence is not None:
                # Actual available capacity is measured before the association.
                width=evidence['shortcut_expanded_needed']
                expanded=any(n>=width for _,n in self._expression_compatible_shapes(evidence['shortcut_expanded_sources']))
                progress.update(evidence,shortcut_earned_shape=shape,
                                shortcut_expanded_capacity_available=expanded)
        return super()._shape_candidate(shape,sources,**progress)

    def _shape_compose(self):
        super()._shape_compose()
        if not self.mixed_order_enabled or self.master_identity in self.zero_active:return
        for row in self.archives['shape_trials']:
            d=row['data'];seq=d.get('shortcut_expanded_sources')
            if seq is None or d.get('shortcut_origin_trial') is not None:continue
            # The original proof remains available irrespective of expanded
            # capacity. Use existing earned shapes only. No new allocation.
            if any(r['data'].get('shortcut_origin_trial')==row['gid'] for r in self.archives['shape_trials']):continue
            shape=next((q for q,n in self._expression_compatible_shapes(seq) if n>=len(seq)),None)
            if shape is None:continue
            slots=self._existing(shape)['data']['shape_slots'];sources=seq+[None]*(len(slots)-len(seq))
            if ('shape_trials',canonical([shape,sources])) in self.keys:continue
            self._shape_candidate(shape,sources,parent_trial=row['gid'],shortcut_origin_trial=row['gid'],
                                  mixed_order_witness=d['emerged_function_witness'],symbolic_needed_capacity=len(seq))
            return

    def _mixed_order_fill(self,item,candidates=None):
        shape,trial,seq,parent=item
        if self.master_identity in self.zero_active:return None
        td=self._existing(trial)['data'];slots=self._existing(shape)['data']['shape_slots']
        # An intermediate reduction can have fewer positions than the original
        # holders; do not silently reassign those positions to different slots.
        if len(seq)!=len(slots) or parent is not None:return None
        if any(q in self.zero_active for q in slots):return None
        if shape in self.coordinate_contexts and shape not in self.coordinate_ready:return None
        known=[i for i,q in enumerate(seq) if q is not None]
        if not known or None not in seq:return None
        demand=td.get('symbolic_needed_capacity',known[-1]+1)
        if getattr(self,'mixed_shortcuts_enabled',False) and demand is None:demand=known[-1]+1
        limit=min(len(seq),demand)
        # No trailing spare capacity interpreted as unknown. Require a real
        # known operand, not just an arbitrary operation name.
        for witness,(role,inputs,outputs) in (self._earned_function_candidates() if candidates is None else candidates):
            if role not in self.operational_roles or not inputs or not outputs:continue
            if any(q not in self.sheet_master_returns for q in [witness,role,*inputs,*outputs]):continue
            for pos in range(len(inputs)+1):
                pattern=tuple(inputs[:pos])+ (role,) +tuple(inputs[pos:])
                for start in range(limit-len(pattern)+1):
                    stop=start+len(pattern);span=seq[start:stop]
                    if None not in span or not any(q is not None and j!=pos for j,q in enumerate(span)):continue
                    if any(q is not None and q!=p for q,p in zip(span,pattern)):continue
                    # A witnessed equation's relation/result positions are
                    # not interchangeable with unknown operation inputs.
                    if td.get('expression_witness') is not None and stop>3:continue
                    new=seq[:start]+pattern+seq[stop:]
                    if ('shape_trials',canonical([shape,list(new)])) in self.keys:continue
                    try:
                        for sl,q in zip(slots,new):
                            if q is not None:self._validate_binding(sl,q)
                    except ValueError:continue
                    filled=[slots[start+j] for j,q in enumerate(span) if q is None]
                    for sl,q in zip(slots[start:stop],pattern):self.recall_resource(sl,q)
                    t=self._shape_candidate(shape,list(new),parent_trial=trial,
                         mixed_order_origin=trial,mixed_order_witness=witness,mixed_order_holders=filled,
                         mixed_order_span=[start,stop],symbolic_needed_capacity=demand)
                    # Separate trial, not a proof of uniqueness or of the
                    # original unresolved expression. Use the exact evaluator.
                    match=(shape,t,new,None,start,stop,role,tuple(inputs))
                    self._nested_match(match,witness,outputs)
                    return t
        return None

    def _nested_tick(self):
        # Existing evaluator first: independent known spans on either side of
        # a gap already run. Then one exact compatible continuation of the
        # same queued original trial, retaining the original unknown state.
        item=self.nested_queue[0] if self.mixed_order_enabled and self.nested_queue else None
        result=super()._nested_tick()
        if item is not None and result:self._mixed_order_fill(item)
        return result

    def mixed_order_view(self):
        return {'shortcuts':[{'record':r['gid'],**r['data']} for r in self.archives['shape_trials'] if 'shortcut_counter' in r['data']],
                'fills':[{'record':r['gid'],**r['data']} for r in self.archives['shape_trials'] if 'mixed_order_origin' in r['data']],
                'expansions':[{'record':r['gid'],**r['data']} for r in self.archives['shape_trials'] if 'shortcut_origin_trial' in r['data']]}

_stage72_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['mixed-order']:
        print(json.dumps(e.mixed_order_view(),indent=2));return
    _stage72_debug(e,parts)
    if not parts or parts==['help']:print('debug mixed-order')

EMERGENCE_RULES += '110. Stage 73: prefer independently indexed repeated-block shortcuts in the existing admission route before full symbolic expansion. Exact witness-compatible partial trial associations may fill needed unknown positions, preserving original trial and alternatives; no inferred general law or grouping rewrite. Existing known-span exploration remains.\n'

# Stage 74 — Fix 19A: preserve reciprocal witnesses and reopen changed resources.
Stage73Engine=Engine
_stage73_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage74_reciprocal_upgrades_archive.json')
UI_VERSION='EIE Foundation v0.6-stage74 (Fix 19A: reciprocal knowledge upgrades)'
REF_FIELDS.update(('upgrade_previous_path','upgrade_previous_step'))

def validate_event(command,args):
    if command=='reciprocal-upgrades-enable':
        if args:raise ValueError('Use reciprocal-upgrades-enable')
    else:_stage73_validate(command,args)

class Engine(Stage73Engine):
    def __init__(self,*args,**kwargs):
        self.reciprocal_upgrades_enabled=False
        # Rebuildable character adjacency references, not copied knowledge.
        self.upgrade_edge_history={}
        self.upgrade_indexed=set()
        self.upgrade_published_pairs=set()
        self.upgrade_readers={}
        self.upgrade_pending={}
        self.upgrade_last={}
        self.upgrade_counter_links=set()
        self.upgrade_expansion_links=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='reciprocal-upgrades-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.mixed_order_enabled or self.reciprocal_upgrades_enabled:raise ValueError('Requires unupgraded Stage 73')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.reciprocal_upgrades_enabled=True
        # Original learning state survives activation; subscribe only actual
        # previously explored resources, not all possible associations.
        for slot,seen in sorted(self.birth_offered.items()):
            for source in sorted(seen):self.upgrade_readers.setdefault(source,set()).add(slot)
        self._upgrade_index()

    def _walk_edge(self,a,b,witness):
        # Keep the original traversal order and first witness; record all later
        # actual witness addresses on that same reciprocal edge. Replay rebuilds
        # historical edge histories too, without altering historical records.
        first=self.walk_edges.get((a,b)) if hasattr(self,'walk_edges') else None
        super()._walk_edge(a,b,witness)
        if a!=b and first is not None and witness!=first and type(witness) is int and 0<witness<=len(self.records):
            key=(min(a,b),max(a,b))
            self.upgrade_edge_history.setdefault(key,{})[witness]=None

    def _edge_witnesses(self,a,b):
        first=self.walk_edges.get((a,b))
        if first is None:return ()
        return (first,*self.upgrade_edge_history.get((min(a,b),max(a,b)),{}))

    def _upgrade_publish(self,source,witness):
        # Same original record on both sheets; no fabricated return or value.
        # Several shortcuts may reference the same late count path. Notify
        # each original resource/witness pair only once.
        pair=(source,witness)
        if pair in self.upgrade_published_pairs:return
        self.upgrade_published_pairs.add(pair)
        self._shape_source(source);self._shape_source(witness)
        self._walk_edge(source,witness,witness)
        self.sheet_local_returns.setdefault(source,{}).setdefault(witness,[])
        self.sheet_local_returns.setdefault(witness,{}).setdefault(source,[])
        self._provisional_notify(source)
        for slot in sorted(self.upgrade_readers.get(source,())):
            if slot!=source and slot!=witness:
                self.upgrade_pending.setdefault(slot,deque()).append((source,witness))
                self._walk_edge(slot,witness,witness)
                self.sheet_local_returns.setdefault(slot,{}).setdefault(witness,[])

    def _upgrade_index(self):
        # Only new indexed executable witnesses wake previous readers. A
        # binding/release/return on its own cannot create a feedback loop.
        for witness,(role,inputs,outputs) in tuple(self.shape_by_witness.items()):
            if witness in self.upgrade_indexed:continue
            participants=tuple(dict.fromkeys([role,*inputs,*outputs]))
            if not all(q in self.sheet_master_returns for q in (witness,*participants)):continue
            self.upgrade_indexed.add(witness)
            for source in participants:
                if source!=witness:self._upgrade_publish(source,witness)
        # Link actual late counter identity to the existing count path,
        # original proof and shortcut trial (no counter is created here).
        for row in self.archives['shape_trials']:
            d=row['data'];count_path=d.get('shortcut_count_path')
            if count_path is None:continue
            state=self._existing(count_path)['data']['state']
            counter=self.counters.get(state[1])
            if counter is None:continue
            key=(row['gid'],counter)
            if key in self.upgrade_counter_links:continue
            self.upgrade_counter_links.add(key)
            for source in dict.fromkeys((count_path,d['emerged_function_witness'],row['gid'])):
                self._upgrade_publish(source,counter)
                self._walk_edge(counter,source,row['gid'])
        # Existing identical expanded trials are usable proof references too.
        # Do not recreate or rewrite a trial to record its shortcut origin.
        for row in self.archives['shape_trials']:
            d=row['data'];seq=d.get('shortcut_expanded_sources')
            if seq is None:continue
            for shape,n in self._expression_compatible_shapes(seq):
                if n<len(seq):continue
                other=self.keys.get(('shape_trials',canonical([shape,seq+[None]*(n-len(seq))])))
                if other is None or other==row['gid']:continue
                key=(row['gid'],other)
                if key in self.upgrade_expansion_links:continue
                self.upgrade_expansion_links.add(key)
                self._upgrade_publish(row['gid'],other)
                break

    def _shape_index_arrivals(self):
        super()._shape_index_arrivals()
        if self.reciprocal_upgrades_enabled:self._upgrade_index()

    def _birth_next(self,slot):
        if not self.reciprocal_upgrades_enabled:return super()._birth_next(slot)
        pending=self.upgrade_pending.get(slot)
        # Bounded additional opportunity in the existing learning pass. Keep
        # ordinary scope cursors and recovery route; never restart from Z0.
        if pending and not self.operational_catchup and not self.upgrade_last.get(slot):
            source,witness=pending.popleft()
            self.upgrade_last[slot]=True
            return source,'knowledge-upgrade',slot,witness
        item=super()._birth_next(slot)
        self.upgrade_last[slot]=False
        if item is not None:self.upgrade_readers.setdefault(item[0],set()).add(slot)
        return item

    def _associate(self,slot,source,**details):
        if self.reciprocal_upgrades_enabled and details.get('birth_scope')=='knowledge-upgrade':
            c=self.spring_continuations.get(slot)
            if c is not None:
                details['upgrade_previous_path']=c['path']
                details['upgrade_previous_step']=c['previous']
        return super()._associate(slot,source,**details)

    def recall_resource(self,owner,source):
        view=super().recall_resource(owner,source)
        if self.reciprocal_upgrades_enabled:view['relationship_witnesses']=self._edge_witnesses(owner,source)
        return view

    def recall_character(self,owner):
        view=super().recall_character(owner)
        if self.reciprocal_upgrades_enabled:
            view['reciprocal_witnesses']={q:self._edge_witnesses(owner,q) for q in view.get('reciprocal_links',{})}
        return view

    def reciprocal_upgrade_view(self):
        resumed=[r['gid'] for r in self.archives['zero_bindings'] if r['data'].get('birth_scope')=='knowledge-upgrade']
        return {'multi_witness_edges':len(self.upgrade_edge_history),'additional_witness_refs':sum(map(len,self.upgrade_edge_history.values())),
                'published_operational_witnesses':len(self.upgrade_indexed),'resumed_bindings':resumed,
                'pending':sum(map(len,self.upgrade_pending.values())),
                'counter_links':sorted(self.upgrade_counter_links),'expansion_links':sorted(self.upgrade_expansion_links)}

_stage73_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['reciprocal-upgrades']:
        print(json.dumps(e.reciprocal_upgrade_view(),indent=2));return
    _stage73_debug(e,parts)
    if not parts or parts==['help']:print('debug reciprocal-upgrades')

EMERGENCE_RULES += '111. Stage 74: preserve subsequent reciprocal edge witnesses and publish original indexed operational proofs to their participants. Existing learning owners may revisit previously explored resources on new evidence, alternating with the original scope rotation and preserving last working spring. Late counter and existing expanded trial references connect to original shortcut. No new mathematical law or counter.\n'

# Stage 75: reconnect partial trial dependencies and reusable shortcut roles.
Stage74Engine=Engine
_stage74_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage75_mixed_shortcuts_archive.json')
UI_VERSION='EIE Foundation v0.6-stage75 (Fixes 19B/19C: mixed-order continuation and shortcut roles)'
REF_FIELDS.update(('mixed_order_upgrade','shortcut_reuse_origin','shortcut_role_witness','shortcut_original_application'))

def validate_event(command,args):
    if command=='mixed-shortcuts-enable':
        if args:raise ValueError('Use mixed-shortcuts-enable')
    else:_stage74_validate(command,args)

class Engine(Stage74Engine):
    def __init__(self,*args,**kwargs):
        self.mixed_shortcuts_enabled=False
        # Rebuildable references to original partial trials, not a new scheduler.
        self.partial_readers={};self.partial_upgrade_seen=set();self.partial_upgrade_waiting={}
        self.shortcut_linked=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='mixed-shortcuts-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.reciprocal_upgrades_enabled or self.mixed_shortcuts_enabled:raise ValueError('Requires unupgraded Stage 74')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.mixed_shortcuts_enabled=True
        for row in tuple(self.archives['shape_trials']):self._partial_watch(row['gid'])
        self._shortcut_links()

    def _partial_watch(self,trial):
        d=self._existing(trial)['data'];seq=d['shape_sources'];known=[i for i,q in enumerate(seq) if q is not None]
        if not known:return
        limit=min(len(seq),d.get('symbolic_needed_capacity') or known[-1]+1)
        if None not in seq[:limit]:return
        for q in dict.fromkeys(seq[:limit]):
            if q is not None:self.partial_readers.setdefault(q,{})[trial]=None

    def _partial_matches(self,trial,witness):
        d=self._existing(trial)['data'];seq=d['shape_sources'];known=[i for i,q in enumerate(seq) if q is not None]
        info=self.shape_by_witness.get(witness)
        if not known or info is None:return False
        role,inputs,outputs=info
        if role not in self.operational_roles or not inputs or not outputs:return False
        limit=min(len(seq),d.get('symbolic_needed_capacity') or known[-1]+1)
        for pos in range(len(inputs)+1):
            pattern=tuple(inputs[:pos])+(role,)+tuple(inputs[pos:])
            for start in range(limit-len(pattern)+1):
                stop=start+len(pattern);span=seq[start:stop]
                if d.get('expression_witness') is not None and stop>3:continue
                if None in span and any(q is not None and j!=pos for j,q in enumerate(span)) and all(q is None or q==p for q,p in zip(span,pattern)):
                    return True
        return False

    def _partial_requeue(self,trial):
        d=self._existing(trial)['data'];seq=tuple(d['shape_sources']);item=(d['shape_record'],trial,seq,None)
        # Existing evaluator queue, same holder IDs, same original trial.
        if item not in self.nested_queue:
            self.nested_seen.discard((trial,seq));self._nested_enqueue(item[0],trial,seq)

    def _upgrade_publish(self,source,witness):
        super()._upgrade_publish(source,witness)
        if not self.mixed_shortcuts_enabled or witness not in self.shape_by_witness:return
        for trial in tuple(self.partial_readers.get(source,{})):
            pair=(trial,witness)
            if witness<=trial or pair in self.partial_upgrade_seen:continue
            if not self._partial_matches(trial,witness):continue
            self.partial_upgrade_seen.add(pair)
            self.partial_upgrade_waiting.setdefault(trial,{})[witness]=None
            self._partial_requeue(trial)
            self._walk_edge(trial,witness,witness)
            self.sheet_local_returns.setdefault(trial,{}).setdefault(witness,[])

    def _shape_candidate(self,shape,sources,**progress):
        if self.mixed_shortcuts_enabled and 'mixed_order_origin' in progress:
            origin=progress['mixed_order_origin'];w=progress['mixed_order_witness']
            if w in self.partial_upgrade_waiting.get(origin,{}):progress['mixed_order_upgrade']=w
        trial=super()._shape_candidate(shape,sources,**progress)
        if self.mixed_shortcuts_enabled:self._partial_watch(trial)
        return trial

    def _mixed_order_fill(self,item,candidates=None):
        if not self.mixed_shortcuts_enabled:return super()._mixed_order_fill(item,candidates)
        shape,trial,seq,parent=item
        pending=self.partial_upgrade_waiting.get(trial,{})
        if parent is None and pending:
            slots=self._existing(shape)['data']['shape_slots']
            if self.master_identity in self.zero_active or any(q in self.zero_active for q in slots) or (shape in self.coordinate_contexts and shape not in self.coordinate_ready):
                self._partial_requeue(trial);return None
            witness=next(iter(pending))
            t=super()._mixed_order_fill(item,((witness,self.shape_by_witness[witness]),))
            pending.pop(witness,None)
            if pending:self._partial_requeue(trial)
            if t is not None:return t
        return super()._mixed_order_fill(item,candidates)

    def _shortcut_links(self):
        # A proven shortcut is another capability of the already earned role,
        # not a separate arithmetic rule. Bindings and application are original
        # witnesses; publish references to participating holders and role.
        for row in self.archives['shape_trials']:
            d=row['data'];w=d.get('emerged_function_witness')
            if 'shortcut_count_path' not in d or row['gid'] in self.shortcut_linked:continue
            app=self.keys.get(('shape_applications',canonical([d['shape_record'],row['gid'],w])))
            if app is None:continue
            role,ins,outs=self.shape_by_witness[w]
            ad=self._existing(app)['data']
            if ad['applied_role']!=role or ad['application_inputs']!=ins or ad['application_outputs']!=outs:continue
            self.shortcut_linked.add(row['gid'])
            for q in dict.fromkeys([role,w,*ins,*outs,*d['shape_slots'][:len(ins)+1]]):
                self._upgrade_publish(q,app)
                self._walk_edge(q,row['gid'],app)
                self.sheet_local_returns.setdefault(q,{}).setdefault(row['gid'],[])
            self._upgrade_publish(row['gid'],app)

    def _reuse_shortcut_offer(self):
        # The same exact proven role may be used in a distinct earned slot
        # configuration, even if its full expansion is unavailable. Keep
        # operand order; changing the role position is only notation here.
        if not self.mixed_shortcuts_enabled or self.master_identity in self.zero_active:return None
        for row in self.archives['shape_trials']:
            d=row['data'];w=d.get('emerged_function_witness')
            if row['gid'] not in self.shortcut_linked or 'shortcut_reuse_origin' in d:continue
            if any(t['data'].get('shortcut_reuse_origin')==row['gid'] for t in self.archives['shape_trials']):continue
            role,ins,outs=self.shape_by_witness[w]
            app=self.keys['shape_applications',canonical([d['shape_record'],row['gid'],w])]
            for pos in range(len(ins)+1):
                sources=ins[:pos]+[role]+ins[pos:]
                for shape,n in self._expression_compatible_shapes(sources):
                    if n<len(sources):continue
                    seq=sources+[None]*(n-len(sources))
                    if ('shape_trials',canonical([shape,seq])) in self.keys:continue
                    for slot,src in zip(self._existing(shape)['data']['shape_slots'],sources):self.recall_resource(slot,src)
                    trial=self._shape_candidate(shape,seq,emerged_function_witness=w,
                        shortcut_reuse_origin=row['gid'],shortcut_role_witness=role,
                        shortcut_original_application=app,symbolic_needed_capacity=len(sources))
                    self._nested_match((shape,trial,tuple(seq),None,0,len(sources),role,tuple(ins)),w,outs)
                    self._shortcut_links()
                    return trial

    def _shape_compose(self):
        super()._shape_compose()
        if self.mixed_shortcuts_enabled:
            self._shortcut_links()
            # Use a compatible outstanding shortcut in the existing composition
            # pass, without taking away live or generic admission opportunities.
            self._reuse_shortcut_offer()

    def mixed_shortcuts_view(self):
        return {'watched_partial_trials':len(set(t for rows in self.partial_readers.values() for t in rows)),
                'upgrade_opportunities':len(self.partial_upgrade_seen),
                'pending_upgrades':sum(map(len,self.partial_upgrade_waiting.values())),
                'upgrade_fills':[r['gid'] for r in self.archives['shape_trials'] if 'mixed_order_upgrade' in r['data']],
                'linked_shortcuts':sorted(self.shortcut_linked),
                'shortcut_reuses':[r['gid'] for r in self.archives['shape_trials'] if 'shortcut_reuse_origin' in r['data']]}

_stage74_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['mixed-shortcuts']:
        print(json.dumps(e.mixed_shortcuts_view(),indent=2));return
    _stage74_debug(e,parts)
    if not parts or parts==['help']:print('debug mixed-shortcuts')

EMERGENCE_RULES += '112. Stage 75: exact new indexed witnesses reopen compatible original unknown positions via the existing nested queue; preserve holder and proof identities. Proven repeated-block shortcuts connect actual applications to original role and holder sheets and may re-enter a distinct earned configuration even when expanded placement is unavailable. No supplied arithmetic or general grouping law.\n'

# Stage 76 — connect pending literal merger to existing live component I/S.
# The host selects one missing transition from an original operand proof.
# No numeric product or sum is calculated here. Existing primitive workspace
# execution, ordered join verification and merger return remain authoritative.
Stage75Engine=Engine
_stage75_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage76_component_composition_archive.json')
UI_VERSION='EIE Foundation v0.6-stage76 (Fix 19D partial: earned component composition)'
REF_FIELDS.update(('component_parent_trial','component_sources','component_source_path','component_source_execution','component_anchor','component_trials','component_merge_witness'))

def validate_event(command,args):
    if command=='component-composition-enable':
        if args:raise ValueError('Use component-composition-enable')
    else:_stage75_validate(command,args)

class Engine(Stage75Engine):
    def __init__(self,*args,**kwargs):
        self.component_composition_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='component-composition-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.mixed_shortcuts_enabled or self.component_composition_enabled:raise ValueError('Requires unupgraded Stage 75')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.component_composition_enabled=True

    def _workspace_live(self):
        if not self.component_composition_enabled or self.operational_catchup or not self.live_waiting:
            return super()._workspace_live()
        shape,trial,role,tag,witness,route=self.live_waiting[0]
        # Only existing actual merger requests, never an invented product or
        # guessed algebraic rewrite. Preserve input order and orientation.
        if isinstance(tag,tuple) and len(tag)==2 and tag[0]=='recursive-merge' and role==self.roles.get('merge') and self.master_identity not in self.zero_active:
            sources=tag[1];paths=tuple(self._split_path(q) for q in sources)
            if all(q is not None for q in paths):
                prefix='';missing=None
                for path in paths:
                    recipe=self._existing(path)['data']['recipe'];relative=''
                    for action in recipe:
                        relative+=action
                        if prefix+action not in self.paths:
                            original=self.paths[relative];info=self._shared_transition(original)
                            if info is not None and info[0]==action and prefix in self.paths:
                                missing=(self.paths[prefix],original,info[2],action)
                            break
                        prefix+=action
                    if missing is not None:break
                if missing is not None:
                    anchor,original,execution,action=missing
                    op=self.roles[action]
                    # Reuse free earned splitter placements for the component
                    # without modifying the original parent or issuing tokens.
                    options=[(q,n) for q,n in self._expression_compatible_shapes([op,anchor]) if n>=2]
                    options.sort(key=lambda item:(item[0]==shape,item[1]!=2,item[1],item[0]))
                    if options and (op,anchor) not in self.live_wait_seen and (op,anchor) not in self.live_done:
                        child,n=options[0];seq=[op,anchor]+[None]*(n-2)
                        key=canonical([child,seq]);t=self.keys.get(('shape_trials',key))
                        if t is None:
                            t=self._shape_candidate(child,seq,component_parent_trial=trial,
                                component_sources=list(sources),component_source_path=original,
                                component_source_execution=execution,component_anchor=anchor,
                                symbolic_needed_capacity=2)
                        self._workspace_offer(child,t,tuple(seq),None,0,2,op,[anchor],route)
                        # Original witnesses are accessible from both parent and
                        # child sheets. The existing executor will do the work.
                        for q in dict.fromkeys((trial,t,original,execution,*sources)):
                            self._walk_edge(t,q,t)
                        self.sheet_local_returns.setdefault(trial,{}).setdefault(t,[])
                # A locally reached path may not have passed the ordinary
                # arrival observer yet. Use the existing arrival processing
                # before the inherited merger checks its literal join.
                if missing is None and prefix in self.paths:
                    self._drain_arrivals()
        # Existing live queue rotates the incomplete join and executes later
        # child requests in its normal order. Backlog-only mode is untouched.
        return super()._workspace_live()

    def emit(self,family,key,data):
        if self.component_composition_enabled and family=='recursive_merger_uses' and (family,key) not in self.keys:
            children=[r['gid'] for r in self.archives['shape_trials'] if r['data'].get('component_parent_trial')==data.get('merge_parent') and r['data'].get('component_sources')==data.get('merge_sources')]
            if children:data={**data,'component_trials':children}
        return super().emit(family,key,data)

    def _execute_recursive_merge(self,sources,paths,path,capacity,trial,role,witness):
        g=super()._execute_recursive_merge(sources,paths,path,capacity,trial,role,witness)
        if self.component_composition_enabled:
            for t in self._existing(g)['data'].get('component_trials',[]):
                self._upgrade_publish(t,g)
                self._walk_edge(trial,t,g)
            # A literal join is not automatically addition: root-relative
            # operands must actually end at the original orientation. Require
            # a mixed placement and an actual component-executed join here.
            pd=[self._existing(q)['data'] for q in paths]
            if (self._existing(g)['data'].get('component_trials') and len(paths)==2
                and all(d['state'][0]==ROOT[0] for d in pd)
                and any((d['state'][1] or d['state'][3]) and (d['state'][2] or d['state'][4]) for d in pd)
                and self.roles.get('add') in self.operational_roles):
                operator=self.operator('+','add')
                recipe=self._existing(path)['data']['recipe']
                a=self.record_relation('addition',[*paths,path],list(paths),path,
                    operator_record=operator,expanded_recipe=recipe,component_merge_witness=g,
                    method='witnessed orientation-preserving component join')
                self._upgrade_publish(g,a)
                # Same recognition principle as observed ray repetition:
                # identical witnessed blocks, count path, actual merged whole.
                # No product result is computed or injected.
                if paths[0]==paths[1] and self.roles.get('multiply') in self.operational_roles:
                    count=self.paths.get(''.join('S' for _ in paths))
                    if count is not None:
                        w=self.record_relation('repeat',['component',list(paths),path],list(paths),path,
                            expanded_recipe=recipe,blocks=[d['recipe'] for d in pd],
                            operator_record=operator,factor_paths=[paths[0],count],component_merge_witness=g)
                        self._upgrade_publish(g,w)
        return g

    def _shape_index_witness(self,r):
        d=r['data'];g=r['gid']
        if (self.component_composition_enabled and r['family']=='relations' and d.get('kind')=='repeat'
            and d.get('component_merge_witness') is not None):
            # The old ray-only repeat gate cannot accept an I/S component
            # recipe. Validate original merged evidence instead of supplying
            # arithmetic. Preserve the original exact witnessed role index.
            if g in self.shape_by_witness:return
            merge=self._existing(d['component_merge_witness']);md=merge['data'];ins=d['factor_paths'];block,count=ins
            bp=self._existing(block)['data'];cp=self._existing(count)['data'];target=self._existing(d['result_path'])['data']
            parts=d['operand_paths'];blocks=d['blocks'];role=self.roles.get('multiply')
            if (merge['family']!='recursive_merger_uses' or md['merge_paths']!=parts or md['merge_path']!=d['result_path']
                or not md.get('component_trials') or role not in self.operational_roles or not blocks
                or parts!=[block for _ in blocks] or blocks!=[bp['recipe'] for _ in blocks]
                or bp['state'][0]!=ROOT[0] or target['state'][0]!=ROOT[0]
                or cp['recipe']!=''.join('S' for _ in blocks) or target['recipe']!=''.join(blocks)):
                raise ValueError('Component repetition lacks original ordered proof')
            self._part_index(g,role,ins,[d['result_path']],False)
            return
        return super()._shape_index_witness(r)

    def component_composition_view(self):
        children=[r for r in self.archives['shape_trials'] if 'component_parent_trial' in r['data']]
        uses=[r['gid'] for r in self.archives['operational_primitive_uses'] if r['data']['operation_trial'] in {q['gid'] for q in children}]
        joins=[r['gid'] for r in self.archives['recursive_merger_uses'] if r['data'].get('component_trials')]
        return {'component_trials':[r['gid'] for r in children],'executed_component_uses':uses,'completed_component_merges':joins,'component_relations':[r['gid'] for r in self.archives['relations'] if r['data'].get('component_merge_witness') is not None]}

_stage75_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['component-composition']:
        print(json.dumps(e.component_composition_view(),indent=2));return
    _stage75_debug(e,parts)
    if not parts or parts==['help']:print('debug component-composition')

EMERGENCE_RULES += '113. Stage 76: an actual pending ordered path merger can use an existing free earned component workspace to request the next missing transition from a witnessed source operand. Original I/S execution and merger validation perform the construction. Preserve parent and child references, ordered operands and final orientation. Supplied admission infrastructure, not a supplied complex product or generalized algebraic law.\n'

# Stage 77: one mathematical construction may serve several original workspaces.
# Preserve exact ordered operands and path identities, including orientation.
Stage76Engine=Engine
_stage76_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage77_shared_merger_archive.json')
UI_VERSION='EIE Foundation v0.6-stage77 (Fix 19D: shared ordered merger continuation)'

def validate_event(command,args):
    if command=='shared-merger-enable':
        if args:raise ValueError('Use shared-merger-enable')
    else:_stage76_validate(command,args)

class Engine(Stage76Engine):
    def __init__(self,*args,**kwargs):
        self.shared_merger_enabled=False
        self.merge_readers={}
        self.merge_delivered=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='shared-merger-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.component_composition_enabled or self.shared_merger_enabled:raise ValueError('Requires unupgraded Stage 76')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.shared_merger_enabled=True
        # Reconnect historical actual path trials and still queued requests.
        for row in tuple(self.archives['shape_trials']):
            d=row['data'];parts=d['shape_sources']
            if len(parts)>1 and all(q is not None and self._existing(q)['family']=='paths' for q in parts):
                self._merge_reader(d['shape_record'],row['gid'],self.roles.get('merge'),parts)
        for shape,trial,role,tag,witness,route in tuple(self.live_waiting):
            if isinstance(tag,tuple) and len(tag)==2 and tag[0]=='recursive-merge':
                self._merge_reader(shape,trial,role,tag[1])
        self._deliver_mergers()

    def _merge_reader(self,shape,trial,role,inputs):
        if role is None or role!=self.roles.get('merge') or len(inputs)<2 or any(q is None for q in inputs):return None
        if any(self._split_path(q) is None for q in inputs):return None
        shape=self._existing(trial)['data']['shape_record'] # original owner, not borrowed execution capacity
        key=canonical([role,list(inputs)])
        self.merge_readers.setdefault(key,{})[(shape,trial)]=None
        return key

    def _merger_offer(self,shape,trial,role,inputs,route=None):
        if self.shared_merger_enabled:self._merge_reader(shape,trial,role,inputs)
        return super()._merger_offer(shape,trial,role,inputs,route)

    def _deliver_mergers(self):
        if not self.shared_merger_enabled or self.master_identity in self.zero_active:return
        for key,readers in tuple(self.merge_readers.items()):
            g=self.keys.get(('recursive_merger_uses',key))
            if g is None:continue
            d=self._existing(g)['data'];role=d['merge_role'];ins=d['merge_sources'];out=d['merge_path']
            if canonical([role,ins])!=key or self.shape_by_witness.get(g)!=(role,ins,[out]):continue
            for shape,trial in tuple(readers):
                if (trial,g) in self.merge_delivered:continue
                # Same exact proof, separate original owner application.
                # No reassignment of live slots and no duplicate proof path.
                self.merge_delivered.add((trial,g))
                self._shape_return_witness(shape,trial,role,ins,g,[out])
                app=self.keys['shape_applications',canonical([shape,trial,g])]
                for q in dict.fromkeys([trial,shape,role,*ins,out,*self._existing(shape)['data']['shape_slots']]):
                    self._upgrade_publish(q,g)
                    self._walk_edge(q,app,app)
                # The existing nested subscriptions retain their own parent,
                # ordered spans and remaining operands; do not flatten them.

    def _shape_index_arrivals(self):
        super()._shape_index_arrivals()
        self._deliver_mergers()

    def shared_merger_view(self):
        return {'ordered_requests':len(self.merge_readers),
                'requesting_workspaces':sum(map(len,self.merge_readers.values())),
                'delivered':sorted(self.merge_delivered),
                'pending':sum((t,g) not in self.merge_delivered for k,rs in self.merge_readers.items() for _,t in rs for g in [self.keys.get(('recursive_merger_uses',k))]),
                'shared_completed_keys':sum(len(rs)>1 and ('recursive_merger_uses',k) in self.keys for k,rs in self.merge_readers.items())}

_stage76_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['shared-merger']:
        print(json.dumps(e.shared_merger_view(),indent=2));return
    _stage76_debug(e,parts)
    if not parts or parts==['help']:print('debug shared-merger')

EMERGENCE_RULES += '114. Stage 77: identical ordered merger requests share original proofs but retain separate requesting Wabbit workspaces and exact applications. No endpoint-only equivalence, supplied arithmetic law or replacement scheduler.\n'

# Stage 78: reuse original I-cycle proof prefixes as operational turn roles.
# The primitive kernel and original ordered master sequence remain unchanged.
Stage77Engine=Engine
_stage77_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage78_directional_shortcuts_archive.json')
UI_VERSION='EIE Foundation v0.6-stage78 (Fix 19D: witnessed directional shortcuts)'
REF_FIELDS.update(('turn_cycle','turn_prefix','turn_source','turn_anchor','turn_path','turn_execution_chain','turn_origin_chain','turn_trial','turn_owner','turn_role'))

def validate_event(command,args):
    if command=='directional-shortcuts-enable':
        if args:raise ValueError('Use directional-shortcuts-enable')
    else:_stage77_validate(command,args)

class Engine(Stage77Engine):
    def __init__(self,*args,**kwargs):
        self.directional_shortcuts_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='directional-shortcuts-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.shared_merger_enabled or self.directional_shortcuts_enabled:raise ValueError('Requires unupgraded Stage 77')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.directional_shortcuts_enabled=True
        self._earn_directional_prefixes()

    def _turn_cycle(self):
        role=self.roles.get('full_turn')
        if role is None:return None
        path=self._existing(role)['data']['evidence'];d=self._existing(path)['data']
        recipe=d['recipe']
        if not recipe or set(recipe)!={'I'} or tuple(d['state'])!=ROOT:return None
        chain=[];cursor=path;seen={tuple(d['state'])}
        while cursor!=self.paths['']:
            info=self._shared_transition(cursor)
            if info is None or info[0]!='I' or info[3][1:]!=info[4][1:]:return None
            if info[1]!=self.paths[''] and info[3] in seen:return None
            seen.add(info[3]);chain.append(info[2]);cursor=info[1]
        return path,recipe,list(reversed(chain))

    def _earn_directional_prefixes(self):
        cycle=self._turn_cycle()
        if cycle is None:return
        whole,recipe,chain=cycle
        # Discover proper composite prefixes of the witnessed closed cycle.
        # hI/rI are human-readable labels only, not extra primitive kernels.
        for end in range(2,len(recipe)):
            prefix=recipe[:end];path=self.paths.get(prefix)
            if path is None:continue
            name='hI' if prefix+prefix==recipe else ('rI' if prefix+recipe[0]==recipe else 'turn:'+prefix)
            self.role(name,path,'Witnessed proper directional prefix of the original closed I cycle')
            role=self.roles[name]
            for q in (whole,path,*chain[:end]):self._upgrade_publish(role,q)
        # Full turn retains its original earned identity and evidence.

    def _turn_contract(self,role):
        if not self.directional_shortcuts_enabled or role not in self.operational_roles:return None
        row=self._existing(role);d=row['data'];cycle=self._turn_cycle()
        if row['family']!='roles' or cycle is None:return None
        whole,recipe,chain=cycle
        if role!=self.roles.get('full_turn') and d.get('recognition_rule')!='Witnessed proper directional prefix of the original closed I cycle':return None
        p=self._existing(d['evidence'])
        if p['family']!='paths':return None
        prefix=p['data']['recipe']
        if len(prefix)<2 or not recipe.startswith(prefix) or self.paths.get(prefix)!=p['gid']:return None
        return whole,p['gid'],prefix,chain[:len(prefix)]

    def _workspace_offer(self,shape,trial,seq,parent,start,stop,role,inputs,route=None):
        contract=self._turn_contract(role)
        if contract is not None and len(inputs)==1:
            source=inputs[0];anchor=self._split_path(source)
            if anchor is not None:
                # Existing nested reader list delivers the proof to each trial,
                # even when another Wabbit already requested the same action.
                k=canonical([role,[source]]);item=(shape,trial,tuple(seq),parent,start,stop,role,(source,))
                waiting=self.nested_waiting.setdefault(k,[])
                if item not in waiting:waiting.append(item)
                for w,outs in tuple(self.shape_known_all.get(k,())):self._nested_match(item,w,outs)
                key=(role,source)
                if not self.shape_known_all.get(k) and key not in self.live_done and key not in self.live_wait_seen:
                    self.live_wait_seen.add(key)
                    self.live_waiting.append((shape,trial,role,('earned-turn',source),contract[1],route))
                return
        return super()._workspace_offer(shape,trial,seq,parent,start,stop,role,inputs,route)

    def _workspace_live(self):
        if not self.directional_shortcuts_enabled or not self.live_waiting:return super()._workspace_live()
        shape,trial,role,tag,witness,route=self.live_waiting[0]
        if not (isinstance(tag,tuple) and len(tag)==2 and tag[0]=='earned-turn'):return super()._workspace_live()
        self.live_waiting.popleft();source=tag[1];key=(role,source)
        if key in self.live_done:return
        contract=self._turn_contract(role);anchor=self._split_path(source)
        if contract is None or anchor is None or witness!=contract[1]:raise ValueError('Original earned turn proof required')
        whole,prefix,actions,origin=contract
        if self.shape_known_all.get(canonical([role,[source]])):
            self.live_done.add(key);return
        slots=self._existing(shape)['data']['shape_slots']
        free=next((q for q in slots if q not in self.zero_active),None)
        recipe=self._existing(anchor)['data']['recipe']
        if (free is None or self.master_identity in self.zero_active or
            (shape in self.coordinate_contexts and shape not in self.coordinate_ready) or
            (self.operational_catchup and recipe+actions not in self.paths)):
            self.live_waiting.append((shape,trial,role,tag,witness,route));return
        for q in (role,source,anchor,prefix,whole,*origin):self.recall_resource(free,q)
        w=self.emit('archive_workspaces',canonical(['earned-turn',role,source]),{
            'workspace_role':role,'workspace_pattern':prefix,'workspace_evidence':[whole,prefix,*origin],
            'workspace_capacity':shape,'workspace_slots':slots,'workspace_trial':trial,'workspace_input':[source],
            'workspace_route':route,'master_identity':self.master_identity,'kind':'witnessed directional shortcut invocation'})
        b=self._associate(free,source,association_family=self._existing(source)['family'],shape_record=shape,workspace_record=w)
        # Execute the earned original recipe through the existing I/S walker.
        # One symbolic operation slot, not a new one-step reverse-turn kernel.
        path,state=self.walk(recipe+actions);cursor=path;executions=[]
        for action in reversed(actions):
            info=self._shared_transition(cursor)
            if info is None or info[0]!=action:raise ValueError('Turn expansion ancestry mismatch')
            executions.append(info[2]);cursor=info[1]
        executions.reverse()
        if cursor!=anchor or tuple(state[1:])!=tuple(self._existing(anchor)['data']['state'][1:]):raise ValueError('Turn cannot move a coordinate')
        ret=self._return_zero(free,b,path,[path],'earned directional workspace return',workspace_record=w)
        rel=self._release_zero(free)
        effects=[b,*executions,ret,rel]
        mirror=self.emit('workspace_mirrors',str(w),{'workspace_record':w,'workspace_slots':[free],
            'workspace_before':[],'workspace_after':[],'workspace_actions':effects,'workspace_evidence':[whole,prefix,*origin],
            'workspace_input':[source],'workspace_outputs':[path],'master_identity':self.master_identity,
            'kind':'actual expanded directional execution and release'})
        x=self.emit('workspace_executions',str(w),{'workspace_record':w,'workspace_role':role,'workspace_pattern':prefix,
            'workspace_mirror':mirror,'workspace_input':[source],'workspace_outputs':[path],'workspace_route':route,
            'workspace_actions':effects,'workspace_slots':[free],'workspace_evidence':[whole,prefix,*origin],
            'master_identity':self.master_identity,'turn_cycle':whole,'turn_prefix':prefix,'turn_role':role,
            'turn_source':source,'turn_anchor':anchor,'turn_path':path,'turn_execution_chain':executions,
            'turn_origin_chain':origin,'turn_trial':trial,'turn_owner':free,'kind':'earned directional shortcut; expanded original I proof'})
        self.live_done.add(key)
        self._part_index(x,role,[source],[path],False)
        for q in dict.fromkeys([trial,shape,free,role,source,anchor,path,whole,prefix,*origin,*executions]):self._upgrade_publish(q,x)

    def _four_plane_offer(self):
        previous=super()._four_plane_offer()
        if not self.directional_shortcuts_enabled or self.master_identity in self.zero_active:return previous
        # Same composition pass, original expression paths, existing compatible
        # shape selection. Enumerate learned contracts rather than an hI/rI list.
        roles=[r for r in self.roles.values() if self._turn_contract(r) is not None]
        for row in self.archives['expression_imports']:
            d=row['data']
            if d['status']!='complete association':continue
            for source in dict.fromkeys(d['expression_resources'][i] for i in (0,2,4)):
                if self._existing(source)['family']!='paths':continue
                for role in roles:
                    key=(role,source)
                    if key in self.live_wait_seen or key in self.live_done or self.shape_known_all.get(canonical([role,[source]])):continue
                    options=self._expression_compatible_shapes([role,source])
                    for shape,n in options:
                        if n<2:continue
                        seq=[role,source]+[None]*(n-2)
                        t=self.keys.get(('shape_trials',canonical([shape,seq])))
                        if t is None:t=self._shape_candidate(shape,seq,turn_origin_chain=self._turn_contract(role)[3],symbolic_needed_capacity=2)
                        self._workspace_offer(shape,t,tuple(seq),None,0,2,role,[source])
                        self._upgrade_publish(d.get('expression_search_owner',d['expression_holders'][0]),t)
                        return t
        return previous

    def directional_shortcut_view(self):
        roles={n:{'role':r,'prefix':c[1],'recipe':c[2],'cycle':c[0],'proof':c[3]} for n,r in self.roles.items() if (c:=self._turn_contract(r)) is not None}
        uses=[r['gid'] for r in self.archives['workspace_executions'] if 'turn_role' in r['data']]
        pending=[q[1] for q in self.live_waiting if isinstance(q[3],tuple) and len(q[3])==2 and q[3][0]=='earned-turn']
        return {'roles':roles,'executions':uses,'pending_trials':pending}

_stage77_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['directional-shortcuts']:
        print(json.dumps(e.directional_shortcut_view(),indent=2));return
    _stage77_debug(e,parts)
    if not parts or parts==['help']:print('debug directional-shortcuts')

EMERGENCE_RULES += '115. Stage 78: witnessed proper composite I-cycle prefixes become earned directional operation roles. Reuse the original live workspace, primitive ancestry, proof return and nested application. Preserve coordinates, original orientations and original master order. No supplied reverse-turn kernel or complex product formula.\n'

# Stage 79: connect compatible existing requesters, not a new operation kernel.
Stage78Engine=Engine
_stage78_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage79_compatible_continuation_archive.json')
UI_VERSION='EIE Foundation v0.6-stage79 (Fix 19D.1: compatible request continuation)'
REF_FIELDS.update(('continuation_source','continuation_role','continuation_origin_trial'))

def validate_event(command,args):
    if command=='compatible-continuation-enable':
        if args:raise ValueError('Use compatible-continuation-enable')
    else:_stage78_validate(command,args)

class Engine(Stage78Engine):
    def __init__(self,*args,**kwargs):
        self.compatible_continuation_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='compatible-continuation-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.directional_shortcuts_enabled or self.compatible_continuation_enabled:raise ValueError('Requires unupgraded Stage 78')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.compatible_continuation_enabled=True
        # Preserve already queued work and restore its original readers.
        for sh,t,r,tag,w,route in tuple(self.live_waiting):
            source=self._continuation_source(r,tag)
            if source is None:continue
            seq=tuple(self._existing(t)['data']['shape_sources'])
            for start in range(len(seq)-1):
                if seq[start:start+2] in ((r,source),(source,r)):
                    self._continuation_reader(sh,t,seq,None,start,start+2,r,source)

    def _continuation_source(self,role,tag):
        if isinstance(tag,tuple) and len(tag)==2 and tag[0]=='earned-turn' and self._turn_contract(role) is not None:return tag[1]
        if type(tag) is int and self._operational_action(role,tag) is not None:return tag
        return None

    def _continuation_reader(self,shape,trial,seq,parent,start,stop,role,source):
        item=(shape,trial,tuple(seq),parent,start,stop,role,(source,))
        key=canonical([role,[source]])
        readers=self.nested_waiting.setdefault(key,[])
        if item not in readers:readers.append(item)
        for w,outs in tuple(self.shape_known_all.get(key,())):self._nested_match(item,w,outs)

    def _workspace_offer(self,shape,trial,seq,parent,start,stop,role,inputs,route=None):
        if self.compatible_continuation_enabled and len(inputs)==1 and (self._operational_action(role,inputs[0]) is not None or (self._turn_contract(role) is not None and self._split_path(inputs[0]) is not None)):
            self._continuation_reader(shape,trial,seq,parent,start,stop,role,inputs[0])
        return super()._workspace_offer(shape,trial,seq,parent,start,stop,role,inputs,route)

    def _continuation_ready(self,shape,role,source):
        return any(sh==shape and n>=2 for sh,n in self._expression_compatible_shapes([role,source]))

    def _workspace_live(self):
        if not self.compatible_continuation_enabled or not self.live_waiting:return super()._workspace_live()
        shape,trial,role,tag,witness,route=self.live_waiting[0]
        source=self._continuation_source(role,tag)
        if source is not None and self.master_identity not in self.zero_active:
            k=canonical([role,[source]])
            # Completed construction is not a completed application for each reader.
            known=self.shape_known_all.get(k,())
            if known:
                for item in tuple(self.nested_waiting.get(k,())):
                    for w,outs in tuple(known):self._nested_match(item,w,outs)
                self.live_done.add((role,source));self.live_waiting.popleft();return
            slots=self._existing(shape)['data']['shape_slots']
            blocked=(shape in self.coordinate_contexts and shape not in self.coordinate_ready) or not any(q not in self.zero_active for q in slots)
            # Only alternate actual readers, and never transplant an explicit
            # route tied to another slot. The original nested owner remains subscribed.
            if blocked and route is None:
                for item in tuple(self.nested_waiting.get(k,())):
                    sh,t,seq,parent,start,stop,r,ins=item
                    if sh==shape or not self._continuation_ready(sh,role,source):continue
                    self.live_waiting[0]=(sh,t,role,tag,witness,None)
                    self._walk_edge(trial,t,trial)
                    break
        return super()._workspace_live()

    def _four_plane_offer(self):
        if not self.compatible_continuation_enabled:return super()._four_plane_offer()
        previous=Stage77Engine._four_plane_offer(self)
        if self.master_identity in self.zero_active:return previous
        # Existing proactive offer, now driven by actually published path
        # resources, not only completed expression imports. Reactive nested
        # requests remain unrestricted. Do not repeatedly add proactive work
        # while an earlier such offer still awaits its normal queue service.
        if any(self._existing(q[1])['data'].get('continuation_source') is not None for q in self.live_waiting):return previous
        roles=[r for r in self.roles.values() if self._turn_contract(r) is not None or self._operational_action(r,self.paths['']) is not None]
        for row in self.archives['paths']:
            source=row['gid']
            if source not in self.sheet_master_returns:continue
            for role in roles:
                if role not in self.sheet_master_returns:continue
                key=(role,source);k=canonical([role,[source]])
                if key in self.live_wait_seen or key in self.live_done or self.shape_known_all.get(k):continue
                for shape,n in self._expression_compatible_shapes([role,source]):
                    if n<2:continue
                    seq=[role,source]+[None]*(n-2)
                    if ('shape_trials',canonical([shape,seq])) in self.keys:continue
                    t=self._shape_candidate(shape,seq,continuation_source=source,continuation_role=role,symbolic_needed_capacity=2)
                    self._workspace_offer(shape,t,tuple(seq),None,0,2,role,[source])
                    self._upgrade_publish(source,t)
                    return t
        return previous

    def continuation_view(self):
        pending=[]
        for sh,t,r,tag,w,route in self.live_waiting:
            source=self._continuation_source(r,tag)
            if source is None and not (isinstance(tag,tuple) and len(tag)==2 and tag[0]=='recursive-merge'):continue
            slots=self._existing(sh)['data']['shape_slots'];free=sum(q not in self.zero_active for q in slots)
            reasons=[]
            if self.master_identity in self.zero_active:reasons.append('master occupied')
            if not free:reasons.append('requester occupied')
            if sh in self.coordinate_contexts and sh not in self.coordinate_ready:reasons.append('coordinate not ready')
            if source is not None:
                key=canonical([r,[source]])
                if self.shape_known_all.get(key):reasons.append('exact proof available')
                contract=self._turn_contract(r);anchor=self._split_path(source)
                actions=contract[2] if contract is not None else self._operational_action(r,source)[0]
                recipe=self._existing(anchor)['data']['recipe']+actions
                if self.operational_catchup and recipe not in self.paths:reasons.append('catchup requires existing path')
                readers=len(self.nested_waiting.get(key,()))
            else:
                recipe=''.join(self._existing(self._split_path(q))['data']['recipe'] for q in tag[1]);readers=len(self.merge_readers.get(canonical([r,list(tag[1])]),{}))
                if recipe not in self.paths:reasons.append('ordered join path not yet witnessed')
                elif not any(n==len(tag[1]) for _,n in self._expression_compatible_shapes(list(tag[1]))):reasons.append('no compatible exact merge capacity')
            pending.append({'trial':t,'shape':sh,'role':r,'source':tag,'free':free,'readers':readers,'recipe':recipe,'boundary_reasons':reasons or ['awaiting queue service at boundary']})
        trials=[r for r in self.archives['shape_trials'] if r['data'].get('continuation_source') is not None]
        return {'queue_length':len(self.live_waiting),'pending':pending,'offers':[r['gid'] for r in trials],
                'applications':[r['gid'] for r in self.archives['shape_applications'] if r['data']['shape_application'] in {q['gid'] for q in trials}]}

_stage78_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['compatible-continuation']:
        print(json.dumps(e.continuation_view(),indent=2));return
    _stage78_debug(e,parts)
    if not parts or parts==['help']:print('debug compatible-continuation')

EMERGENCE_RULES += '116. Stage 79: retain original nested readers and use compatible existing requester workspaces for blocked primitive/turn requests; offer witnessed published paths beyond completed imports. Preserve existing queue, exact source and route constraints; proactive admission waits for prior proactive request, reactive requests remain eligible. No new mathematical primitive.\n'

# Stage 80: Fix 19 -- local shortcut missions on the existing earned spring.
Stage79Engine=Engine
_stage79_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage80_local_wabbits_archive.json')
UI_VERSION='EIE Foundation v0.6-stage80 (Fix 19: local Wabbit shortcut missions)'
REF_FIELDS.update(('mission_role','mission_anchor','mission_steps','mission_origin','mission_peer','mission_peer_return','mission_peer_step','mission_previous','mission_witnesses'))

def validate_event(command,args):
    if command=='local-wabbits-enable':
        if args:raise ValueError('Use local-wabbits-enable')
    else:_stage79_validate(command,args)

class Engine(Stage79Engine):
    def __init__(self,*args,**kwargs):
        self.local_wabbits_enabled=False
        # Derived cursors and explicit return references, not a new archive.
        self.mission_last={}
        self.mission_returns={}
        self.mission_index_pending=deque()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='local-wabbits-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.compatible_continuation_enabled or self.local_wabbits_enabled:raise ValueError('Requires unupgraded Stage 79')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.local_wabbits_enabled=True

    def _four_plane_offer(self):
        # Keep the original live, generic and repeated-block expression routes.
        # Retire Stage 79's globally paced proactive directional scan; local
        # learning owners now undertake those actions in their own springs.
        if self.local_wabbits_enabled:return Stage77Engine._four_plane_offer(self)
        return super()._four_plane_offer()

    def _birth_next(self,slot):
        if (self.local_wabbits_enabled and not self.operational_catchup and
            slot in self.learning_lineage and slot not in self.spring_continuations and
            not self.mission_last.get(slot)):
            # Existing idle learning owners can recall a returned peer path
            # directly, rather than wait for their master cursor to find it.
            # A post-return birth uses the original validated inheritance route.
            seen=self.birth_offered.setdefault(slot,set())
            for role,peers in self.mission_returns.items():
                if self._turn_contract(role) is None:continue
                for owner,(ret,g) in peers.items():
                    if owner==slot:continue
                    source=self._existing(g)['data']['spring_path']
                    if source in seen or not self.recall_resource(owner,g)['direct_resource']:continue
                    seen.add(source);self.upgrade_readers.setdefault(source,set()).add(slot)
                    self.recall_resource(slot,g);self._walk_edge(slot,g,ret)
                    kind='handover' if owner<ret<slot and ret<=self._existing(slot)['data'].get('birth_cutoff',slot-1) else 'peer-mission'
                    return source,kind,owner,ret
        return super()._birth_next(slot)

    def _spring_transitions(self,slot,binding,source,c,tokens,counter):
        bd=self._existing(binding)['data']
        if (not self.local_wabbits_enabled or self.operational_catchup or not tokens or
            slot not in self.learning_lineage or self.zero_active.get(slot)!=binding or
            'learning_shape' not in bd):
            return super()._spring_transitions(slot,binding,source,c,tokens,counter)
        # Only the existing local learning binding can use this independent
        # route. Each actual earned token licenses one symbolic operation;
        # a composite keeps every original primitive witness.
        if self._earned_capacity(len(tokens))!=(counter,tokens):raise ValueError('Mission requires original earned tokens')
        roster=[]
        for r in self.roles.values():
            contract=self._turn_contract(r)
            if contract is not None and r!=self.roles.get('full_turn'):
                roster.append((r,contract[2],[contract[0],contract[1],*contract[3]]))
        if not roster:return super()._spring_transitions(slot,binding,source,c,tokens,counter)
        # Per-owner rotation over already earned roles. This is supplied
        # selection infrastructure, not an emerged ordering law. Include S/I
        # so a composite never monopolises the local spring.
        roster.extend((self.roles[a],a,[self.core_definition_roles[self.roles[a]]]) for a in ('S','I'))
        previous=self.mission_last.get(slot)
        last_role=self._existing(previous)['data']['mission_role'] if previous is not None else None
        idx=next((j+1 for j,(r,_,_) in enumerate(roster) if r==last_role),0)%len(roster)
        role,actions,origin=roster[idx]
        # Recall a relevant previously returned peer witness, if one exists.
        # Peer lookup retains the original sheet and explicit return address.
        peer=peer_ret=peer_step=None
        for owner,(ret,g) in self.mission_returns.get(role,{}).items():
            if owner==slot:continue
            if not self.recall_resource(owner,g)['direct_resource']:continue
            peer,peer_ret,peer_step=owner,ret,g;break
        anchor=c['path'];start=anchor;chain=[];steps=[];token=tokens[0]
        for q in (role,anchor,*origin):self.recall_resource(slot,q)
        if peer is not None:
            for q in (peer,peer_ret,peer_step):self.recall_resource(slot,q);self._walk_edge(slot,q,peer_ret)
        self.spring_active.add(slot)
        try:
            for j,action in enumerate(actions):
                anchor=c['path'];pd=self._existing(anchor)['data'];primitive_role=self.roles[action]
                self.recall_resource(slot,anchor);self.recall_resource(slot,primitive_role)
                recipe=pd['recipe']+action;known=recipe in self.paths
                path,state=self.walk(recipe);info=self._shared_transition(path)
                if info is None or info[0]!=action or info[1]!=anchor or info[3]!=tuple(pd['state']) or info[4]!=tuple(state):raise ValueError('Local mission ancestry mismatch')
                chain.append(info[2]);extra={}
                if j==len(actions)-1:
                    extra={'mission_role':role,'mission_anchor':start,'mission_steps':list(chain),'mission_origin':origin,
                           'mission_previous':previous,'mission_peer':peer,'mission_peer_return':peer_ret,'mission_peer_step':peer_step}
                g=self.emit('constructor_transitions',canonical([binding,token,anchor]),{
                    'spring_owner':slot,'spring_binding':binding,'spring_source':source,'spring_root':c['spring'],
                    'spring_anchor':anchor,'spring_role':primitive_role,'spring_path':path,'spring_execution':info[2],
                    'spring_token':token,'spring_previous':c['previous'],'spring_counter':counter,
                    'kind':'local earned role expansion; existing primitive' if known else 'local earned role expansion; new primitive',**extra})
                self._shape_source(path);self._walk_edge(slot,path,g);self._walk_edge(anchor,path,g)
                c['path']=path;c['previous']=g;c['turned']=action=='I';steps.append(g)
            self.mission_last[slot]=g
            for q in (role,start,path,*origin,*chain):self._walk_edge(slot,q,g)
        finally:self.spring_active.remove(slot)
        # All other earned tokens keep their previous local exploration route.
        steps.extend(super()._spring_transitions(slot,binding,source,c,tokens[1:],counter))
        return steps

    def _master_update_bundle(self,d):
        bundle=super()._master_update_bundle(d)
        if not self.local_wabbits_enabled or bundle is None:return bundle
        witnesses=[];resources=[]
        for g in bundle['master_update_steps']:
            t=self._existing(g)['data'];role=t.get('mission_role')
            if role is None:continue
            anchor=t['mission_anchor'];cursor=anchor
            for q in t['mission_steps']:
                ex=self._existing(q)['data'];p=self._existing(cursor)['data']
                prior=cursor;cursor=self.paths[p['recipe']+ex['action']];info=self._shared_transition(cursor)
                if info is None or info[1:3]!=(prior,q) or ex['before']!=p['state']:raise ValueError('Mission return ancestry mismatch')
            contract=self._turn_contract(role)
            actions=contract[2] if contract is not None else self._operational_action(role,anchor)[0]
            if cursor!=t['spring_path'] or self._existing(cursor)['data']['recipe']!=self._existing(anchor)['data']['recipe']+actions:raise ValueError('Mission result mismatch')
            if t['mission_peer'] is not None:
                peer=t['mission_peer'];ret=t['mission_peer_return'];step=t['mission_peer_step']
                if self._existing(ret)['data']['master_update_owner']!=peer or step not in self._existing(ret)['data']['master_update_steps'] or self._existing(step)['data']['mission_role']!=role:raise ValueError('Peer mission provenance mismatch')
            witnesses.append(g);resources.extend([role,anchor,*t['mission_origin'],*t['mission_steps']])
        if witnesses:
            bundle['mission_witnesses']=witnesses
            bundle['master_update_resources']=list(dict.fromkeys(bundle['master_update_resources']+resources))
        return bundle

    def _resource_links(self,ret):
        super()._resource_links(ret)
        if not self.local_wabbits_enabled:return
        d=self._existing(ret)['data']
        for g in d.get('mission_witnesses',()):
            t=self._existing(g)['data'];role=t['mission_role'];owner=t['spring_owner']
            self.mission_returns.setdefault(role,{})[owner]=(ret,g)
            self.mission_index_pending.append(g)

    def _shape_index_arrivals(self):
        super()._shape_index_arrivals()
        if not self.local_wabbits_enabled or self.master_identity in self.zero_active:return
        while self.mission_index_pending:
            g=self.mission_index_pending.popleft();d=self._existing(g)['data'];r=d['mission_role'];a=d['mission_anchor'];p=d['spring_path']
            existing=self.shape_known_all.get(canonical([r,[a]]),())
            exact=next((w for w,outs in existing if outs==[p]),None)
            if exact is None:self._part_index(g,r,[a],[p],False);exact=g
            for q in (r,a,p,d['spring_owner']):self._upgrade_publish(q,exact)
            if exact!=g:self._walk_edge(g,exact,g)

    def local_wabbit_view(self):
        steps=[r for r in self.archives['constructor_transitions'] if 'mission_role' in r['data']]
        returns=[r for r in self.archives['zero_returns'] if r['data'].get('mission_witnesses')]
        return {'missions':len(steps),'owners':len({r['data']['spring_owner'] for r in steps}),
                'peer_recalls':sum(r['data']['mission_peer'] is not None for r in steps),
                'returns':len(returns),'indexed':sum(r['gid'] in self.shape_by_witness for r in steps),
                'new_paths':sum(r['data']['kind'].endswith('new primitive') for r in steps),
                'by_role':{name:sum(r['data']['mission_role']==role for r in steps) for name,role in self.roles.items() if any(r['data']['mission_role']==role for r in steps)},
                'pending_index':len(self.mission_index_pending)}

_stage79_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['local-wabbits']:
        print(json.dumps(e.local_wabbit_view(),indent=2));return
    _stage79_debug(e,parts)
    if not parts or parts==['help']:print('debug local-wabbits')

EMERGENCE_RULES += '117. Stage 80 Fix 19: existing local learning springs may use earned directional prefixes with original token capacity, preserve primitive ancestry, recall peer return witnesses and return to the master verification/preservation sweep. Remove globally paced proactive turn admission while retaining original shared expression routes. Host role rotation is supplied infrastructure, not learned scheduling.\n'

# Stage 81: Fix 19 — shapes are witnessed path resources, not supplied glyphs.
Stage80Engine=Engine
_stage80_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage81_path_shapes_archive.json')
UI_VERSION='EIE Foundation v0.6-stage81 (Fix 19: witnessed path shapes)'
REF_FIELDS.update(('shape_path_reference','path_shape_same','path_shape_rotated'))

def validate_event(command,args):
    if command=='path-shapes-enable':
        if args:raise ValueError('Use path-shapes-enable')
    else:_stage80_validate(command,args)

class Engine(Stage80Engine):
    def __init__(self,*args,**kwargs):
        self.path_shapes_enabled=False
        # Rebuildable indexes over original paths; not a symbol archive.
        self.path_shape_strokes={}
        self.path_shape_exact={}
        self.path_shape_rotation={}
        self.path_shape_links={}
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='path-shapes-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.local_wabbits_enabled or self.path_shapes_enabled:raise ValueError('Requires unupgraded Stage 80')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.path_shapes_enabled=True
        for row in self.archives['paths']:
            self._register_path_shape(row['gid'],row['data'])

    def _path_shape_trace(self,data):
        parent=data['parent'];action=data['action']
        if parent is None:return ()
        prior=self.path_shape_strokes[parent]
        if action=='I':return prior
        if action!='S':raise ValueError('Unknown path action')
        before=self._existing(parent)['data']['state'];after=data['state']
        # Ordered direction of an actual witnessed stroke. S cancellation is
        # still a stroke, never removed by endpoint or geometry deduplication.
        ex=self._existing(data['execution'])['data']
        if ex['action']!='S' or ex['before']!=before or ex['after']!=after or before[0]!=after[0]:raise ValueError('Unwitnessed stroke')
        return prior+(before[0],)

    def _rotation_signature(self,strokes):
        # Compare the relative directions of observed strokes, not generate a
        # rotated operand. The ordered cycle was witnessed during genesis.
        if not strokes:return ()
        cycle=tuple(self._existing(self.paths['I'*i])['data']['state'][0] for i in range(len(DIRECTIONS)))
        origin=cycle.index(strokes[0]);cycle=cycle[origin:]+cycle[:origin]
        return tuple(cycle.index(q) for q in strokes)

    def _path_shape_relations(self,strokes):
        if not strokes:return None,None
        same=self.path_shape_exact.get(strokes)
        rotated=self.path_shape_rotation.get(self._rotation_signature(strokes))
        if rotated is not None and self.path_shape_strokes[rotated]==strokes:rotated=None
        return same,rotated

    def _register_path_shape(self,g,data):
        strokes=self._path_shape_trace(data);same,rotated=self._path_shape_relations(strokes)
        if 'path_shape_same' in data and (same,rotated)!=(data['path_shape_same'],data['path_shape_rotated']):raise ValueError('Shape link mismatch')
        self.path_shape_strokes[g]=strokes;self.path_shape_links[g]=(same,rotated)
        if strokes:
            self.path_shape_exact.setdefault(strokes,g)
            self.path_shape_rotation.setdefault(self._rotation_signature(strokes),g)
        # Original path records are the evidence for every relationship.
        for q in dict.fromkeys(v for v in (same,rotated) if v is not None):
            self._walk_edge(g,q,g)
            self.sheet_local_returns.setdefault(g,{}).setdefault(q,[])
            self.sheet_local_returns.setdefault(q,{}).setdefault(g,[])

    def _symbolic_label(self,slot,shape):
        if self.path_shapes_enabled:return 'holder#'+str(slot)
        return super()._symbolic_label(slot,shape)

    def _path_symbol_occurrence(self,occurrence,source):
        o={**occurrence,'path_symbol_mode':True}
        if source is not None:
            if self._existing(source)['family']=='paths' and self.path_shape_strokes.get(source):
                o.update(shape_path_reference=source,display='shape#'+str(source))
            else:o['display']='resource#'+str(source)
        return o

    def emit(self,family,key,data):
        new=(family,key) not in self.keys
        active=self.path_shapes_enabled and new
        if active and family=='paths':
            trace=self._path_shape_trace(data);same,rotated=self._path_shape_relations(trace)
            data={**data,'path_shape_same':same,'path_shape_rotated':rotated,
                  'path_shape_stroke':trace[-1] if data['action']=='S' else None}
        g=super().emit(family,key,data)
        if active and family=='paths':self._register_path_shape(g,self._existing(g)['data'])
        return g

    def path_shape(self,g):
        row=self._existing(g)
        if row['family']!='paths' or g not in self.path_shape_strokes:raise ValueError('Expected witnessed path')
        chain=[];q=g
        while q is not None:
            d=self._existing(q)['data'];state=d['state']
            chain.append({'path':q,'action':d['action'],'coordinate':[len(state[1])-len(state[3]),len(state[2])-len(state[4])],'orientation':state[0]})
            q=d['parent']
        strokes=self.path_shape_strokes[g];sig=self._rotation_signature(strokes)
        # Same geometry is not the same path, nor the same final orientation.
        return {'path':g,'recipe':row['data']['recipe'],'trace':list(reversed(chain)),
                'strokes':list(strokes),'shape_identity':g if strokes else None,
                'same_shape_paths':[q for q,s in self.path_shape_strokes.items() if q!=g and strokes and s==strokes],
                'rotated_shape_paths':[q for q,s in self.path_shape_strokes.items() if s and s!=strokes and self._rotation_signature(s)==sig],
                'witness_links':list(self.path_shape_links[g]),'scope':'ordered drawn strokes; original turn history retained; no linguistic meaning inferred'}

    def path_shape_view(self):
        nonempty={q:s for q,s in self.path_shape_strokes.items() if s}
        return {'paths':len(self.path_shape_strokes),'drawn_paths':len(nonempty),
                'distinct_ordered_shapes':len(self.path_shape_exact),'rotation_classes':len(self.path_shape_rotation),
                'same_shape_links':sum(a is not None for a,b in self.path_shape_links.values()),
                'rotated_shape_links':sum(b is not None for a,b in self.path_shape_links.values()),
                'symbolic_trials':sum(any(o.get('shape_path_reference') for o in r['data'].get('symbolic_occurrences',())) for r in self.archives['shape_trials'])}

_stage80_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['path-shapes']:
        print(json.dumps(e.path_shape_view(),indent=2));return
    if len(parts)==2 and parts[0]=='path-shape':
        print(json.dumps(e.path_shape(int(parts[1].lstrip('#'))),indent=2));return
    _stage80_debug(e,parts)
    if not parts or parts==['help']:print('debug path-shapes | debug path-shape PATH_ID')

EMERGENCE_RULES += '118. Stage 81 Fix 19: ordered witnessed S strokes form shape identities on original path resources; preserve all I turns, cancellation and endpoint/orientation differences. Compare observed stroke sequences under the witnessed orientation cycle; link only observed peers. New symbolic trials use earned holder IDs and path symbol references rather than assigned alphabet. No new operation, counter, scheduler or independent glyph registry.\n'

# Stage 82: Fix 20 — preserve returned checkpoints and resume existing owners.
Stage81Engine=Engine
_stage81_validate=validate_event
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage82_verified_continuation_archive.json')
UI_VERSION='EIE Foundation v0.6-stage82 (Fix 20: verified continuation)'
REF_FIELDS.update(('continuation_return','continuation_step','continuation_path'))

def validate_event(command,args):
    if command=='verified-continuation-enable':
        if args:raise ValueError('Use verified-continuation-enable')
    else:_stage81_validate(command,args)

class Engine(Stage81Engine):
    def __init__(self,*args,**kwargs):
        self.verified_continuation_enabled=False
        self.continuation_checkpoints={}
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='verified-continuation-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.path_shapes_enabled or self.verified_continuation_enabled:raise ValueError('Requires unupgraded Stage 81')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.verified_continuation_enabled=True
        for ret in self.master_update_returns:self._continuation_index(ret)

    def _continuation_index(self,ret):
        d=self._existing(ret)['data'];owner=d['master_update_owner']
        if owner not in self.learning_lineage:return
        steps=d['master_update_steps']
        if steps:
            step=steps[-1];t=self._existing(step)['data']
            if t['spring_owner']!=owner or t['spring_path'] not in d['master_update_paths']:raise ValueError('Invalid returned checkpoint')
            self.continuation_checkpoints.setdefault(owner,{})[step]=ret

    def _resource_links(self,ret):
        super()._resource_links(ret)
        if self.verified_continuation_enabled and ret in self.master_update_returns:self._continuation_index(ret)

    def _continuation_candidate(self,slot):
        pool=self.continuation_checkpoints.get(slot)
        if not pool:return None
        c=self.spring_continuations.get(slot)
        step=c['previous'] if c is not None else next(reversed(pool))
        ret=pool.get(step)
        if ret is None:return None
        path=self._existing(step)['data']['spring_path']
        if c is not None and c['path']!=path:raise ValueError('Continuation checkpoint mismatch')
        if self._shared_transition(path) is None or ret not in self.sheet_master_returns.get(path,()):return None
        return path,step,ret

    def _birth_next(self,slot):
        if not self.verified_continuation_enabled or self.operational_catchup or slot not in self.learning_lineage or slot in self.zero_active:
            return super()._birth_next(slot)
        queue=self.execution_pending.get(slot)
        if queue and self._recovery_witness(queue[0]) is not None:
            g=queue[0];return self._existing(g)['data']['constructor_source'],'execution-recovery',slot,g
        item=super()._birth_next(slot)
        if item is not None:return item
        candidate=self._continuation_candidate(slot)
        if candidate is None:return None
        path,step,ret=candidate
        self.upgrade_readers.setdefault(path,set()).add(slot)
        return path,'verified-continuation',slot,ret

    def _associate(self,slot,source,**details):
        if self.verified_continuation_enabled and details.get('birth_scope')=='verified-continuation':
            candidate=self._continuation_candidate(slot)
            if candidate is None:raise ValueError('No verified checkpoint')
            path,step,ret=candidate
            if path!=source or details.get('birth_sources')!=[slot,ret]:raise ValueError('Checkpoint association mismatch')
            details.update(continuation_return=ret,continuation_step=step,continuation_path=path)
        return super()._associate(slot,source,**details)

    def _master_update_bundle(self,d):
        bundle=super()._master_update_bundle(d)
        if not self.verified_continuation_enabled:return bundle
        b=self._existing(d['binding_record'])['data']
        if b.get('birth_scope')!='verified-continuation':return bundle
        step=b['continuation_step'];ret=b['continuation_return'];path=b['continuation_path'];owner=d['slot_record']
        prior=self._existing(ret)['data']
        if (bundle is None or not bundle['master_update_steps'] or self.continuation_checkpoints.get(owner,{}).get(step)!=ret
            or prior['master_update_owner']!=owner or step not in prior['master_update_steps']
            or self._existing(step)['data']['spring_path']!=path
            or self._existing(bundle['master_update_steps'][0])['data']['spring_anchor']!=path):raise ValueError('Unverified continuation return')
        bundle['master_update_resources']=list(dict.fromkeys(bundle['master_update_resources']+[ret,step,path]))
        return bundle

    def continuation_view(self):
        bindings=[r for r in self.archives['zero_bindings'] if r['data'].get('birth_scope')=='verified-continuation']
        returned=[(r['gid'],self.keys.get(('zero_returns',str(r['gid'])))) for r in bindings]
        return {'owners_with_checkpoints':len(self.continuation_checkpoints),'checkpoint_refs':sum(map(len,self.continuation_checkpoints.values())),
                'resumed_bindings':len(bindings),'returned_continuations':sum(ret is not None for _,ret in returned),
                'resumed_owners':len({r['data']['slot_record'] for r in bindings}),
                'recovery_pending':sum(map(len,self.execution_pending.values())),'recovered':len(self.execution_recovered),
                'scope':'existing learning owners, verified return references, no new counters or mathematical rules'}

_stage81_debug=debug_lookup
def debug_lookup(e,parts):
    if parts==['verified-continuation']:
        print(json.dumps(e.continuation_view(),indent=2));return
    _stage81_debug(e,parts)
    if not parts or parts==['help']:print('debug verified-continuation')

EMERGENCE_RULES += '119. Stage 82 Fix 20: existing idle learning owners can continue from an exact returned checkpoint when their ordinary association search has no offer. Preserve the main spring and independent branch witnesses; ready recovery retains its original request. Master validates the prior return and next anchor. No new mathematical rule or counter.\n'

# Stage 84: core family connectivity. The context contracts below describe
# existing archive schemas, not mathematical operations or new discovery rules.
Stage83Engine=Engine
class Engine(Stage83Engine):
    def _origin_plane(self,gid):
        r=self._existing(gid);d=r['data'];family=r['family']
        if family in ('plane','paths','zn'):
            return super()._origin_plane(gid)
        if family=='shape_merges':
            ctx=d['output_context'];cr=self._existing(ctx);cd=cr['data']
            if cr['family']!='zn' or ctx>=gid or cd.get('shape_parent')!=d['shape_record']:
                raise ValueError('Merger origin context mismatch')
            if d.get('closed_expression'):
                if (cd.get('shape_application')!=d['shape_application'] or
                    cd.get('shape_components')!=d['shape_components'] or self._closed_record(ctx)!=gid):
                    raise ValueError('Closed expression origin witness mismatch')
            else:
                result=d['result_path']
                if self._existing(result)['family']!='paths' or cd['origin_plane']!=super()._origin_plane(result):
                    raise ValueError('Literal merger origin witness mismatch')
        elif family=='recursive_expressions':
            ctx=d['recursive_context'];cr=self._existing(ctx);cd=cr['data']
            if (cr['family']!='zn' or ctx>=gid or cd.get('recursive_application')!=d['recursive_application'] or
                cd.get('recursive_parent_trial')!=d['recursive_parent_trial'] or cd.get('recursive_children')!=d['recursive_children']):
                raise ValueError('Recursive expression origin context mismatch')
        elif family in ('pattern_candidates','provisional_expressions'):
            field='candidate_context' if family=='pattern_candidates' else 'provisional_context'
            ctx=d[field];cr=self._existing(ctx);cd=cr['data']
            if cr['family']!='zn' or ctx>=gid or cd.get('shape_parent')!=d['shape_record']:
                raise ValueError('Provisional origin context mismatch')
        elif family in ('path_index','compressions','provisional_resolutions'):
            # Reuse the established representation checker. This is origin
            # lookup only: it does not admit a new executable operand.
            alias=self._eq_path(gid)
            if alias is None or self._existing(alias[0])['family']!='paths':
                raise ValueError('Origin requires a witnessed path representation')
            return super()._origin_plane(alias[0])
        else:
            return super()._origin_plane(gid)
        origin=super()._origin_plane(ctx)
        if self._existing(origin)['family']!='plane':raise ValueError('Context origin is not an earned plane')
        return origin

ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage84_core_connectivity_archive.json')
UI_VERSION='EIE Foundation v0.6-stage84 (core family connectivity)'
EMERGENCE_RULES += '120. Stage 83 Fix 20 correction: use the existing closed expression ZN context to resolve its origin; return the actual record family without treating structural records as paths. No new mathematical rule or discovery scheduler.\n'

EMERGENCE_RULES += '121. Stage 84 connects the shared witnessed identity return to existing exact and equivalent callers, and resolves supported recorded contexts centrally. Unknown origins remain rejected; mathematical evidence and scheduling unchanged.\n'

# Stage 85: use existing identity, counter, master and continuation records.
Stage84Engine=Engine
_stage84_validate=validate_event

def validate_event(command,args):
    if command=='wabbit-recall-enable':
        if args:raise ValueError('Use wabbit-recall-enable')
    else:_stage84_validate(command,args)

class Engine(Stage84Engine):
    def __init__(self,*args,**kwargs):
        self.wabbit_recall_enabled=False
        # Derived cache of immutable earned counter receipts, never a new counter.
        self._capacity_receipts={}
        # An ordinary association/upgrade gets an opportunity after a resume.
        # Rebuilt from the recorded event stream, not a second Wabbit identity.
        self._resume_previous=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='wabbit-recall-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.verified_continuation_enabled or self.wabbit_recall_enabled:
            raise ValueError('Requires unupgraded Stage 84 continuation')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.wabbit_recall_enabled=True

    def _earned_capacity(self,width):
        if not self.wabbit_recall_enabled:return super()._earned_capacity(width)
        # Only cache a successful original witness check. Return a fresh list
        # because callers sometimes manipulate their own token lists.
        found=self._capacity_receipts.get(width)
        if found is None:
            result=super()._earned_capacity(width)
            if result is None:return None
            found=(result[0],tuple(result[1]));self._capacity_receipts[width]=found
        return found[0],list(found[1])

    def _recall_checkpoint(self,slot):
        candidate=self._continuation_candidate(slot)
        if candidate is None:return None
        path,step,ret=candidate
        d=self._existing(ret)['data']
        # Read the master return and exact previous working identity before
        # ordinary offers. Only references already returned by this owner.
        if d['master_update_owner']!=slot or step not in d['master_update_steps']:
            raise ValueError('Checkpoint owner mismatch')
        lineage=self._existing(self.learning_lineage[slot])['data']
        for q in dict.fromkeys((self.master_identity,ret,step,path,lineage['learning_counter'],lineage['learning_token'])):
            self.recall_resource(slot,q)
        return candidate

    def _birth_next(self,slot):
        if (not self.wabbit_recall_enabled or self.operational_catchup or
            slot not in self.learning_lineage or slot in self.zero_active):
            return super()._birth_next(slot)
        candidate=self._recall_checkpoint(slot)
        # Ready recovery retains priority; ordinary offers are not discarded.
        queue=self.execution_pending.get(slot)
        if queue and self._recovery_witness(queue[0]) is not None:
            self._resume_previous.discard(slot)
            g=queue[0];return self._existing(g)['data']['constructor_source'],'execution-recovery',slot,g
        if candidate is not None and slot not in self._resume_previous:
            path,step,ret=candidate
            self._resume_previous.add(slot)
            self.upgrade_readers.setdefault(path,set()).add(slot)
            return path,'verified-continuation',slot,ret
        item=super()._birth_next(slot)
        if item is not None and item[1]=='verified-continuation':self._resume_previous.add(slot)
        else:self._resume_previous.discard(slot)
        return item

ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage85_wabbit_recall_archive.json')
UI_VERSION='EIE Foundation v0.6-stage85 (Wabbit recall and archive navigation)'
EMERGENCE_RULES += '122. Stage 85 recalls the existing verified owner checkpoint and master/counter references before ordinary offers; ready recovery stays available and ordinary offers alternate with preferred continuation. Positive earned capacity receipts are shared by reference, not a new mathematical counter. No new mathematical operation, forced target or slot birth rule.\n'

WABBIT_HELP="""EIE — quick help
  wabbits                    latest page of ZN Wabbits
  wabbits learning           identities with earned learning lineages
  wabbits audit              check discovery publication by family
  wabbit ID                  compact character sheet (use shown #ID)
  wabbit 0                   Genesis / master sheet
  wabbit ID -14 +14          linked records within ID +/- 14
  wabbit ID -14 -14          same symmetric window (both are widths)
  wabbit ID full             full existing recall view (may be large)
  wabbits START END          ZN identities in inclusive archive ID range
  archive                    counts by record family
  archive FAMILY             last page of records in that family
  archive all START END      records of every family in an ID range
  archive FAMILY START END   inclusive archive ID range
  next / prev                scroll current page (14 rows)
  who ID                     original raw record, any family
  master                     detailed master sheet (may be large)
  run N                      ordinary exploration, e.g. run 1
  catchup N                  existing workspace backlog processing
  save / replay / exit       preserve, verify, leave
  help all                   original command list
IDs: #123 is a persistent archive address, not the mathematical value 123.
Z0 refers to the master; Z#123 identifies an actual contextual ZN record.
Counter and token IDs refer to existing earned capacity witnesses.
"""

def startup_budget():
    if '--startup' not in sys.argv:return 64
    i=sys.argv.index('--startup')
    if i+1==len(sys.argv):raise ValueError('Use --startup 0..256')
    n=int(sys.argv[i+1])
    if not 0<=n<=256:raise ValueError('Use --startup 0..256')
    if n:validate_event('ordered',[n])
    return n

def wabbit_summary(e):
    return f"Records: {len(e.records):,} | ZN identities: {len(e.archives['zn']):,} | learning owners: {len(e.learning_lineage):,} | master: #{e.master_identity}"

class ArchiveBrowser:
    # Read-only views of existing records; page positions are UI-only offsets.
    PAGE=14
    def __init__(self,e):
        self.e=e;self.rows=();self.title='';self.pos=0

    def _id(self,text):
        if text.lower() in ('z0','0'):return self.e.master_identity
        if text.lower().startswith('z#'):text=text[2:]
        return int(text.lstrip('#'))

    def _tag(self,g):
        if g==self.e.master_identity:return 'Z0 / #'+str(g)
        r=self.e._existing(g)
        return ('Z#' if r['family']=='zn' else '#')+str(g)

    def _line(self,g):
        r=self.e._existing(g);d=r['data'];label=d.get('recipe',d.get('name',d.get('kind',d.get('mode',''))))
        print(f"{self._tag(g):>12} | {r['family']} | {str(label)[:65]}")

    def _page(self):
        n=len(self.rows)
        if not n:print(self.title+' | no matching records');return
        self.pos=max(0,min(self.pos,((n-1)//self.PAGE)*self.PAGE))
        print(f'{self.title} | {self.pos+1}-{min(n,self.pos+self.PAGE)} of {n} | next / prev')
        for g in self.rows[self.pos:self.pos+self.PAGE]:self._line(g)

    def _set(self,title,rows,last=False):
        self.title=title;self.rows=rows;self.pos=((len(rows)-1)//self.PAGE)*self.PAGE if last and rows else 0
        self._page()

    def _sheet(self,g):
        e=self.e;r=e._existing(g);d=r['data'];line=e.learning_lineage.get(g)
        ld=e._existing(line)['data'] if line else {}
        c=e.spring_continuations.get(g);candidate=e._continuation_candidate(g) if line else None
        local=e.sheet_master_returns if g==e.master_identity else e.sheet_local_returns.get(g,{})
        print(f"{self._tag(g)} | {r['family']} | {'master / genesis' if g==e.master_identity else 'learning Wabbit' if line else 'contextual identity' if r['family']=='zn' else 'archive resource'}")
        print(f"Birth tick: {r['z0_tick']} | master: {self._tag(e.master_identity)} | direct resource entries: {len(local)}")
        for name,value in [('Parent',d.get('birth_parent',d.get('parent_zn'))),('Origin plane',d.get('origin_plane')),('Earned counter',ld.get('learning_counter')),('Capacity token',ld.get('learning_token')),('Learning lineage',line),('Predecessor',ld.get('learning_predecessor'))]:
            if value is not None:print(f'{name}: #{value}')
        if line:
            shape=e._existing(ld['learning_shape'])['data'];counter=e._existing(ld['learning_counter'])['data']
            print('Workspace: #'+str(ld['learning_shape'])+' | earned counter recipe: '+counter['recipe']+' | earned tokens: '+str(len(shape['capacity_resources'])))
            lead=e.learning_token_owner.get(ld['learning_token']);print('Latest owner for this token: '+(self._tag(lead) if lead is not None else 'not recorded'))
        if c:
            p=e._existing(c['path'])['data'];print(f"Working path: #{c['path']} | state: {p['state']} | recipe: {p['recipe']}")
        if candidate:print(f'Verified checkpoint: path #{candidate[0]}, step #{candidate[1]}, return #{candidate[2]}')
        else:print('Verified checkpoint: not available')
        b=e.zero_active.get(g);print('Active binding: '+(f'#{b}' if b else 'unassigned / released'))
        raw=json.dumps(d,ensure_ascii=False)
        print('Original information: '+raw[:1600]+(' ... (use who ID for rest)' if len(raw)>1600 else ''))
        refs=sorted(q for q in references(r) if 0<q<=len(e.records) and e._existing(q)['family']=='zn')
        if refs:print('Direct ZN references: '+', '.join(self._tag(q) for q in refs[:14])+(' ...' if len(refs)>14 else ''))
        print('Use wabbit ID full for all existing recall links; who ID for full original record.')
        self._set('Direct resource records',sorted(local))

    def command(self,parts):
        cmd=parts[0].lower();e=self.e
        if cmd in ('next','prev'):
            if len(parts)!=1:raise ValueError('Use next or prev')
            self.pos+=self.PAGE if cmd=='next' else -self.PAGE;self._page();return
        if cmd=='wabbit':
            if len(parts)<2:raise ValueError('Use wabbit ID or wabbits')
            g=self._id(parts[1]);e._existing(g)
            if len(parts)==2:self._sheet(g);return
            if parts[2:]==['full']:
                print(json.dumps(e.recall_character(g),indent=2,ensure_ascii=False));return
            if len(parts)==4:
                before,after=abs(int(parts[2])),abs(int(parts[3]));lo=max(1,g-before);hi=g+after
                local=e.sheet_master_returns if g==e.master_identity else e.sheet_local_returns.get(g,{})
                ids=set(q for q in local if lo<=q<=hi);ids.update(q for q in references(e._existing(g)) if lo<=q<=hi);ids.add(g)
                self._set(f'{self._tag(g)} linked records #{lo}..#{hi}',sorted(ids));return
            raise ValueError('Use wabbit ID [full | -BEFORE +AFTER]')
        if cmd=='wabbits':
            if parts[1:]==['audit']:
                print('Discovery publication: master sheet + existing resource index')
                print('Events and return-coverage bookkeeping remain accessible via archive, not fed back as fresh discoveries.')
                missing=0;eligible=0
                for family,rows in e.archives.items():
                    n=bad=excluded=0
                    for r in rows:
                        if family=='events' or e._coverage_bookkeeping(r):excluded+=1;continue
                        n+=1;g=r['gid']
                        if g not in e.sheet_master_returns or g not in e.address_source:bad+=1
                    eligible+=n;missing+=bad
                    if n or excluded:print(f'{family}: {n-bad}/{n} available; {excluded} bookkeeping; {bad} missing')
                print(f'{eligible-missing}/{eligible} eligible records available; {missing} missing. This is publication, not execution evidence.')
                return
            if parts[1:]==['learning']:
                self._set('Earned learning Wabbits',sorted(e.learning_lineage),last=True);return
            if len(parts) not in (1,3):raise ValueError('Use wabbits [START END]')
            lo,hi=(1,len(e.records)) if len(parts)==1 else tuple(self._id(p) for p in parts[1:])
            if lo>hi:raise ValueError('START must not exceed END')
            self._set('ZN Wabbit identities', [r['gid'] for r in e.archives['zn'] if lo<=r['gid']<=hi],last=len(parts)==1);return
        if len(parts)==1:
            print(wabbit_summary(e))
            for family,rows in e.archives.items():
                if rows:print(f'{family}: {len(rows):,} (#{rows[0]["gid"]}..#{rows[-1]["gid"]})')
            print('Use archive FAMILY [START END]');return
        family=parts[1]
        if (family!='all' and family not in e.archives) or len(parts) not in (2,4):raise ValueError('Use archive FAMILY [START END]')
        lo,hi=(1,len(e.records)) if len(parts)==2 else tuple(self._id(p) for p in parts[2:])
        if lo>hi:raise ValueError('START must not exceed END')
        rows=range(max(1,lo),min(hi,len(e.records))+1) if family=='all' else [r['gid'] for r in e.archives[family] if lo<=r['gid']<=hi]
        self._set('Archive: '+family,rows,last=len(parts)==2)


# Stage 86: remove the master-cycle publication dependency, not the witnesses.
Stage85Engine=Engine
_stage85_validate=validate_event

def validate_event(command,args):
    if command=='live-sharing-enable':
        if args:raise ValueError('Use live-sharing-enable')
    else:_stage85_validate(command,args)

class Engine(Stage85Engine):
    def __init__(self,*args,**kwargs):
        self.live_sharing_enabled=False
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='live-sharing-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.wabbit_recall_enabled or not self.immediate_sheet_expansion or self.live_sharing_enabled:
            raise ValueError('Requires unupgraded Stage 85 recall and immediate imprints')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.live_sharing_enabled=True
        # Imported Stage 85 archives may already contain pure S paths awaiting
        # their master-ray visit. Keep the originals and register their receipts.
        for row in tuple(self.archives['paths']):self._publish_s_capacity(row)
        # One-time migration of any missing original imprints. Subsequent
        # publication is handled directly by the inherited emit hook.
        for row in self.records:
            if row['family']=='events' or self._coverage_bookkeeping(row):continue
            gid=row['gid']
            if gid not in self.sheet_master_returns or gid not in self.address_source:
                self._imprint_discovery(row)

    def _complete_returns(self):
        if not self.live_sharing_enabled:return super()._complete_returns()
        # Direct emit imprints are the publication witness. Do not rescan the
        # archive or manufacture an association/return/release for publication.
        # Genuine operation returns continue through the inherited protocol.

    def _publish_s_capacity(self,row):
        d=row['data'];recipe=d['recipe']
        if not recipe or set(recipe)!={'S'}:return
        units=recipe.replace('S','1')
        if units in self.counters:return
        # Each prefix is the actual original primitive transition, never a
        # generated path, host count increment, or a claimed operation result.
        for i in range(1,len(recipe)+1):
            path=self.paths.get(recipe[:i]);info=self._shared_transition(path) if path is not None else None
            if info is None or info[0]!='S':raise ValueError('Capacity requires original S transition')
        self.counters[units]=self.emit('counter',units,{'units':units,'path':row['gid'],'recipe':recipe})
        for r in tuple(self.paths):self._compress_one(r)

    def _drain_arrivals(self):
        before=self.ordered_observed
        super()._drain_arrivals()
        if self.live_sharing_enabled:
            for row in self.archives['paths'][before:self.ordered_observed]:self._publish_s_capacity(row)

    def _shape_split(self,g,capacity=None,components=None):
        prior=set(self.coordinate_contexts) if self.live_sharing_enabled and capacity==1 else None
        shape=super()._shape_split(g,capacity=capacity,components=components)
        # Genesis is the existing I explorer. The first NEW earned child uses
        # the already witnessed S role; no change to earlier cohort histories.
        if prior is not None and shape in self.coordinate_contexts and shape not in prior:
            self.coordinate_contexts[shape][0]['first']='S'
        return shape

    def _live_birth(self):
        if not self.live_sharing_enabled:return
        if not all(k in self.roles for k in ('split','I','S')):return
        # Open existing counter-backed constructor as soon as it is eligible.
        # The ordered master counter is left alone; no duplicate capacity.
        for units,counter in tuple(self.counters.items()):
            if not units or ('shape_splits',canonical(['coordinate-first-capacity',counter])) in self.keys:continue
            self._shape_split(counter,capacity=len(units))
            break

    def _workspace_pass(self,local_paths=False):
        if self.live_sharing_enabled and local_paths:self._live_birth()
        return super()._workspace_pass(local_paths=local_paths)

    def _local_opportunity(self):
        if not self.live_sharing_enabled:return
        self._live_birth()
        if not self.learning_open_shapes:return
        # Same existing coordinate and reciprocal learning passes on ordinary
        # non-orientation ticks. No master reset, no extra event or target.
        self._coordinate_pass()
        self._learning_capacity_pass()

    def _cycle_tick(self):
        before=len(self.archives['work'])
        super()._cycle_tick()
        if self.live_sharing_enabled and not any(r['data'].get('kind')=='orientation_visit' for r in self.archives['work'][before:]):
            self._local_opportunity()

    def _branch_tick(self):
        super()._branch_tick()
        self._local_opportunity()

    def _pair_tick(self):
        super()._pair_tick()
        if not getattr(self,'operational_catchup',False):self._local_opportunity()

ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage86_live_sharing_archive.json')
UI_VERSION='EIE Foundation v0.6-stage86 (witnessed capacity and live sharing)'
EMERGENCE_RULES += '123. Stage 86: preserve master I/S order but register original pure S capacity at observation, use the existing earned constructor and local passes without waiting for master-cycle completion. The first newly earned one-unit child starts with witnessed S. Direct original imprints replace synthetic coverage lifecycles; actual returns and witness validation remain. This is supplied scheduling/connectivity, not a new mathematical law.\n'

# Stage 87: permanent natural primitive identities and shared counter owners.
Stage86Engine=Engine
_stage86_validate=validate_event
REF_FIELDS.update(('primitive_ray_owner','primitive_ray_orientation','primitive_ray_role',
                   'primitive_ray_execution','primitive_ray_previous'))

def validate_event(command,args):
    if command=='primitive-wabbits-enable':
        if args:raise ValueError('Use primitive-wabbits-enable')
    else:_stage86_validate(command,args)

class Engine(Stage86Engine):
    def __init__(self,*args,**kwargs):
        self.primitive_wabbits_enabled=False
        self.primitive_rays={};self.primitive_order=deque()
        self.counter_wabbit_owners={};self.counter_workspace_owners=set()
        super().__init__(*args,**kwargs)

    def event(self,command,args):
        if command!='primitive-wabbits-enable':return super().event(command,args)
        validate_event(command,args)
        if not self.live_sharing_enabled or self.primitive_wabbits_enabled:
            raise ValueError('Requires unupgraded Stage 86')
        self.emit('events',str(len(self.archives['events'])),{'command':command,'args':args})
        self.primitive_wabbits_enabled=True
        # Reuse natural zero-path identities from actual I turns. The root
        # path #1 is distinct from the Genesis master plane #2.
        for row in self.archives['orientations']:
            d=row['data'];owner=d['path'];origin=self._existing(owner)['data']
            if any(origin['state'][1:]) or origin['state'][0]!=d['orientation']:
                raise ValueError('Primitive ray requires witnessed oriented zero')
            self.primitive_rays[owner]={'origin':owner,'orientation':row['gid'],'path':owner,'previous':None}
            self.primitive_order.append(owner)
        for shape in self.learning_open_shapes:self._register_counter_owner(shape)

    def _open_zero(self,key,**details):
        # The terminal token of a newly earned counter inherits the previous
        # counter's actual persistent identity, not a duplicate workspace.
        # The inherited constructor still records the same master and anchors.
        if self.primitive_wabbits_enabled:
            counter=details.get('shape_witness');token=details.get('capacity_resource')
            if counter is not None and token is not None:
                row=self._existing(counter)
                if row['family']=='counter' and row['data']['path']==token:
                    units=row['data']['units'];prior=self.counters.get(units[:-1]) if units else None
                    if len(units)>1 and prior in self.counter_wabbit_owners:
                        details['parent_zn']=self.counter_wabbit_owners[prior]
        return super()._open_zero(key,**details)

    def _register_counter_owner(self,shape):
        d=self._existing(shape)['data'];counter=d.get('coordinate_counter')
        if counter is None:return
        cd=self._existing(counter)['data'];tokens=d['capacity_resources'];slots=d['shape_slots']
        if not tokens or len(tokens)!=len(slots) or tokens[-1]!=cd['path']:
            raise ValueError('Counter owner requires original terminal token')
        # Count one is the already existing positive primitive Wabbit.
        # Its one-position workspace is not a sixth primitive identity.
        owner=self.paths[''] if cd['units']=='1' else slots[-1]
        self.counter_wabbit_owners.setdefault(counter,owner)
        self.counter_workspace_owners.update(slots)

    def _inherit_learning(self,shape):
        super()._inherit_learning(shape)
        if self.primitive_wabbits_enabled:self._register_counter_owner(shape)

    def _birth_next(self,slot):
        if self.primitive_wabbits_enabled and slot in self.counter_workspace_owners:
            ld=self._existing(self.learning_lineage[slot])['data']
            if self.counter_wabbit_owners.get(ld['learning_counter'])!=slot:
                # Workspace slots still perform coordinate and expression work.
                # Do not strand existing continuation or recovery obligations.
                if not self.execution_pending.get(slot) and slot not in self.spring_continuations:
                    return None
            elif not self.operational_catchup and slot not in self.spring_continuations and not self.execution_pending.get(slot):
                # Begin the new counter owner's first independent spring at its
                # own witnessed terminal path, rather than replaying Genesis.
                token=ld['learning_token'];seen=self.birth_offered.setdefault(slot,set())
                witness=self.walk_edges.get((slot,token))
                if token not in seen and witness is not None and self._shared_transition(token) is not None:
                    seen.add(token);self.upgrade_readers.setdefault(token,set()).add(slot)
                    return token,'walker',slot,witness
        return super()._birth_next(slot)

    def _primitive_ray_opportunity(self):
        if not self.primitive_wabbits_enabled or not self.primitive_order or 'S' not in self.roles:return
        if getattr(self,'operational_catchup',False):return
        owner=self.primitive_order[0];self.primitive_order.rotate(-1)
        c=self.primitive_rays[owner]
        if owner in self.zero_active:return
        before=c['path'];p=self._existing(before)['data'];recipe=p['recipe']+'S'
        known=recipe in self.paths
        result,state=self.walk(recipe)
        proof=self._shared_transition(result)
        if proof is None or proof[0]!='S' or proof[1]!=before or state[0]!=p['state'][0]:
            raise ValueError('Primitive ray transition witness mismatch')
        g=self.emit('work',canonical(['primitive-ray',owner,result]),{
            'kind':'primitive_ray_progress','path':result,'source_paths':[before,result],
            'state':list(state),'primitive_ray_owner':owner,
            'primitive_ray_orientation':c['orientation'],'primitive_ray_role':self.roles['S'],
            'primitive_ray_execution':proof[2],'primitive_ray_previous':c['previous'],
            'recalled':known})
        c['path']=result;c['previous']=g
        # Direct reference to the actual path, never a second path record.
        self.sheet_local_returns.setdefault(owner,{}).setdefault(result,[])
        self._walk_edge(owner,result,g)
        self._drain_arrivals();self._live_birth()

    def _cycle_tick(self):
        super()._cycle_tick();self._primitive_ray_opportunity()
    def _branch_tick(self):
        super()._branch_tick();self._primitive_ray_opportunity()
    def _pair_tick(self):
        super()._pair_tick();self._primitive_ray_opportunity()

ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage88_result_lookup_archive.json')
UI_VERSION='EIE Foundation v0.6-stage88 (result-only numeric archive)'
EMERGENCE_RULES += '124. Stage 87: four permanent natural zero-path identities advance their witnessed directional S rays in rotation alongside the existing Genesis scheduler. Each progress record references the actual path and execution, shared by original imprint. Count one belongs to the original positive ray; later counter owners are first terminal-token learning identities. Auxiliary slots remain expression workspaces and old continuation/recovery obligations survive. Supplied scheduling, no new mathematical law.\n'

# UI-only paging, with a disk-backed text view for long diagnostic output.
import contextlib
import tempfile
import shutil

PHONE_HELP={
'quick': '''EIE — phone guide
help all — all commands; next / prev to browse
help lookup / help work / help debug / help files
run 1 — explore one work slice, auto-save
status — compact progress
wabbits — primitive and earned counter owners
wabbit 0 — Genesis sheet
wabbit P+ — positive ray
wabbit Z1 — positive primitive after count one is earned
wabbit #5 — exact archive address
0 / 1 / i — number archive
0 all — result records, paged
related 0 — separate linked information
archive paths — witnessed paths
who 22 — full record, paged
next / prev — change page
page 8 — set rows (4..80)
export test.txt — save current view
save / exit — save / leave''',
'lookup': '''READ-ONLY LOOKUP — examples
Number lookups show witnessed result placements only.
related 0 — separate operand/reference investigation
related 0 operands — input participation
related 0 all / related 0 raw — broad linked records.
0 / 1 / -2 / i / 2+3i — numbers
0+ / i0 / -0 / -i0 — exact oriented zero
0 all — witnessed result IDs, paged
0 raw — full witnessed result records, paged
0 summary / 0 paths / 0 expressions / 0 evidence
related 0 operands — input participation (not results)
0 slots / 0 roles / 0 tangents / 0 divisions
0 differences / 0 groups
related 0 approaches / related 0 notation
0 primitives / 0 visits / 0 feedback
related 0 deadlocks / related 0 wanted
routes S — recorded numeric placement
wabbits / wabbits all — primitive and counter owners
wabbits learning — earned counter owners (includes Z1)
wabbits workspaces — auxiliary learning slots
wabbits context — all contextual ZN records
wabbits audit — publication audit
wabbits 1 500 — contextual archive IDs in range
wabbit 0 — Genesis
wabbit P+ / Pi / P- / P-i — permanent ray identities
wabbit Z1 / wabbit 1 — positive primitive, count one
wabbit #1 / wabbit Z#1 — exact archive address
wabbit Z1 -14 +14 — linked ID window
wabbit Z1 -14 -14 — same before/after widths
wabbit Z1 full — direct and reciprocal references
wabbit Z1 inherited — shared original records
wabbit Z1 roles — available shared roles
wabbit Z1 raw — full legacy character sheet
archive — populated families and counts
archive families — all family names
archive paths — latest paths
archive all 1 14 — archive address range
archive roles 1 500 — family in range
show / show paths — families / records
who 22 — full original record
zero 2 / zn 2 / recall 2 / recall 2 5 — legacy views
search recipe=S — character search
master / master raw — Genesis compact / legacy
traversals / patterns / discovery 22 / first-discoveries
status / status full / role-status / zero-status / backlog
next / prev / first / last / page 8 — page controls
export test.txt — write full current view; new file only
# = archive address; Z1 = earned count, not an ID.
P+ and Z1 refer to the same owner after count one.''',
'work': '''EXPLORATION — work commands save automatically
run 1 / explore 1 — work budget 1..256, not a target
run — default 64, can be heavy on phones
catchup 1 — existing backlog processing
role-work 1 / expression-work 1 / shape-work 1
want — list requests (read-only)
want 4 / want SS — register request, not a discovery
slot — list slots (read-only)
slot SS I 7 — manual investigation, Z is empty
zero-open [family] — open contextual workspace
zn-open 5 [family] — open from witnessed origin
zero-bind SLOT ID / zero-release SLOT / zero-reuse ID
zero-work 1 — existing zero work
shape-split ID / shape-merge SHAPE / shape-join SHAPE
shape-evaluate SHAPE
shape-apply SHAPE ROLE_SLOT OPERAND_SLOT [OPERAND_SLOT ...]
role-apply ROLE_ID INPUT_ID [INPUT_ID ...]
Manual commands use archive IDs, not count aliases.''',
'files': '''FILES AND VERIFICATION
save — commit archive
replay — independent exact rebuild (RAM intensive)
receipt / verify-receipt PATH — checkpoint verification
recover-preview FILE — read-only recovery preview
version / rules — build and emergence contract
exit / quit — leave
COMMAND-LINE FLAGS (outside EIE prompt)
--startup 0..256 (default 0 in Stage 88)
--archive FILE / --import-archive OLD (new destination)
--recovery-import FILE / --once / --legacy-status
--version / --rules / --recover-preview FILE
--repair-scan / --repair-expand ID
--repair-work N [--retry] / --repair-export NEW
--archive-check [--deep] / --archive-resync
Keep JSON, receipt and sidecars together.'''}

def startup_budget():
    if '--startup' not in sys.argv:return 0
    i=sys.argv.index('--startup')
    if i+1==len(sys.argv):raise ValueError('Use --startup 0..256')
    n=int(sys.argv[i+1])
    if not 0<=n<=256:raise ValueError('Use --startup 0..256')
    return n

_Stage86Browser=ArchiveBrowser
class ArchiveBrowser(_Stage86Browser):
    def __init__(self,e):
        super().__init__(e);self.textfile=None;self.offsets=[0];self.text_page=0
    def _close_text(self):
        if self.textfile is not None:self.textfile.close();self.textfile=None
    def _set(self,title,rows,last=False):
        self._close_text();super()._set(title,rows,last)
    def _text(self,title,fn):
        self._close_text();self.textfile=tempfile.TemporaryFile(mode='w+t',encoding='utf-8')
        try:
            with contextlib.redirect_stdout(self.textfile):fn()
            self.textfile.flush();self.offsets=[0];self.text_page=0;self.title=title;self._text_show()
        except Exception:self._close_text();raise
    def _text_show(self):
        f=self.textfile;f.seek(self.offsets[self.text_page]);lines=[]
        for _ in range(self.PAGE):
            line=f.readline(68)
            if not line:break
            lines.append(line.rstrip('\n'))
        end=f.tell();more=bool(f.read(1));f.seek(end)
        if more and len(self.offsets)==self.text_page+1:self.offsets.append(end)
        print(f'{self.title} | page {self.text_page+1} | next / prev')
        for line in lines:print(line)
        if not more:print('END')
    def _primitive_aliases(self):
        names={'0+':'p+','i0':'pi','-0':'p-','-i0':'p-i'}
        return {names[self.e._existing(c['origin'])['data']['state'][0]]:g for g,c in self.e.primitive_rays.items()}
    def _counter_aliases(self):
        return {len(self.e._existing(c)['data']['units']):g for c,g in self.e.counter_wabbit_owners.items()}
    def _id(self,text):
        return int(text.lower().removeprefix('z#').lstrip('#'))
    def _owner(self,text):
        t=text.lower()
        if t in ('0','z0'):return self.e.master_identity
        if t in self._primitive_aliases():return self._primitive_aliases()[t]
        if t.startswith(('#','z#')):return self._id(t)
        n=t.removeprefix('z')
        if n.isdigit():
            g=self._counter_aliases().get(int(n))
            if g is not None:return g
            raise ValueError(f'Z{n} not earned; use wabbits; # means archive address')
        raise ValueError('Use wabbit 0, wabbit P+, wabbit Z1, or wabbit #5')
    def _tag(self,g):
        if g==self.e.master_identity:return f'Z0 / #{g}'
        for alias,owner in self._primitive_aliases().items():
            if owner==g:return f'Z1/P+ / #{g}' if alias=='p+' and self._counter_aliases().get(1)==g else f'{alias.upper()} / #{g}'
        for n,owner in self._counter_aliases().items():
            if owner==g:return f'Z{n} / #{g}'
        return f'Z#{g}' if self.e._existing(g)['family']=='zn' else f'#{g}'
    def _line(self,g):
        e=self.e;r=e._existing(g);d=r['data'];f=r['family']
        if g in e.primitive_rays and self.title in ('Primitive and counter Wabbits','Earned counter Wabbits'):
            p=e._existing(e.primitive_rays[g]['path'])['data'];label=f"ray now {display(p['state'])} | {p['recipe'] or 'Z0'}"
        elif f=='counter':label=f"count {len(d['units'])} | {d['recipe'] or 'Z0'} | path #{d['path']}"
        elif f=='paths':label=f"{d['recipe'] or 'Z0'} -> {display(d['state'])}"
        elif f=='relations':
            vals=[display(e._existing(q)['data']['state']) for q in d.get('operand_paths',[]) if q is not None]
            q=d.get('result_path');label=d['kind']+': '+', '.join(vals)+((' -> '+display(e._existing(q)['data']['state'])) if q else '')
        elif f=='roles':label=f"{d['name']} | witness #{d['evidence']}"
        elif f=='zn':
            ld=e.learning_lineage.get(g);label='contextual workspace'
            if ld:
                cd=e._existing(e._existing(ld)['data']['learning_counter'])['data'];label=('counter owner' if g in e.counter_wabbit_owners.values() else 'auxiliary workspace')+f" | count {len(cd['units'])}"
        elif f=='work' and d.get('kind')=='primitive_ray_progress':label=f"{self._tag(d['primitive_ray_owner'])} -> path #{d['path']}"
        else:label=str(d.get('recipe',d.get('name',d.get('kind',d.get('mode','')))))
        print(f'{self._tag(g)} | {f} | {label[:100]}')
    def _owner_sheet(self,g):
        e=self.e;r=e._existing(g);local=e.sheet_master_returns if g==e.master_identity else e.sheet_local_returns.get(g,{})
        print(f'{self._tag(g)} | {r["family"]} | {len(local)} direct resources')
        if g==e.master_identity:
            print(f'Genesis | live library | completed cycles: {len(e.archives["cycles"])}')
            print(f'Master phase {len(e.ordered_units)} S | turn {e.ordered_turn or "root"}')
        elif g in e.primitive_rays:
            c=e.primitive_rays[g];p=e._existing(c['path'])['data']
            print(f'Permanent S explorer | origin #{c["origin"]} | orientation #{c["orientation"]}')
            print(f'Working path #{c["path"]}: {p["recipe"] or "Z0"} -> {display(p["state"])}')
            print(f'Last progress: {c["previous"] or "not started"}')
            for counter,owner in e.counter_wabbit_owners.items():
                if owner==g:print(f'Earned counter #{counter} | units {e._existing(counter)["data"]["units"]}')
        elif g in e.learning_lineage:
            ld=e._existing(e.learning_lineage[g])['data'];cd=e._existing(ld['learning_counter'])['data']
            print(('Counter Wabbit' if g in e.counter_wabbit_owners.values() else 'Auxiliary workspace')+f' | count {len(cd["units"])} | counter #{ld["learning_counter"]}')
            print(f'Workspace #{ld["learning_shape"]} | token #{ld["learning_token"]} | lineage #{e.learning_lineage[g]}')
            print(f'Parent: {self._tag(e._birth_parent(g))} | live master #{e.master_identity}')
            c=e.spring_continuations.get(g)
            if c:
                p=e._existing(c['path'])['data'];print(f'Working path #{c["path"]}: {p["recipe"]} -> {display(p["state"])}')
            else:
                for q in e.coordinate_contexts.get(ld['learning_shape'],()):
                    if q['slot']==g:
                        p=e._existing(q['path'])['data'];print(f'Coordinate path #{q["path"]}: {p["recipe"] or "Z0"} -> {display(p["state"])}');break
            candidate=e._continuation_candidate(g)
            if candidate:print(f'Checkpoint: path #{candidate[0]}, return #{candidate[2]}')
        else:print('Archive resource, not an earned counter Wabbit.')
        print(f'Live master #{e.master_identity} | wabbit #{g} roles / inherited / full')
        self._set('Direct resource records',sorted(local))
    def command(self,parts):
        cmd=parts[0].lower();e=self.e;args=parts[1:]
        if cmd in ('next','prev','first','last','page'):
            if cmd=='page':
                if len(args)!=1 or not 4<=int(args[0])<=80:raise ValueError('Use page 8 (4..80)')
                self.PAGE=int(args[0]);self.pos=0;self.offsets=[0];self.text_page=0
            elif self.textfile:
                if cmd=='next':self.text_page=min(self.text_page+1,len(self.offsets)-1)
                elif cmd=='prev':self.text_page=max(0,self.text_page-1)
                elif cmd=='first':self.text_page=0
                else:
                    f=self.textfile;f.seek(0);self.offsets=[0]
                    while True:
                        for _ in range(self.PAGE):
                            if not f.readline(68):break
                        pos=f.tell()
                        if not f.read(1):break
                        self.offsets.append(pos);f.seek(pos)
                    self.text_page=len(self.offsets)-1
            else:
                if cmd=='next':self.pos+=self.PAGE
                elif cmd=='prev':self.pos-=self.PAGE
                elif cmd=='first':self.pos=0
                else:self.pos=max(0,len(self.rows)-1)
            if self.textfile:self._text_show()
            else:self._page()
            return
        if cmd=='wabbits':
            prim=[e.master_identity,*e.primitive_rays];owners=list(self._counter_aliases().values())
            if not args or args==['all']:self._set('Primitive and counter Wabbits',list(dict.fromkeys(prim+owners)));return
            if args==['learning']:self._set('Earned counter Wabbits',owners);return
            if args==['workspaces']:self._set('Auxiliary learning workspaces',sorted(set(e.learning_lineage)-set(owners)));return
            if args==['context']:self._set('Contextual ZN records', [r['gid'] for r in e.archives['zn']]);return
            if args==['audit']:self._text('Publication audit',lambda:super(_stage87_archive_browser,self).command(parts));return
        if cmd=='wabbit':
            if not args:raise ValueError('Use wabbit 0, wabbit P+, wabbit Z1 or wabbit #5')
            g=self._owner(args[0]);r=e._existing(g);arg=args[1:];local=e.sheet_master_returns if g==e.master_identity else e.sheet_local_returns.get(g,{})
            if not arg:self._owner_sheet(g);return
            if arg==['full']:
                refs=set(local)|references(r);prev=None
                while (g,prev) in e.walk_next:prev=e.walk_next[g,prev];refs.add(prev)
                self._set('Direct and reciprocal references',sorted(q for q in refs if 0<q<=len(e.records)));return
            if arg==['inherited']:self._set('Live shared master resources',sorted(e.sheet_master_returns));return
            if arg==['roles']:self._set('Shared roles (availability, not execution)',sorted(e.roles.values()));return
            if arg==['raw']:self._text('Full original character view',lambda:print(json.dumps(e.recall_character(g),indent=2,ensure_ascii=False)));return
            if len(arg)==2:
                lo=max(1,g-abs(int(arg[0])));hi=g+abs(int(arg[1]));refs=set(local)|references(r)|{g}
                self._set(f'{self._tag(g)} linked #{lo}..#{hi}',sorted(q for q in refs if lo<=q<=hi));return
            raise ValueError('Use wabbit Z1 [full | inherited | roles | raw | -14 +14]')
        if cmd=='archive' and args==['families']:
            self._text('Archive families',lambda:print('\n'.join(f'{f}: {len(e.archives[f])}' for f in FAMILIES)));return
        if cmd=='archive' and not args:
            self._text('Archive overview',lambda:super(_stage87_archive_browser,self).command(parts));return
        super().command(parts)
    def handle(self,parts):
        cmd=parts[0].lower();args=parts[1:];e=self.e
        if cmd in ('help','?'):
            mode=args[0] if args else 'quick'
            def guide():
                if mode=='all':
                    for key in ('quick','lookup','work','files'):print(PHONE_HELP[key]+'\n')
                    debug_lookup(e,['help']);print('debug recall OWNER RESOURCE | debug primitive-wabbits')
                elif mode=='debug':debug_lookup(e,['help']);print('debug recall OWNER RESOURCE | debug primitive-wabbits')
                elif mode in PHONE_HELP:print(PHONE_HELP[mode])
                else:print('Use help all, help lookup, help work, help files, help debug')
            self._text('Help: '+mode,guide);return True
        if cmd in ('wabbit','wabbits','archive','next','prev','first','last','page'):
            self.command(parts);return True
        if cmd=='export':
            if not args:raise ValueError('Use export test.txt (new file only)')
            if self.textfile is None and not self.title:raise ValueError('Open a view before exporting')
            filename=' '.join(args)
            # Never overwrite archive, sidecar, code or previous export.
            with open(filename,'x',encoding='utf-8') as out:
                if self.textfile is not None:
                    f=self.textfile;old=f.tell();f.seek(0)
                    try:shutil.copyfileobj(f,out)
                    finally:f.seek(old)
                else:
                    with contextlib.redirect_stdout(out):
                        print(self.title)
                        for g in self.rows:self._line(g)
            print('Exported '+os.path.abspath(filename));return True
        if cmd=='status' and not args:
            print(wabbit_summary(e));print(f'Paths: {len(e.paths)} | master cycles: {len(e.archives["cycles"])} | roles: {len(e.roles)}');print('Use status full for diagnostics.');return True
        if cmd=='master' and not args:self._owner_sheet(e.master_identity);return True
        if cmd=='status' and args==['full']:
            self._text('Full status',lambda:(compact_status(e),zero_status(e),zn_status(e),print(json.dumps(role_status(e),indent=2))));return True
        if cmd=='master' and args==['raw']:
            self._text('Master raw',lambda:print(json.dumps(master_sheet(e),indent=2)));return True
        if cmd=='who' and len(args)==1:
            g=self._id(args[0]);r=e._existing(g);self._text(f'Original record #{g}',lambda:print(json.dumps(r,indent=2,ensure_ascii=False)));return True
        if cmd in ('show','traversals','patterns'):
            family=(args[0] if args else None) if cmd=='show' else ('traversals' if cmd=='traversals' else 'traversal_patterns')
            if family is None:self.command(['archive','families']);return True
            if family not in e.archives:raise ValueError('Unknown family; use archive families')
            self._set('Archive: '+family,[r['gid'] for r in e.archives[family]]);return True
        if cmd=='debug':
            if args==['primitive-wabbits']:
                self._text('Primitive Wabbit evidence',lambda:print(json.dumps({'master':e.master_identity,'primitive_rays':e.primitive_rays,'counter_owners':e.counter_wabbit_owners,'auxiliary_workspaces':sorted(set(e.learning_lineage)-set(e.counter_wabbit_owners.values()))},indent=2)));return True
            if len(args)==2 and args[0]=='family':self.command(['archive',args[1]]);return True
            self._text('Debug '+ ' '.join(args),lambda:debug_lookup(e,args));return True
        if cmd in ('role-status','zero-status','backlog','rules','first-discoveries','receipt'):
            funcs={'role-status':lambda:print(json.dumps(role_status(e),indent=2)), 'zero-status':lambda:(zero_status(e),zn_status(e)), 'backlog':lambda:print(json.dumps(backlog_status(e),indent=2)), 'rules':lambda:print(EMERGENCE_RULES),'first-discoveries':lambda:print(json.dumps(first_discoveries(e),indent=2)),'receipt':lambda:print(json.dumps(checkpoint(e.records),indent=2))}
            self._text(cmd,funcs[cmd]);return True
        if cmd in ('zero','zn','discovery') and len(args)==1:
            g=self._id(args[0]);e._existing(g)
            fn=(lambda:zero_out(e,g)) if cmd=='zero' else (lambda:historical_sheet(e,self.archive_path,g,True)) if cmd=='zn' else (lambda:historical_sheet(e,self.archive_path,g))
            self._text(cmd+' #'+str(g),lambda:print(json.dumps(fn(),indent=2)));return True
        if cmd=='recall' and len(args) in (1,2):
            ids=[self._id(x) for x in args]
            fn=(lambda:e.recall_character(ids[0])) if len(ids)==1 else (lambda:e.recall_resource(*ids))
            self._text('Recall',lambda:print(json.dumps(fn(),indent=2)));return True
        if cmd=='search' and args:
            def search_view():
                result=search_characters(e,' '.join(args))
                print(f"{len(result['matching_resources'])} matching resources; {len(result['characters'])} directly associated sheets")
                for char in result['characters']:
                    print(f"#{char['gid']} {char['family']} | resources: "+', '.join('#'+str(q) for q in char['matching_direct_resources']))
            self._text('Search',search_view);return True
        if cmd=='routes' and len(args)==1:
            recipe=args[0].upper().replace('Z','')
            if recipe not in e.paths:print('Path not yet discovered');return True
            self._text('Recorded route '+recipe,lambda:navigation(e,number_name(coordinates(e.states[recipe]))));return True
        if cmd=='recover-preview' and args:
            with open(' '.join(args),encoding='utf-8') as f:result=recover_preview(json.load(f))
            self._text('Recovery preview',lambda:print(json.dumps(result,indent=2)));return True
        if cmd in ('slot','want') and not args:
            family='slots' if cmd=='slot' else 'wanted';self._set(family,[r['gid'] for r in e.archives[family]]);return True
        # Only number lookups, not event commands. Alias oriented zero at UI.
        q={'0i':'i0','-0i':'-i0','+0':'0+'}.get(cmd,cmd)
        try:number_query(q)
        except ValueError:return False
        if len(args)>1:raise ValueError('Use NUMBER [section] or help lookup')
        if args==['all']:
            direct,linked=ArchiveIndex(e).direct(q);self._set(f'{q}: {len(direct)} direct / {len(linked)} total',sorted(linked));return True
        if args==['raw']:
            self._text(q+' raw archive',lambda:archive_all(e,q));return True
        self._text(q+' discovery archive',lambda:navigation(e,q,args[0].lower() if args else 'overview'));return True


def wabbit_summary(e):
    return (f'Records: {len(e.records):,} | primitives: {1+len(e.primitive_rays)} | '
            f'adaptive: {len(set(e.counter_wabbit_owners.values())-set(e.primitive_rays))} | earned counters: {len(e.counter_wabbit_owners)} | contextual ZN: {len(e.archives["zn"])}')

# Stage 88: read-only typed result index, separate from broad provenance lookup.
_stage87_number_navigation = navigation
_stage87_archive_browser = ArchiveBrowser
_RESULT_FIELDS = {
    'orientations': ('path',), 'counter': ('path',), 'plane': ('path',),
    'path_index': ('path',), 'compressions': ('path',), 'operands_all': ('path',),
    'relations': ('result_path','remainder_path'),
    'addition_routes': ('target_path',), 'products': ('path',),
    'expression_slots': ('target_path',), 'repeat_observations': ('target_path',),
    'tangents': ('path',), 'divisions': ('quotient_path','remainder_path'),
    'differences': ('change_path',), 'groups': ('path',),
    'feedback': ('path',), 'visits': ('path',),
}
_RESULT_SECTIONS = {
    'paths':'paths','orientations':'roles','counter':'roles','plane':'roles',
    'roles':'roles','operators':'roles','addition_routes':'expressions',
    'products':'expressions','expression_slots':'expressions',
    'repeat_observations':'expressions','tangents':'tangents',
    'divisions':'divisions','differences':'differences','groups':'groups',
    'primitives':'primitives','visits':'visits','feedback':'feedback',
    'path_index':'evidence','compressions':'evidence','operands_all':'evidence', 'slots':'slots',
}
_RELATION_SECTIONS = {'addition':'expressions','subtraction':'expressions',
    'multiplication':'expressions','division':'divisions','remainder':'divisions',
    'inverse_split':'divisions','repeat':'expressions','slot':'slots',
    'tangent':'tangents','difference':'differences','group':'groups',
    'cancellation':'expressions'}

def numeric_result_records(e,text):
    xy,orientation=number_query(text)
    def state_match(state):
        return coordinates(state)==xy and (orientation is None or state[0]==orientation)
    paths={r['gid'] for r in e.archives['paths'] if state_match(r['data']['state'])}
    found=set(paths)
    for family,fields in _RESULT_FIELDS.items():
        for r in e.archives[family]:
            d=r['data']
            if family=='relations' and d.get('kind') in ('approach','deadlock'):continue
            if any(type(d.get(k)) is int and d[k] in paths for k in fields):found.add(r['gid'])
    for r in e.archives['primitives']:
        if state_match(r['data']['after']):found.add(r['gid'])
    for r in e.archives['slots']:
        if any(c.get('path') in paths for c in r['data']['closures']):found.add(r['gid'])
    for r in e.archives['roles']:
        if r['data'].get('evidence') in found:found.add(r['gid'])
    for r in e.archives['operators']:
        if r['data'].get('witness') in found:found.add(r['gid'])
    return paths,sorted(found)

def numeric_result_line(e,r):
    d=r['data'];f=r['family']
    def val(g):
        if g is None:return 'unresolved'
        return number_name(coordinates(e.records[g-1]['data']['state']))
    if f=='relations':
        k=d['kind'];op={'addition':' + ','subtraction':' - ','multiplication':' * ','division':' / '}.get(k,', ')
        expr=op.join(val(g) for g in d['operand_paths'])
        line=f'{k}: {expr} -> {val(d.get("result_path"))}'
        if d.get('remainder_path') is not None:line+=' | remainder '+val(d['remainder_path'])
        return line+' | '+(d.get('expanded_recipe') or d.get('result_recipe') or 'Z0')
    if f=='paths':return (d['recipe'] or 'Z0')+' -> '+display(d['state'])
    if f=='primitives':return d['action']+' '+display(d['before'])+' -> '+display(d['after'])
    if f=='roles':return d['name']+' | witness #'+str(d['evidence'])
    if f=='operators':return d['symbol']+' | witness #'+str(d['witness'])
    if f=='slots':return 'Witnessed closure | inspect who '+str(r['gid'])
    fields=_RESULT_FIELDS.get(f,())
    ids=[d[k] for k in fields if type(d.get(k)) is int]
    return (d.get('recipe') or d.get('notation') or d.get('kind') or f)+' | '+', '.join('#'+str(g)+' -> '+val(g) for g in ids)

def navigation(e,text,section='overview'):
    if section in ('operands','approaches','deadlocks','notation','wanted'):
        print('Not a result view. Use related '+text+' '+section+' to inspect this information.');return
    paths,ids=numeric_result_records(e,text)
    if section in ('all','raw'):
        print(f'{text} | {len(ids)} witnessed result records')
        for g in ids:
            r=e.records[g-1];print(json.dumps(r,ensure_ascii=False,indent=2) if section=='raw' else f'#{g} | '+numeric_result_line(e,r))
        return
    groups={k:[] for k in ('paths','expressions','slots','roles','tangents','divisions','differences','groups','primitives','visits','feedback','evidence')}
    for g in ids:
        r=e.records[g-1];f=r['family']
        k=_RELATION_SECTIONS.get(r['data'].get('kind')) if f=='relations' else _RESULT_SECTIONS.get(f)
        if k in groups:groups[k].append(r)
    print(f'{text} | RESULT ARCHIVE | {len(paths)} recorded S/I paths')
    if not paths:print('No witnessed arrival at this placement.')
    print('Sections: '+', '.join(k+' '+str(len(v)) for k,v in groups.items() if v))
    if section=='summary':return
    if section not in groups and section!='overview':raise ValueError('Unknown section; use help lookup')
    for k in groups if section=='overview' else (section,):
        rows=groups[k]
        if not rows:
            if section!='overview':print('No witnessed results in this section.')
            continue
        print('\n'+k.upper()+' ('+str(len(rows))+')')
        for r in rows:print(f'  #{r["gid"]} {numeric_result_line(e,r)}')
    print('Results only. Use related '+text+' for input/reference matches; who ID for evidence.')

class ArchiveBrowser(_stage87_archive_browser):
    def handle(self,parts):
        cmd=parts[0].lower();args=parts[1:];e=self.e
        if cmd=='related':
            if not 1<=len(args)<=2:raise ValueError('Use related 0 [operands | all | raw]')
            q={'0i':'i0','-0i':'-i0','+0':'0+'}.get(args[0].lower(),args[0].lower())
            number_query(q);section=args[1].lower() if len(args)==2 else 'overview'
            if section=='all':
                direct,linked=ArchiveIndex(e).direct(q);self._set('Related '+q+' (not result-only)',sorted(linked));return True
            self._text('Related '+q+' (not result-only)',lambda:archive_all(e,q) if section=='raw' else _stage87_number_navigation(e,q,section));return True
        q={'0i':'i0','-0i':'-i0','+0':'0+'}.get(cmd,cmd)
        try:number_query(q)
        except ValueError:return super().handle(parts)
        if len(args)>1:raise ValueError('Use NUMBER [section] or help lookup')
        section=args[0].lower() if args else 'overview'
        if section=='all':
            paths,ids=numeric_result_records(e,q);self._set(q+' witnessed result records',ids);return True
        self._text(q+' result archive',lambda:navigation(e,q,section));return True

EMERGENCE_RULES += '125. Stage 88 changes only numeric readout: witnessed output placement determines inclusion; operand/reference lookup is explicit related. Original record identities, shared master/character indexes and exploration are unchanged.\n'

# Stage 89: read-only unified archive and explored-state index.
# All groupings are display queries over existing records. No new engine event,
# derived mathematical law, persistent record or discovery scheduler.
ARCHIVE=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eie_foundation_v0_6_stage89_unified_archive.json')
UI_VERSION='EIE Foundation v0.6-stage89 (unified archive and explored state)'
BUILD_VERSION='EIE-foundation-v0.6-stage89-unified-archive'
_Stage88Browser=ArchiveBrowser
_stage88_results=numeric_result_records
_stage88_line=numeric_result_line

# Explicit output fields only. A workspace's root/anchor is not its result.
_VIEW_OUTPUTS={
    'splitters':('path',), 'mergers':('path',),
    'shape_merges':('result_path',), 'shape_applications':('application_outputs',),
    'role_applications':('application_outputs',), 'recursive_expressions':('path',),
    'provisional_resolutions':('path',), 'expression_visits':('path',),
    'coordinate_executions':('coordinate_path',), 'constructor_transitions':('spring_path',),
    'operational_patterns':('operation_outputs',), 'core_observations':('core_outputs',),
    'core_witnesses':('core_outputs',), 'traversals':('traversal_outputs',),
    'nested_reuses':('application_outputs',),
}
_VIEW_GROUPS={
    'expressions':('relations','addition_routes','products','divisions','expression_slots','repeat_observations','recursive_expressions','provisional_resolutions'),
    'paths':('paths',),
    'shapes':('splitters','mergers','shape_splits','shape_merges','shape_trials','shape_composites','shape_composite_reuses','core_splits','core_merges'),
    'coordinates':('plane','orientations','counter','coordinate_executions','shared_locations'),
    'roles':('roles','operators'),
    'operands':('operands_all','witnessed_operand_admissions','role_values'),
    'recipes':('paths','path_index','compressions'),
    'patterns':('repeat_observations','traversal_patterns','pattern_candidates','pattern_confirmations','operational_patterns','core_patterns','route_comparisons','groups'),
    'operations':('operators','role_applications','shape_applications','nested_reuses','operational_patterns','core_functions','core_witnesses','operational_primitive_uses','recursive_splitter_uses','recursive_merger_uses'),
    'symbolic':('roles','operators','role_values','slots','expression_slots','shape_splits','shape_merges','shape_trials','shape_applications','recursive_expressions','nested_reuses','nested_candidates','provisional_expressions','provisional_resolutions','expression_imports','expression_visits','expression_links','expression_cycles'),
    'concepts':('roles','operators','core_functions','core_patterns','operational_patterns','pattern_confirmations','shared_locations','compressions'),
    'calculus':(),
    'complex':('paths','plane','orientations','relations','products','divisions','recursive_expressions','provisional_resolutions','tangents','differences','groups','role_applications','shape_applications'),
    'evidence':('primitives','traversals','core_observations','core_witnesses','feedback','visits','expression_visits','constructor_transitions','path_index'),
}
# Categories overlap deliberately; IDs remain original.
_VIEW_ALIASES={'expression':'expressions','concept':'concepts','emerged':'concepts','operand':'operands','pattern':'patterns','recipe':'recipes','operation':'operations','role':'roles','shape':'shapes','path':'paths','symbol':'symbolic','symbols':'symbolic','coordinate':'coordinates','indexes':'index','indices':'index'}
_PLANE_ALIASES={'+':'0+','0+':'0+','+0':'0+','i':'i0','+i':'i0','i0':'i0','0i':'i0','-':'-0','-0':'-0','-i':'-i0','-i0':'-i0','-0i':'-i0'}
_PLANE_NAMES={'0+':'+','i0':'i','-0':'-','-i0':'-i'}

def _view_num(q):
    return {'0i':'i0','-0i':'-i0','+0':'0+'}.get(q.lower(),q.lower())

def _view_ids(d,fields):
    for k in fields:
        v=d.get(k)
        if type(v) is int:yield v
        elif isinstance(v,(list,tuple)):
            yield from (q for q in v if type(q) is int)

def unified_results(e,q=None,orientation=None):
    # Plane-wide queries use the same typed result test in one scan, rather
    # than rescanning the entire archive for every coordinate on the plane.
    xy,orient=number_query(q) if q is not None else (None,orientation)
    def state_match(state):
        return (xy is None or coordinates(state)==xy) and (orient is None or state[0]==orient)
    paths={r['gid'] for r in e.archives['paths'] if state_match(r['data']['state'])}
    found=set(paths)
    for family,fields in _RESULT_FIELDS.items():
        for r in e.archives[family]:
            d=r['data']
            if family=='relations' and d.get('kind') in ('approach','deadlock'):continue
            if any(g in paths for g in _view_ids(d,fields)):found.add(r['gid'])
    for r in e.archives['primitives']:
        if state_match(r['data']['after']):found.add(r['gid'])
    for r in e.archives['slots']:
        if any(c.get('path') in paths for c in r['data']['closures']):found.add(r['gid'])
    for family,fields in _VIEW_OUTPUTS.items():
        for r in e.archives[family]:
            if any(g in paths for g in _view_ids(r['data'],fields)):found.add(r['gid'])
    for r in e.archives['shape_splits']:
        d=r['data']
        # Literal path split only; a capacity-only blank workspace is not a
        # shape at numeric zero merely because its constructor has a root.
        if not d.get('capacity_resources') and d.get('path') in paths and d.get('segments'):
            found.add(r['gid'])
    # Pattern occurrences point to explicit outputs, not arbitrary inputs.
    for family,fields in (('core_patterns',('core_first','core_repeat')),('traversal_patterns',('pattern_first','pattern_repeat'))):
        for r in e.archives[family]:
            if any(g in found for g in _view_ids(r['data'],fields)):found.add(r['gid'])
    for r in e.archives['route_comparisons']:
        if any(g in paths for g in _view_ids(r['data'],('route_long','route_short'))):found.add(r['gid'])
    # Shared location is an explicitly recorded placement, not its anchor.
    for r in e.archives['shared_locations']:
        d=r['data'];bank=d.get('coordinate_units')
        if isinstance(bank,list) and len(bank)==4 and all(isinstance(x,str) for x in bank):
            if (xy is None or coordinates(('0+',*bank))==xy) and (orient is None or orient in (d.get('i_orientation'),d.get('s_orientation'))):found.add(r['gid'])
    for r in e.archives['roles']:
        if r['data'].get('evidence') in found:found.add(r['gid'])
    for r in e.archives['operators']:
        if r['data'].get('witness') in found:found.add(r['gid'])
    return paths,sorted(found)

def _view_line(e,r):
    d=r['data'];f=r['family']
    if f in ('paths','relations','roles','operators','primitives') or f in _RESULT_FIELDS:
        try:return _stage88_line(e,r)
        except (KeyError,TypeError,IndexError,AttributeError):pass
    if f=='core_patterns' or f=='traversal_patterns':return str(d.get('kind','pattern'))+' | recurring witness; generality not implied'
    if f=='role_values':return f"{d.get('kind','symbol')} | {d.get('value','')}"
    if f=='shape_splits':
        slots=d.get('shape_slots',());parts=d.get('shape_components',());label=' '.join('u' if not p else '#'+str(p) for p in parts)
        return f"{len(slots)} positions | {label} | {d.get('kind','')}"
    if f=='shape_merges' and not d.get('result_path'):
        return 'Structural closure; no numeric result | '+str(d.get('kind',''))
    if f=='counter':return 'count '+str(len(d.get('units','')))+' | '+str(d.get('recipe','') or 'Z0')
    outs=[g for g in _view_ids(d,_VIEW_OUTPUTS.get(f,())) if 0<g<=len(e.records) and e._existing(g)['family']=='paths']
    label=str(d.get('name') or d.get('kind') or d.get('recipe') or d.get('mode') or r['key'])
    role=d.get('applied_role') or d.get('operation_role') or d.get('core_role')
    if type(role) is int and 0<role<=len(e.records):label+=' | '+str(e._existing(role)['data'].get('name','#'+str(role)))
    if outs:label+=' | output '+', '.join('#'+str(g)+' '+display(e._existing(g)['data']['state']) for g in outs)
    return label

def _view_print(e,ids):
    for g in ids:
        r=e._existing(g);print(f'#{g} | {r["family"]} | {_view_line(e,r)}')

def _view_category(e,name,ids=None):
    families=_VIEW_GROUPS[name]
    if ids is None:rows=sorted(r['gid'] for f in families for r in e.archives[f])
    else:rows=[g for g in ids if e._existing(g)['family'] in families]
    if name=='expressions':
        # Relations that merely compare or request are not arithmetic results.
        rows=[g for g in rows if e._existing(g)['family']!='relations' or e._existing(g)['data'].get('kind') in ('addition','subtraction','multiplication','division','remainder','repeat','inverse_split','cancellation')]
    return rows

def _view_placements(e,orientation=None):
    rows={}
    for r in e.archives['paths']:
        st=r['data']['state']
        if orientation is not None and st[0]!=orientation:continue
        xy=coordinates(st);item=rows.setdefault(xy,{'count':0,'first':r['gid'],'orientations':set()})
        item['count']+=1;item['orientations'].add(st[0])
    return rows

def _view_plane_stats(e,orientation):
    paths=[r for r in e.archives['paths'] if r['data']['state'][0]==orientation]
    coords={coordinates(r['data']['state']) for r in paths}
    return len(paths),len(coords)

def _view_plane(e,orientation,full=False):
    rows=_view_placements(e,orientation)
    count=sum(v['count'] for v in rows.values())
    print(f'PLANE {_PLANE_NAMES[orientation]} [{orientation}] | {count} paths | {len(rows)} placements')
    print('Plane = current orientation, not coordinate sign. Mixed placements may occur on several planes.')
    # A geometric ray is distinct from the current heading of a path.
    all_places=_view_placements(e)
    axis={xy:v for xy,v in all_places.items() if (xy[0]>0 and xy[1]==0 if orientation=='0+' else xy[0]==0 and xy[1]>0 if orientation=='i0' else xy[0]<0 and xy[1]==0 if orientation=='-0' else xy[0]==0 and xy[1]<0)}
    print('Axis/ray placements (any heading): '+str(len(axis)))
    for xy,v in sorted(axis.items()):print(f'  {number_name(xy)} | {v["count"]} paths | first #{v["first"]}')
    print('ORIENTATION PLACEMENTS')
    if not rows:print('No recorded paths.');return
    for xy,v in sorted(rows.items()):print(f'{number_name(xy)} | {v["count"]} paths | first #{v["first"]}')
    paths,ids=unified_results(e,orientation=orientation)
    print('ORIENTATION RESULT SECTIONS: '+', '.join(k+' '+str(len(_view_category(e,k,ids))) for k in ('expressions','paths','shapes','coordinates','roles')))
    _view_groups(e,ids,full,plane=True)
    print(f'Use plane {_PLANE_NAMES[orientation]} all for all typed results; type a number for its exact archive.')

def _view_state(e,archive_path,full=False):
    p=_view_placements(e);oriented={(coordinates(r['data']['state']),r['data']['state'][0]) for r in e.archives['paths']}
    print(UI_VERSION);print('Archive: '+str(archive_path));print(wabbit_summary(e))
    print(f'{len(e.paths)} recipes | {len(p)} distinct placements | {len(oriented)} oriented placements')
    print(f'Roles: {len(e.roles)} | master cycles: {len(e.archives["cycles"])} | published resources: {len(e.sheet_master_returns)}')
    print(f'Master phase: {len(e.ordered_units)} S | turn {e.ordered_turn or "root"} | stage {e.ordered_stage} | lane {e.ordered_lane}')
    print('PLANES (orientation; counts can overlap by placement)')
    for orient in DIRECTIONS:
        paths,places=_view_plane_stats(e,orient);print(f'  {_PLANE_NAMES[orient]} [{orient}] | {paths} paths | {places} placements')
    if p:
        xs=[x for x,y in p];ys=[y for x,y in p];print(f'Recorded bounds: real {min(xs)}..{max(xs)} | imaginary {min(ys)}..{max(ys)}')
        print('Bounds do not imply all intermediate coordinates are explored.')
        axes={'zero':0,'+':0,'i':0,'-':0,'-i':0,'mixed':0}
        for x,y in p:
            key='mixed' if x and y else '+' if x>0 else '-' if x<0 else 'i' if y>0 else '-i' if y<0 else 'zero';axes[key]+=1
        print('Distinct coordinate regions: '+', '.join(f'{k} {v}' for k,v in axes.items()))
    print('PRIMITIVE FRONTIERS')
    for owner,c in e.primitive_rays.items():
        r=e._existing(c['path']);print(f'  #{owner} -> #{r["gid"]} {r["data"]["recipe"] or "Z0"} | {display(r["data"]["state"])}')
    print('ADAPTIVE FRONTIERS')
    for counter,owner in e.counter_wabbit_owners.items():
        if owner in e.primitive_rays:continue
        c=e.spring_continuations.get(owner);path=c['path'] if c else None
        if path is None:
            ld=e.learning_lineage.get(owner)
            if ld:
                shape=e._existing(ld)['data']['learning_shape']
                path=next((q['path'] for q in e.coordinate_contexts.get(shape,()) if q['slot']==owner),None)
        name='Z'+str(len(e._existing(counter)['data']['units']))
        if path is None:print(f'  {name} / #{owner} | no working path recorded')
        else:
            d=e._existing(path)['data'];print(f'  {name} / #{owner} -> #{path} {d["recipe"] or "Z0"} | {display(d["state"])}')
    if e.records:
        print(f'Current archive head: #{e.records[-1]["gid"]}');print('Hash: '+e.records[-1]['hash'])
    if full:
        print('\nALL RECORDED PLACEMENTS')
        for xy,v in sorted(p.items()):print(f'{number_name(xy)} | {v["count"]} paths | '+', '.join(o for o in DIRECTIONS if o in v['orientations'])+f' | first #{v["first"]}')
        print('\nALL ARCHIVE FAMILIES');print('\n'.join(f'{f}: {len(e.archives[f])}' for f in FAMILIES))
    print('Read-only snapshot; no discovery run. export state.txt saves this view.')

def _view_groups(e,ids,full=False,plane=False):
    shown=set()
    if not _view_category(e,'expressions',ids):print('Expressions: none witnessed yet.')
    categories=('expressions','paths','shapes','coordinates','roles')
    if full:categories+=('operands','patterns','operations','symbolic','recipes','evidence')
    for name in categories:
        matches=[g for g in _view_category(e,name,ids) if g not in shown]
        if matches:
            print(f'\n{name.upper()} ({len(matches)})');_view_print(e,matches);shown.update(matches)
    extra=[g for g in ids if g not in shown]
    if extra and full:print(f'\nOTHER RESULT EVIDENCE ({len(extra)})');_view_print(e,extra)
    elif extra:print(f'\n{len(extra)} additional result/evidence records | add all for full view.')
    print('Shared transformation roles: '+str(len(e.roles))+' | roles index / wabbit 0 roles')
    if full:
        print('SHARED ROLES (available globally, not claimed as results here)')
        _view_print(e,sorted(e.roles.values()))

def _view_number(e,q,mode='overview'):
    paths,ids=unified_results(e,q)
    print(f'{q} | RESULT ARCHIVE | {len(paths)} paths | {len(ids)} result/evidence records')
    if not paths:print('No witnessed arrival at this placement.')
    if mode=='raw':
        for g in ids:print(json.dumps(e._existing(g),ensure_ascii=False,indent=2))
        return
    print('Sections: '+', '.join(k+' '+str(len(_view_category(e,k,ids))) for k in ('expressions','paths','shapes','coordinates','roles')))
    if mode=='summary':
        for name in ('operands','patterns','operations','symbolic','recipes','evidence'):
            print(f'{name}: {len(_view_category(e,name,ids))}')
        return
    _view_groups(e,ids,mode=='all')
    print(f'Use {q} all for complete typed result view + shared roles; {q} raw for exact result records; related {q} for operand/reference participation.')

class ArchiveBrowser(_Stage88Browser):
    def _unified_index(self,full=False):
        e=self.e;print('EIE INDEX | original records; overlapping categories')
        print('state / state all | planes | + | plane i | number / number all')
        print('Each category: NAME index for whole category; NAME NUMBER for exact result subset.')
        for name,families in _VIEW_GROUPS.items():
            count=len(_view_category(e,name)) if name=='expressions' else sum(len(e.archives[f]) for f in families)
            print(f'{name} index | {count} records')
        print('wabbit index | persistent owners; wabbits workspaces | auxiliary slots')
        print('calculus index | no dedicated calculus result family in this build')
        print('archive families | raw family names; who 22 | exact record; export view.txt')
        if full:
            print('\nALL ARCHIVE FAMILIES (including bookkeeping)')
            for f in FAMILIES:print(f'{f}: {len(e.archives[f])}')
    def handle(self,parts):
        e=self.e;cmd=parts[0].lower();args=[a.lower() for a in parts[1:]]
        if cmd=='emerged' and args and args[0]=='concepts':return self.handle(['concepts',*parts[2:]])
        if (cmd=='all' and args==['index']) or (cmd=='index' and args in ([],['all'])):
            self._text('Unified archive index',lambda:self._unified_index(bool(args)));return True
        if cmd=='index' and len(args)==1:return self.handle([args[0],'index'])
        if cmd in ('wabbit','wabbits') and args==['index']:return super().handle(['wabbits'])
        if cmd in ('state','explored','overview') and args in ([],['all']):
            self._text('Current explored state',lambda:_view_state(e,getattr(self,'archive_path','(in memory)'),args==['all']));return True
        if cmd=='planes' or (cmd=='plane' and args in ([],['index'])):
            if cmd=='planes' and args not in ([],['all'],['index']):raise ValueError('Use planes or planes all')
            def planes_view():
                for orient in DIRECTIONS:
                    if args==['all']:_view_plane(e,orient,True)
                    else:
                        n,p=_view_plane_stats(e,orient);print(f'{_PLANE_NAMES[orient]} [{orient}] | {n} paths | {p} placements')
                print('Use plane + / plane i / plane - / plane -i; add all for complete typed results.')
            self._text('Explored planes',planes_view);return True
        if cmd=='plane' or cmd in ('+','-','+i') or (cmd in ('i','-i') and args and args[0]=='plane'):
            if cmd=='plane':
                if not args or args[0] not in _PLANE_ALIASES:raise ValueError('Use plane +, plane i, plane -, plane -i')
                orient=_PLANE_ALIASES[args[0]];rest=args[1:]
            else:orient=_PLANE_ALIASES[cmd];rest=args[1:] if args and args[0]=='plane' else args
            if rest not in ([],['all']):raise ValueError('Use plane + [all]')
            self._text('Plane '+_PLANE_NAMES[orient],lambda:_view_plane(e,orient,rest==['all']));return True
        cat=_VIEW_ALIASES.get(cmd,cmd)
        if cat in _VIEW_GROUPS and (args or cmd not in ('patterns',)):
            if len(args)>2 or (len(args)==2 and args[1]!='all'):raise ValueError('Use '+cat+' index or '+cat+' NUMBER [all]')
            target=args[0] if args else 'index'
            def cat_view():
                if cat=='calculus':print('No dedicated witnessed calculus result family in this build. No calculus result inferred.');return
                if target in ('index','all'):
                    ids=_view_category(e,cat);print(f'{cat.upper()} INDEX | {len(ids)} original records');print('Includes candidates/observations where recorded; availability is not proof of execution.');_view_print(e,ids)
                else:
                    q=_view_num(target);paths,ids=unified_results(e,q);rows=_view_category(e,cat,ids)
                    print(f'{cat.upper()} | {q} | {len(rows)} witnessed-result-linked records');_view_print(e,rows)
                    if cat=='operands':print('For expressions using this input, use related '+q+' operands.')
                    if not rows:print('No matching witnessed records.')
            self._text(cat+' '+target,cat_view);return True
        q=_view_num(cmd)
        try:number_query(q)
        except ValueError:return super().handle(parts)
        if len(args)>1:raise ValueError('Use NUMBER [all | raw | section]')
        mode=args[0] if args else 'overview'
        if mode in ('overview','all','raw','summary'):
            def number_view():
                if cmd in ('i','-i') and mode in ('overview','all'):
                    # Numeric result and plane are intentionally separate.
                    n,p=_view_plane_stats(e,_PLANE_ALIASES[cmd]);print(f'PLANE {cmd}: {n} paths | {p} placements | plane {cmd} all')
                    print('Exact numeric result follows; plane summary is separate.')
                _view_number(e,q,mode)
            self._text(q+' result archive',number_view);return True
        if mode in _VIEW_GROUPS:return self.handle([mode,q])
        return super().handle(parts)

_NEW_GUIDE='''UNIFIED ARCHIVE — read-only, no exploration
0 / 1 / i / -2 / 2+3i — result archive with expressions, paths, shapes, coordinates and roles
0 all — complete paged result archive plus separately labelled shared roles
0 raw — exact original result records (JSON)
0 summary — counts only
0+ / i0 / -0 / -i0 — oriented zero
+ / - — plane coordinates; + all / - all — complete typed results in plane
i / -i — numeric result plus separately labelled plane summary
plane i / plane -i / plane + / plane - — oriented-plane coordinate list
plane i all — complete typed results, paths and available roles for that orientation
planes / planes all — all four planes, counts / complete result views
state / state all — current archive head, explored bounds, frontiers, placements and family counts
index / all index — available categories / complete category and family index
complex index / complex 2 — complex-plane records / exact placement subset
symbolic index / symbolic 2 — symbolic records / witnessed result subset
concepts index / emerged concepts — earned roles and observed concepts
operands index / operands 2 — original operand records for that placement
patterns index / patterns 2 — recorded patterns / result-linked subset
recipes index / recipes 2 — original paths and compressions
operations index / operations 2 — recorded operations / result-linked subset
calculus index / calculus 2 — explicit no-results notice until supported
shapes index / shapes 2 — structural shape records (not inferred geometry)
roles index / roles 2 — transformation roles / witnessed-result-linked roles
wabbit index — permanent and earned counter owners
related 0 — separate input/reference participation; not result archive
next / prev / first / last / page 8 — paging, no phone scrollback required
export state.txt — export complete current view (new file only)
'''
PHONE_HELP['quick']=_NEW_GUIDE+ '\n'+PHONE_HELP['quick']
PHONE_HELP['lookup']=_NEW_GUIDE+'\n'+PHONE_HELP['lookup']
PHONE_HELP['files']=PHONE_HELP['files'].replace('Stage 88','Stage 89')
EMERGENCE_RULES += '126. Stage 89 changes read-only archive presentation only: explicit typed output placement, specialised family indexes, orientation plane snapshots and current explored-state views. No event, engine rule or record format changed.\n'

if __name__=='__main__':
    main()
