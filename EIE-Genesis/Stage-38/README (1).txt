EIE Genesis CORE v0.38.0 — Research38 Cooperative Continuity
Complete standalone engine; optional Game38 browser viewer

Keep Research37 and earlier folders/journals intact. Extract into a new folder.
The default Research38 journal is eie_genesis_core_v0_38_continuity.journal.
No previous source or journal needed. Do not run viewer and CLI concurrently
on the same journal. Research37 journal migration is not implemented.

Termux (inside extracted folder):
  termux-wake-lock
  python -u EIE38_Continuity_Core.py 2>&1 | tee core38_$(date +%y%m%d_%H%M%S).txt
Optional browser:
  python -u EIE38_Game38_view.py --key 2>&1 | tee game38_$(date +%y%m%d_%H%M%S).txt
  Open http://127.0.0.1:8765
Omit --key for offline play. In CLI, /key enters the session key.

/game start (only once per journal), /game choices, /game choose 5,
/game wave, /game status; /game llm optionally asks live model to plan.
>> run 1, >> status, >> debug verify bypass the LLM entirely.
/continuity help, /continuity status, /research help, /report help

Host budgets (not earned mathematical facts):
/continuity budget navigation 32
/continuity budget chunk 24
/continuity budget ordinary 160
/continuity budget movement 2
/continuity budget construction 2
/continuity budget assistance 4
/continuity budget recall 4
/continuity budget deferred 24
/continuity budget search 8192
/continuity budget expansion 4
/continuity compress on
See /continuity help for accepted ranges. Keep conservative budgets on phones.

Move/build with actual published term IDs (T104 is illustrative, look up yours):
/continuity move human T104
/continuity build llm T104 X:$ M:$ K:$ E:$
/continuity rerun human 0 T104
/continuity build human T104 M:$:J0
J0 means the result of completed construction 0; $ is the preceding stage result.
Only compatible operations and known term IDs can succeed. Stages produce native
witnesses; they may block. Resume with /continuity resume build 0, or cancel.
/continuity resume move 0, /continuity cancel move 0
/continuity assist TICKET (numeric index in recovery_paths)

NEW: relief handoff when a continuous movement is unfinished:
/continuity handoff human home
/continuity handoff human P123  (substitute a real movement witness)
/continuity handoff 7 T123      (substitute born ordinary wabbit and coordinate)
A /research home or /research goto request on a busy movement owner also creates
relief automatically. Original owner waits at the witnessed prefix. First eligible
new native birth (not W0/W1, a player, infrastructure without an owned term or
already reserved relief) is assigned in birth order after the request. Then the
original travels to its new target; the relief must navigate to the checkpoint
before executing the exact unfinished suffix. If a route is unavailable it stays
searching. The original and successor have separate identities/witnesses. No
position copying or invented proof. Limited to registered continuous moves;
arbitrary unfinished autonomous exploration and automatic remote job detection
are not yet covered. No dedicated reassignment/cancellation workflow for relief
requests yet; avoid manually retargeting the relief while it is en route.
In browser use the research command field without the /continuity prefix.

Reports retain all five categories; e.g. /report research all 0 save
The research report contains continuity job and relief status. Companion field
notes are public authored annotations, not private reasoning or proof.

Limits: see TEST_RESULTS.txt. Host limits remain; long programs execute in
bounded chunks, not unlimited materialization. API costs apply only when used.
