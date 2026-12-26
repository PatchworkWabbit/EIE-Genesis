EIE Genesis CORE v0.39.0 — Research39 Tangent Signposts
Complete standalone engine; optional Game39 browser viewer

Keep Research38 and earlier folders/journals intact. Extract into a new folder.
The default Research39 journal is eie_genesis_core_v0_39_tangents.journal.
No previous source or journal needed. Do not run viewer and CLI concurrently
on the same journal. Research38 journal migration is not implemented.

Termux (inside extracted folder):
  termux-wake-lock
  python -u EIE39_Tangent_Core.py 2>&1 | tee core39_$(date +%y%m%d_%H%M%S).txt
Optional browser:
  python -u EIE39_Game39_view.py --key 2>&1 | tee game39_$(date +%y%m%d_%H%M%S).txt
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

RESEARCH39 — TANGENT SIGNPOSTS
/tangent help
/tangent status
/tangent mark MOVEMENT_JOB    Pause an unfinished registered movement; preserve prefix.
/tangent claim SIGNPOST ACTOR  Claim suffix at exact checkpoint and heading.
/tangent auto on              Enable evidence-triggered retries and aftermath.
/tangent auto off             Disable automatic retries/aftermath, retain markers.
>> tangent status             Native bypass, no live API.
Browser research command field: mark JOB, claim SIGNPOST ACTOR, auto on/off.
Use actual job IDs and born wabbit names (human and llm are aliases).
Example at fresh Z0 (before advancing any wave):
  /game start
  /continuity move human T16
  /tangent mark 0
  /continuity budget chunk 1
  /game wave
  /tangent status
  /game wave
  /tangent status
This is a controlled experiment: automatic selection depends on actual available
actors, matching checkpoints and evidence. Do not expect fixed witness IDs if
budgets, prior history or commands differ.

Automatic signposts record native unresolved movement tickets and blocked
continuous jobs. Actual trace crossings are retained; automatic claiming needs
a nonreserved ordinary native actor with an owned term currently at that exact
state. A new matching witness/shortcut, sufficient formerly insufficient shared
capacity, or a reduced chunk budget can enable retry. An unchanged failed
proposal is not repeatedly retried by the signpost scheduler. Existing recovery
lanes continue independently. An alternate actor's success resolves the signpost,
not necessarily the original owner-specific recovery ticket.

Recursive relief: /continuity handoff ACTOR home (or P/T target) can be used
on a successor's unfinished continuous movement after it has reached the
checkpoint. Tangent status displays all transferred job links. Each successor
uses witnessed navigation. Aftermath attempts native K compression on completed
continuous movement terms once; failed attempts remain records, not discoveries.
No position overwrite, no preloaded answer tables. All proofs still go through
the inherited verifier and Z0 registry. Research report includes tangent status.
The LLM can read tangent_status and request tangent_claim for its own identity
with a public decision note. Native terminal, reports and field notes retained.

LIMITS: bounded scans (128 tickets and 512 proofs per wave; 12 signposts per
wave), current-position-only automatic claiming, no automatic remote signpost
recruitment, no general arbitrary symbolic construction signposts, no automatic
conflict discovery outside inherited explicit movement handoffs. Aftermath is a
single compression attempt, not a universal exploration engine. Replay uses
recorded requests/waves; prior-format journals are not migrated. See TEST_RESULTS.
