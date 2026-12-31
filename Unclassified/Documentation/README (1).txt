EIE Genesis CORE v0.41.0 / Stage 41 / Research41 Connected Radar
Complete standalone engine + optional Game41 browser viewer

Extract into its own folder. No older engine, journal, installer or third-party
package is required. Research40 is unchanged. This version has a new journal
format and default filename: eie_genesis_core_v0_41_connected_radar.journal.
Do not run two processes against the same journal. No API key is needed offline.

TERMUX
  termux-wake-lock
  python -u EIE41_Connected_Core.py 2>&1 | tee core41_$(date +%y%m%d_%H%M%S).txt
Optional browser:
  python -u EIE41_Game41_view.py --key 2>&1 | tee game41_$(date +%y%m%d_%H%M%S).txt
  Open http://127.0.0.1:8765. Omit --key for offline play.

FIRST RUN
/game start
/game wave
/radar status
>> debug verify
/game wave
>> radar status
/ report commands: use /report research all 0 save (no space after slash).
Use /radar help, /continuity help, /research help, /tangent help and /game tutorial.
All earlier commands remain. IDs are archive-dependent.

NEW CONNECTED RADAR
/radar auto on                    enable automatic scan and frame-recall assignments
/radar budget 4                   scan/frame processing allowance (1..16)
/radar balance on                 demand-driven pair materialization + FIFO lane
/radar balance off                inherited generation, no extra FIFO lane
/radar lane frontier 96           additional FIFO trials per wave (1..640)
/radar lane topology 8192         proof rows to index (1..32768)
/radar lane tickets 2048          additional deferred tickets indexed (1..8192)
/radar lane boundary 8            distinct helper boundary trials (1..32)
/radar lane intersection 4        intersection merge trials (1..32)
/radar lane frame_recall 1        automatic frame recall starts (1..8)
/radar frameuse human human T3006  replay a typed FRAME term (example only)
/radar frameuse human llm T3006    same via offline companion identity
/radar status                     all linked state, including connected subsection
>> operands                       native term catalogue, including FRAME references
/continuity budget ordinary 16    conservative mobile workload, range 1..640
/continuity budget deferred 24    change native deferred scan allowance, range 1..64
/continuity move ACTOR TPROGRAM    execute a published merged path (check start/heading)
The viewer research command field accepts radar lane ..., radar frameuse ..., etc.

ROTATION
Automatic scans choose the finest completed W0 lap by number of turn witnesses.
An unstarted beam sequence can adopt a finer lap, preserving prior angular proof
references. A scan already producing rays keeps the current lap consistent and
can schedule a finer successor at exact closure. Explicit lap-index requests pin
the resolution. This avoids modifying existing evidence. Fractional-valued
positive descendants have a priority recruitment lane, not preloaded values.

TOPOLOGY
Shared nodes match exact native formal-ray coordinates, not visually projected
Euclidean coordinates. The first shared non-centre point per scan pair/position
is indexed. Matching headings permit native merge of a path prefix and another
path's reciprocal prefix; endpoint is checked. A merge is not a movement witness
until executed via a native movement job. Differing headings remain observations.
Boundary investigation uses real X/M witnesses and distributed helpers. Closed
walks may retrace lines; neither area nor enclosed volume is inferred.

FRAME WORKSPACE
Completed supplied-frame experiments publish typed FRAME T references into the
same term catalogue. They carry the source recipe, relative endpoint and explicit
native anchor evidence. Any born actor can request replay; the automatic lane
selects an eligible ordinary descendant. Replay is in the existing supplied
F/FI/S frame kernel; it does not overwrite native planar position, generate a
native P witness, add mathematical workspace credits or establish independent
spatial dimensions. Generic planar C/X/M/K/E/R offers exclude FRAME records.
The actor's native anchor is a witnessed link, NOT an embedding theorem. The
experimental frame's coordinates are relative to its own supplied initial state.

BACKLOG
The extra FIFO lane consumes real queued tasks; pair materialization slows when
there is pressure. The unmaterialized stream is retained, not discarded. The
raw remaining ordered pair positions include duplicate/incompatible candidates;
not all are distinct actionable proposals. Both materialized and latent backlog
can continue growing; this release does not achieve steady-state throughput.
The /radar status connected.flow rows show queue length/head before and after,
generation requests, recovery counts, remaining streams/pair positions and lag.

TESTS
  python test_connected.py        overlapping scans, frame recall, exact replay
  python test_distinct_centres.py  distinct scan centres + actual native traversal
  python test_ordinary.py 6       ordinary default-budget run, no external API
See TEST_RESULTS.txt and logs. Tests use fresh in-memory engines or temporary
journals; no previous archive needed. Android and live API remain untested.
