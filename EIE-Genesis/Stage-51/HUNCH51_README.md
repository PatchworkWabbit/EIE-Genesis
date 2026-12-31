# Wabbit Quest v0.31 — Alice's Hunch Protocol
EIE Genesis CORE v0.51.0 / Stage 51 / Adaptive Discovery.

## Launch
Extract the complete package in a new writable folder. `python -u START.py portal` opens the existing unified prompt. `python -u START.py` opens the browser; go to http://127.0.0.1:8774/hunch. No API key required. Stop other writers and back up the entire previous shared data folder before using `python -u START.py portal --data /absolute/path/to/copied/data`. Shared native core is still Stage 48. All previous commands remain available; Stage 51 standalone uses its own new journal format.

`python -u EIE51_Adaptive_Core.py` starts the full independent engine at Z0. `>> run 1` automatically runs the inherited Stage 50 schedule followed by the new hunch experiment and up to two native reuse jobs. Save and reload the new journal, not an old native journal. Keep `.observations.json` with the journal. Existing `>> observe` and Chronicler routes remain.

## Hunch experiments
Each round collects up to the last 256 eligible native movement Holes (2–12 action slots, non-W0/non-W1) from a fixed proof prefix. Candidate generators are supplied: group adjacent actions, delete one slot, delete a contiguous block. Empty, non-shorter and duplicate source/candidate pairs are excluded. Each policy gets a maximum of 12 trials by default, with the same candidate pool and separate prior-trial histories. Fixed policy rotates strategies. Adaptive policy explores each strategy initially and periodically, otherwise prioritizes the exact empirical smoothed acceptance fraction `(successes+1)/(attempts+2)`. All selected candidates, starting states, original and candidate traces, source proof hashes, priority scores, reasons, successes and failures are recorded. Replay reconstructs each decision from its saved proof prefix. No hunch becomes a fact on priority alone. Full endpoint state must match; intermediate traces may differ. Instruction-slot savings are not runtime or storage savings.

Native adoption only uses a candidate already present as an earned native term, excludes origin/Prime/source owners, checks the adopter's actual current state and uses existing `scheduled_work`. Receipts and hunch histories enter native deterministic state hashing. Standalone `>> hunch jobs` exposes actual proof references. No new mathematical answer table or operation added. The learned selection policy is a supplied host-side heuristic, not proof of autonomous emergence of intuition.

Shared Wonderland attaches research after the preserved native and Stage50 observation schedules. Up to two accepted adaptive candidates per tick enter the shared relation archive and are replayed by rotating specialist identities. Actual mini-workspace executions use the existing witness/receipt machinery. Every trial remains visible via `hunch history`, without exclusive knowledge ownership. Not every accepted candidate is automatically adopted. The JSON research file is written atomically on its own, but relation, execution and research writes are not one cross-store transaction; interruptions can leave a publication without an execution receipt. Native advancement is already committed before post-wave research; errors are reported as deferred. These are separate shared and standalone tests, not one world.

## Commands
- `>> hunch help` — exact syntax
- `>> hunch status` — learned priorities, attempts, acceptance, rejected candidates, saved slots
- `>> hunch history` — latest round; `>> hunch history 0` — first round (zero-based)
- `>> hunch verify` — replay decision history and evidence
- `>> hunch tick 12` — shared-world explicit experiment; allowance 1–32 per policy
- `>> hunch publications` — shared relation/execution references
- `>> hunch jobs` — standalone native job receipts
- `> M[>> hunch status; >>> hunch.status()]` — read-only shared cross-language consultation
- `>>>> learn hunch-survey M[>> hunch status; >> observe status]` — save an investigation (shared portal)

## Research boundaries
Matched trial counts are not matched CPU time, independent hold-out testing, or a general-purpose benchmark. Grouping is a strong supplied prior and likely easy to learn; report successes and failures, not claims of superiority. The fixed policy is a rotation control, not the original Stage50 scheduler exactly. Ten independent P histories, independent cross-branch theorem discovery, adaptive Mad Hatter recruitment, dedicated Archivist agents, visual inheritance and continuous self-upgrade across creative engines are future stages, not delivered in v0.31. No live LLM, Android, Windows, browser rendering or external review performed. Native additional reuse and shared mini workspaces remain distinct. See HUNCH51_REGRESSION_LOG.txt for exact test results.
