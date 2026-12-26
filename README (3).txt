EIE Genesis CORE v0.43.0 / Stage 43 / Research43 Universal Reference Recall
Standalone Python 3 engine. No external dependency for local core or localhost viewer.
Based on complete Research42 source; all prior code retained except movement path selection override, version identities and bridge/report extensions. Old journals are not compatible; keep earlier files intact. This build starts from Z0 and creates eie_genesis_core_v0_43_reference_recall.journal.

TERMUX (in extracted folder):
  termux-wake-lock
  python -u EIE43_Recall_Core.py 2>&1 | tee core43_$(date +%y%m%d_%H%M%S).txt
  /game start
  >> run 3
  >> recall status
  >> recall inspect 4
  >> recall inspect T16
  /recall use human T16
  /game wave
  >> debug verify
  /report research all 0 save
  exit
For an existing journal, do not repeat /game start. Use /key for optional external API, /game llm for planning. Do not disclose credentials. >> native commands do not call the API.

VIEWER:
  python -u EIE43_Game43_view.py --key
  Open http://127.0.0.1:8765. Omit --key for offline use.
  Close other processes using the same journal first.
  In research command field: recall use human T16, recall rotate 0, recall auto on, recall budget 4. Recall status appears in the viewer; use terminal for detailed paged reference inspection. All five reports are retained.

RECALL COMMANDS:
  /recall help
  >> recall status
  >> recall inspect 4             (existing value or exact label; may list multiple terms)
  >> recall inspect T16 0         (exact TID, page 0; 24 entries per category)
  /recall use ACTOR TID           (or unambiguous value; queued for next wave)
  /recall rotate JOB              (tries next untried rotation of the source composition recipe)
  /recall auto on|off             (automatic reference consumption and recipe rotation/selection)
  /recall budget N                (1-32 request processing allowance per wave)
Use actual term and job IDs in your archive. `human`, `llm`, or an existing native wabbit ID can be selected. No new value is constructed just from its display label.

ALGORITHM:
* Incremental index retains output, input and exact movement-state references, including heading. All native proof rows retained. Structural and frame witnesses remain separate.
* Scheduled pure tasks use inherited exact witness recall; hit counts are tracked. A recall request chooses the lowest ranked known pure construction and consumes its actual peer slot through E, earning a new native witness. This is selection of an existing result, not re-execution of its entire original derivation. If a term only has structural or experimental frame evidence, explicit requests replay that evidence in the respective lane. No output is credited without the corresponding verification.
* Costs are deterministic workload proxies: (executed instructions or slots, original slots or operand arity, representation characters). For ordinary pure operations the first component is one. Recipe costs sum stage costs. These are not CPU time or total transitive proof cost.
* Movement selection uses dynamic programming over existing witnessed span substitutions with exact state/heading equality. Raw trace and actual movement are verified. It minimizes action count within those available spans, not across every hypothetical route. Raw trace reconstruction still incurs work, so action savings do not imply wall-clock speedups.
* Completed non-P recipes with identical input and exact output are ranked; the cheapest currently indexed recipe is scheduled for independent reuse. No universal law inferred from one binding. State-dependent P recipes cannot be equated by output alone.
* Stage order rotation rebinds $ to previous stage; explicit J dependencies are not silently reassigned. Operand-order reversal is a separate proposal. Blocked alternatives remain. Automatic sampling is bounded. All new state participates in the journal hash.

REPRODUCIBLE TESTS:
  python -u test_recall.py ordinary
  python -u test_recall.py controlled
  python -u test_recall.py controlled --full-replay  (expensive; timed out in local final test)
  python -u test_structural.py
  python -u test_interfaces.py
See TEST_RESULTS.txt and included logs. Research42 files remain unchanged. Android/live API, complete inherited regression coverage and large backlog scaling not verified.
