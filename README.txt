EIE Genesis CORE v0.40.0 — Research40 Wabbit Radar & Dimensional Exploration
Complete standalone engine + matching optional Game40 browser viewer

Extract into its own folder. Keep Research39 and all older files/journals.
Default archive: eie_genesis_core_v0_40_radar.journal
No earlier engine, installer, journal or third-party package is required.
Do not use CLI and browser with the same journal simultaneously.

TERMUX
  termux-wake-lock
  python -u EIE40_Radar_Core.py 2>&1 | tee core40_$(date +%y%m%d_%H%M%S).txt
Optional viewer:
  python -u EIE40_Game40_view.py --key 2>&1 | tee game40_$(date +%y%m%d_%H%M%S).txt
  Open http://127.0.0.1:8765
Omit --key for offline play. /key enters a hidden session key. Do not share keys.

FIRST GAME
/game start (only once per journal)
/game wave
/radar status
>> debug verify
/radar help
/radar budget 2
/radar auto on
/game choices, /game choose N, /game llm (optional live model), /game status
>> run 1 or /game wave advances an ordinary wave. >> radar status is offline.

RADAR
/radar scan REQUESTER ACTOR TDIAMETER [W0_LAP_INDEX]
Example from the controlled test after wave 1:
/radar scan human human T223  (4/3 in that test; check your actual terms)
/radar scan human llm T3      (diameter 2 in that test)
The diameter must be an already published positive quantity. Split/remerge
produces a radius witness; the inherited turn is also split and remerged.
Every beam has its own native step split, reconstruction, out-and-back trace
on both sides of the current heading, and turn. A scan returns to its exact
starting state. It is a radial sampling pattern, NOT a traced Euclidean circle.
The earliest W0 lap is default; the optional index chooses another completed
lap, including fractional turns. Inspect /radar status w0_laps for choices.
Choose initial scan orientation by executing an earned turn program BEFORE
requesting the scan. Scans reserve physical movement; pause before assigning
conflicting work. /radar pause SCAN and /radar resume SCAN (at exact checkpoint).
Automatic radar attempts eligible positive-valued descendants on a bounded
rotation. Diameter and angular subdivision are mandatory stages per scan.
Closed walks are indexed and queued for native ordered split/reconstruction.
A closed walk can retrace a line: it is not automatically an enclosed area.

FRAME PRIMITIVE F — SUPPLIED EXPERIMENTAL MECHANICS
/radar frame REQUESTER ACTOR TARITY
/radar frame 0 0 T50 (3 in the controlled test; inspect current term first)
/radar frameplan 0 human T18 F:0:3 S:T223 FI:0:3
The frame has earned arity 3..8 but labelled slots are supplied by the host.
F:a:b rotates two basis slots by an oriented quarter-turn; FI reverses it.
S:TID steps by the earned quantity along the active first basis slot; SI:TID
uses the reciprocal step. Axes are zero-indexed. Each action is checkpointed
per wave and separately replayed by the verifier. Default frame trial moves
in both signs of each additional slot and returns to the original frame.
Frameplan permits up to 128 actions, including non-closed experiments.
F is a new supplied primitive in this SEPARATE structural frame kernel, not a
new planar operation, not a proof of spatial independence or a discovered
third/fourth spatial dimension. Extra-slot motion is candidate evidence inside
that supplied representation; no frame records earn native proof credits.
The native W0 remains at its origin; W1 station restrictions remain.

COOPERATION AND SIGNPOSTS
/radar rescue REQUESTER ACTOR SIGNPOST
Example /radar rescue human llm 0 (existing open signpost ID required)
A remote actor uses native witnessed navigation, then claims at exact state.
Automatic rescue examines changed evidence and bounded witnessed routes.
Any born identity can be recorded as a requester; station and busy rules
restrict actual movement assignments. Player identities act via explicit
requests, not automatic recruitment. Existing succession continues to use:
/continuity handoff human home or /continuity handoff human P123
/tangent mark JOB, /tangent claim SIGNPOST ACTOR, /tangent status
/radar status shows persistent radar/measurement jobs, topology, ticket index,
frame experiments and rescue assignments. Blocked scans retain their prefix.
There is no automatic radar-to-newborn succession yet; existing Research39
movement-job recursive handoff remains available.

BROWSER AND REPORTS
Use existing research-command input with prefix radar, e.g. radar budget 4
or radar scan human human T3. Radar readout is below the tangent controls.
Reports include the radar state and separate frame experiments.
/report research all 0 save (also adventure, conversation, technical, companion)
/continuity help, /research help, /tangent help, /report help remain.

RESOURCE LIMITS
/radar budget 1..16; /continuity budget ordinary 16 for a conservative test.
Topology indexes a bounded 384 proof rows per wave; tickets 128 per wave.
Ordinary inherited scheduler still runs. Backlog may grow faster than indexing.
Blocked boundary measurements are retained, not guaranteed to retry.
Native planarity remains. Frame data is not integrated into native movement,
operational recall or Z0 mathematical witness credits. No live API or Android
performance test was conducted. See TEST_RESULTS.txt for actual evidence.
