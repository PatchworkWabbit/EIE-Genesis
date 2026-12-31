EIE GENESIS CORE v0.37.0 — STAGE 37 / RESEARCH37 UNIFIED CORE
Experimental release | Wabbit Quest

FILES
  EIE37_Unified_Core.py — complete standalone core, native LLM bridge and reports
  EIE37_Game37_view.py — optional local browser viewer; requires the matching core
  TEST_RESULTS.txt — verification evidence and limitations

INSTALLATION
Extract this ZIP into its own folder. Keep Game36 and its journals intact.
Research37 uses a new journal: eie_genesis_core_v0_37_unified.journal.
It starts from Z0. Game36 journals are not compatible with this new replay format;
no migration was performed. Do not rename an old journal to the new filename.
Never run the terminal and browser against the same journal concurrently.

TERMUX (native core only; no browser, API or extra packages required)
  termux-wake-lock
  python -u EIE37_Unified_Core.py 2>&1 | tee core37_$(date +%y%m%d_%H%M%S).txt

  /game start            (once per new journal)
  /game choices
  /game choose 5         (construct a two-step program)
  /game wave
  /game status
  /key                   (optional, hidden API key prompt)
  /game llm              (optional live LLM planning; API charges may apply)
  /research help
  /report help
  >> run 1               (native engine only; no API call)
  >> debug verify
  /quit

OPTIONAL BROWSER
  termux-wake-lock
  python -u EIE37_Game37_view.py --key 2>&1 | tee game37_$(date +%y%m%d_%H%M%S).txt
Open http://127.0.0.1:8765 in Chrome. Omit --key to play offline.
Use the Research37 objectives panel and report centre. The browser calls the
same native core and uses the same report/companion bridge.

NATIVE RESEARCH COMMANDS
  /research status
  /research objective workspace on
  /research objective compression on
  /research objective program on
  /research objective package on
  /research objective recovery on
  /research home human
  /research auto llm on
  /research auto llm off
  /research goto human P123
  /research goto human T123
  /research cancel human
  /research package human T104
  /research compose human M T1697 T1697
  /research expand T104 T311
  /research expand TPACK
  /research resume 0
Use actual existing IDs from your run; these numbers are examples only.
The expand command takes either one published pack ID or two IDs (base +
positive whole count). Navigation accepts movement proof endpoints or published
coordinate terms, including heading. Reserved W0/W1 stations are not navigated.
The package command tests a split/remerge/compress/expand round trip for a
compressible movement program. Compose uses nested calls to published packages
or literal structural operands, with an existing pure operation. Inspect the
result and its P/T references before queueing E or P using actual term IDs.
  /game queue E 1697    (evaluate an existing expression)
  /game queue P 104     (execute an existing movement program)
Advance a wave to process queued research. A pending/deferred job is not proof.
All five research objectives start enabled. They add bounded work per wave;
turn an objective off using the same command with 'off'.

REPORTS
  /report adventure
  /report research all 0 save
  /report companion all 0 export
  /report technical 2 0 save
  /report conversation all 40 save
Report types: adventure, conversation, research, technical, companion.
Optional arguments: all or wave number, offset, save or export. On Termux,
save/export both write a timestamped TXT page in wabbit_reports/ beside the
journal. Browser Export requests a client-side TXT download. Reports are a
read-only interpretation; original proof records and dialogue are retained.
Companion notes are public authored explanations, not hidden model reasoning.

ZERO RULES / DESIGN BOUNDARIES
Existing structural primitives and canonicalization are retained. New research
lanes, queue selection, graph search and work budgets are supplied orchestration,
not emergent arithmetic. Distinct witnessed pure outputs credit a universal
workspace ledger once. Local attribution remains, but usable capacity is shared
by every present/future wabbit. Shared raw structural slots and credited capacity
are separate counters; neither a queued proposal nor an LLM note earns credits.
Long repetition jobs use existing M operations on witnessed chunks. A completed
alternative construction does not falsely close the original deferred R/E ticket.
Return navigation uses real movement proofs, forward or exact inverse, not a
coordinate overwrite. If no route is found in the bounded graph, it remains
searching. An arrival does not permanently freeze native exploration.

REMAINING LIMITS
Not a general unlimited structural representation. The existing materialization,
partition, nested-expression and 96-action single movement guards remain. The
resumable lane handles selected whole-count repetition cases (blank, program,
group, quantity); larger intermediate results can still defer. A constructed
528-action program is not automatically executable as a single movement. General
resumable nested evaluation and streaming movement execution remain future work.
No live API key or Android device was used in validation. Browser HTTP and report
saving tested locally, JavaScript syntax checked earlier; Android download/UI
behaviour, long-wave performance, full backward feature regression and large
backlog throughput remain unverified. Do not discard Game36.
