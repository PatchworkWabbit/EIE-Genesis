EIE Genesis CORE v0.42.0 / Stage 42 / Research42 Universal Operational Composition

Standalone engine: EIE42_Universal_Core.py
Optional viewer: EIE42_Game42_view.py (needs only matching engine).
Unzip into a fresh folder. Do not run the viewer and terminal on the same journal concurrently.
New default journal: eie_genesis_core_v0_42_universal_composition.journal
Research41 source and journals are untouched. No migration is performed.

TERMUX
  termux-wake-lock
  python -u EIE42_Universal_Core.py 2>&1 | tee core42_$(date +%y%m%d_%H%M%S).txt
VIEWER
  python -u EIE42_Game42_view.py --key
  Open http://127.0.0.1:8765 (omit --key for offline play).
  Enter 'compose build human T16 X:$ M:$' in the research command field.
  The composition panel shows active jobs, recent trials, family coverage.
  Use /key in terminal for optional live API; never paste key into chat.

TERMINAL
 /game start
 /compose help
 /compose status
 /compose auto on (default) /compose auto off
 /compose budget 32     (1..64 stages per wave; each job at most one stage)
 /compose build human T16 X:$ M:$ W:$ P:$
 /game wave             (repeat to execute next stages)
 >> compose status      (native, no API)
 /compose inspect TID   (actual typed term and source trial IDs)
 /compose resume JOB    (only blocked jobs)
 /compose recipe X:$ M:$   (creates reusable candidate recipe T ID)
 /compose run llm T16 TRECIPE
 /compose recipe CALL:$:TRECIPE W:$
 /compose compare human T16 TRECIPE TRECIPE
 /compose family TASKINDEX TASKINDEX   (same template, distinct actual task indexes)
 /report research all 0 save

Syntax: substitute real numeric T IDs for placeholders. On fresh Z0 T15 is I,
T16 is S and T6 is zero. Example selected component experiment:
 /compose build llm T16 M:$:T15 X:$ GET:$:T6 W:$ SET:J1:T6:$ M:$ P:$
Each stage references $ = previous result, @ = original input, Jn = previous
local stage output (zero-based), Tn = existing catalogue term. Nested CALL
requires a published recipe ID. Up to 32 stages per recipe, 12 levels nesting,
128 compiled stages. These are host guards, not mathematical limits.

NATIVE VS STRUCTURAL
Existing native C X M K E R P execute through the inherited engine for eligible
native inputs. A native pure recall may use an exact prior witness; a movement
requires its own native proof. Generic operations use explicit supplied typed
structural lenses, with a separate U trial ledger. A U term is NOT a native
arithmetic proof or a workspace capacity credit. F on a frame changes basis
only; W changes basis and contents via a signed permutation about the supplied
frame origin. On native programs W constructs a candidate I/program/inverse-I
conjugation; P actually executes it in the native kernel. On ordered structures
F/W rotate a structural layout, not a proven geometric embedding. GET/SET use
an earned nonnegative index. K/E can compress/restore repeated recipe stages;
CALL can reuse a recipe as an operand. Generic split/remerge preserves source
and ordered components. Unsupported combinations are blocked with reasons.
Frame-ref P is a separate replay of its supplied frame trace. It does not move
native planar coordinates. Long native P still has the inherited guard; use
Research38 continuity for longer native movement, not an invented result.

FAMILY COMPRESSION
Shared op/equality/type pattern plus explicit ordered bindings, original task
indexes retained. Exact native pure witnesses certify individual instances.
The family lane executes up to eight bindings per wave, including native recall
and new witness creation. Movement remains state dependent and is not marked
covered. This is instance-level structural compression and execution, not a
proof of universal laws. No deletion of original FIFO, deferred or distinct
proposals. The total backlog still grows. The automatic composition lane
samples type representatives and discovered operation signatures; it does not
exhaustively enumerate every object/operation combination or automatically
invent the semantics of an unknown primitive. Helpers review blocked stages;
retries are evidence/constraint triggered rather than endlessly repeating a
static mismatch. Candidate and successful recipes are both visible to all.

TESTS (offline desktop Python, standard-library only for core)
 python test_ordinary.py 3
 python test_composition.py       (7 waves; intermediate restart; optional --full-replay)
 python test_families.py
 python test_interfaces.py
See TEST_RESULTS.txt and actual run logs. No API calls, Android performance,
full inherited regression suite or arbitrary new mathematical laws verified.
