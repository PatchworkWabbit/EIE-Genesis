# Wabbit Quest 41 · Reunion and native Wave 4 replay

1 January 2027 · Shared Stage 48 journal · Local experiment

- [Wave 3 portal transcript](Wave03-Reunion.txt) includes the player's Master research tick and verified save. Local folder prefixes were replaced and line endings normalized. The terminal capture retains its original encoding artifacts.
- [Wave 4 printout](Wave04-Native-Replay.txt) is the original diagnostic output. Numeric rows show wave, Wabbits, proofs, capacity slots, role reuse records, verification and state fingerprint. The final row is the reopened journal. Counter lists new operations.
- The trace below comes from a separate repeat on a temporary copy of the same native starting state. It is not a continuation of the player's live save. No new request, job, quest or Tea Party was submitted. Existing queued work and previously logged requests remain part of the baseline. The portal's master.tick(4) operates in a separate research archive. Only shared48.journal was copied for this native experiment.

## Capacity accounting

The native publish rule raises workspace capacity to the length of a newly published blank word when it exceeds the current capacity. This happened three times through E operations, adding 127 + 288 + 431 = 846 slots. The recorded event label is split workspace capacity, but the producing operation was E in all three cases. The separate rule for newly published nonzero whole quantities released another 12 individual slots. Total 151 + 846 + 12 = 1009. This is engine capacity, not a measurement of physical RAM or a claim that the Wabbits rewrote the rule.

Repeated runs reproduced the same endpoints. No claim is made about other histories, integrated game waves or automatic Tea Party activity.

## Event printout

```text
Start 3 f75d8da2 151
counter releases slot T6405 151->152 (+1) H5082 actor=counter.16 op=C inputs=T6397
counter releases slot T6438 152->153 (+1) H5182 actor=18 op=M inputs=T306,T1
counter releases slot T6443 153->154 (+1) H5214 actor=36 op=M inputs=T626,T1
counter releases slot T6452 154->155 (+1) H5227 actor=72 op=M inputs=T640,T1
counter releases slot T6462 155->156 (+1) H5257 actor=24 op=M inputs=T787,T1
counter releases slot T6475 156->157 (+1) H5290 actor=30 op=M inputs=T917,T1
counter releases slot T6478 157->158 (+1) H5301 actor=900 op=M inputs=T1042,T1
counter releases slot T6484 158->159 (+1) H5313 actor=1800 op=M inputs=T1050,T1
counter releases slot T6516 159->160 (+1) H5424 actor=54 op=M inputs=T1712,T1
counter releases slot T6747 160->161 (+1) H6339 actor=z171 op=E inputs=T6746
split workspace capacity T7040 161->288 (+127) H6518 actor=z181 op=E inputs=T7039
split workspace capacity T7046 288->576 (+288) H6524 actor=z183 op=E inputs=T7045
counter releases slot T7517 576->577 (+1) H6777 actor=z1005 op=E inputs=T7516
split workspace capacity T7520 577->1008 (+431) H6779 actor=z192 op=E inputs=T7519
counter releases slot T8756 1008->1009 (+1) H7398 actor=0 op=E inputs=T8755
End 4 b1a46e5d 1009 verified True new requests 0
```

## Reproduction

From the Build 41 launcher folder with the matching closed Reunion save, use the bundled family loader and a temporary copy. No save is written to the original.

```python
import family_runtime as f, shutil, tempfile
f.install()
from master_library import core
with tempfile.TemporaryDirectory() as td:
 e=core('48').GameGenesis.load(shutil.copy('reunion/shared48.journal',td))
 n=len(e.events); r=len(e.request_log); before=len(e.capacity)
 print('Start',e.wave,e.state_hash(),before)
 e.run(1)
 for kind,w,k,size in [x for x in e.events[n:] if x[0] in ('counter releases slot','split workspace capacity')]:
  proof=e.chain_terms.get(k)
  detail=''
  if type(proof)==int:
   row=e.proofs[proof];op,ids=row[2]
   detail=f'H{proof} actor={row[1]} op={op} inputs='+','.join(f'T{i}' for i in ids)
  else: detail=str(proof)[:100]
  print(f'{kind} T{k} {before}->{size} (+{size-before}) {detail}')
  before=size
 print('End',e.wave,e.state_hash(),len(e.capacity),'verified',e.verify()[0],'new requests',len(e.request_log)-r)
```
