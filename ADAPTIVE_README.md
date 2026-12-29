# Wabbit Multiworld Librarium v0.12 — Adaptive Exchange

Additive local research release. All v0.11 files are unchanged. EIE48.5 Chronicler and the five historical cores remain standalone. The new scheduler is a supplied host-side coordination layer, not an emerged native mathematical operation or a trained model.

## Start
Extract the entire ZIP into a new writable directory. Enter `Librarium`. On Termux prefer an internal storage folder for SQLite. Back up your existing data before migrating it; bundled data is the reference seed, not your live phone journal. Stop all other writers using that data folder. No API key is required. Python 3.9+ standard library.

```
python adaptive_exchange.py tick --budget 12
python adaptive_exchange.py status
python adaptive_exchange.py history native:0
python adaptive_exchange.py history role:architect
python adaptive_exchange.py verify
```

A tick first refreshes the original Universal Exchange, then checks readers in a rotating order and attempts up to the requested number of compatible candidate/reader pairs. The maximum is 64 attempts per tick (not a population limit); each tick checks at most 512 reader identities by default and remembers its place. This is not a real-time deadline. Large archives and original verification may be expensive. An empty tick need not mean the entire catalogue is exhausted if more readers or candidates remain to be indexed.

```
python -u adaptive_exchange.py watch --interval 30 --budget 12
```

Or use the existing local web application with the scheduler in the same process:

```
python -u adaptive_exchange.py serve --interval 30 --budget 12
```

Open http://127.0.0.1:8768/ (existing /network and /workshop pages). The adaptive scheduler has CLI status/history; no new dashboard is added. Ctrl+C stops the foreground process. Do not run a separate watch, master server, or other native writer against the same data. `--data PATH` precedes the subcommand. `--no-legacy` disables the v0.11 automatic original-module import adapters. `--include-language` opts into publication of reviewed Babel lessons (sticky for the local archive). Never teach or publish secrets. No public service, remote sync, Android background service or GitHub upload is enabled.

## Adoption contract
1. Index supported shared events; verify exact source witnesses.
2. Group SIP witnesses by identical program, not endpoint, so replay at new endpoints does not create another candidate for that same program.
3. Match a candidate to a registered reader using the supplied role compatibility policy. All readers can still inspect the full universal catalogue manually; this policy only chooses automatic trials.
4. For SIP, check earlier local actions for the exact program. If already known, record the prior witness without repeating movement. Otherwise preview from the reader's actual current mini workspace, execute through the native Stage 48 kernel and verify the resulting witness. This advances the logical mini workspace, not its native ancestor or the master journal. SIP adoption and its receipt commit together in the same workspace SQLite transaction. The original exchange publishes resulting witnesses on the next refresh.
5. Specialists use supported existing adapters to cast all pages of reviewed operational spells, reconstruct vision rasters, translate taught lessons, retest approved game releases or replay animation recipes. These tests do not automatically deploy a game feature, play an animation, invent language or modify original specialist code. Native snapshot records and unhandled categories remain available as references rather than invented applications.
6. Persist applied, already_known, unresolved, reference_only or failed states and per-reader progress. Distinguish adapter execution from demonstrated benefit. No speedup, backlog reduction, or ordinary native Hole is inferred from a replay.

Inspect a failed record with history; retry only an intact failed receipt using its exact semantic ID:

```
python adaptive_exchange.py retry native:0 'sip:FULL_HASH_FROM_HISTORY'
```

Retry retains the previous failure in a hash-checked history. Other adapters may have already recorded an idempotent read/import receipt if interrupted; they are not part of the same cross-database atomic transaction as the adaptive receipt. Run verify and inspect history after interruption. The scheduler does not automatically retry failed records or repeat completed trials. `verify` checks candidate semantics, hashes, source references, underlying workspace chains and exchange receipt links; hashes are corruption checks, not authentication or deletion protection.

## Regression
`python TEST_ADAPTIVE.py` and `python TEST_ADAPTIVE_RECOVERY.py` operate on temporary copies. The first used a fresh one-wave master, 214 native identities plus 22 specialist roles, five distinct supported candidate events, and a 32-attempt budget. It recorded 270 applied outcomes plus one already-known skip across 236 readers, with no failed outcomes in that fixture. A subsequent refresh added endpoint-specific witnesses but no duplicate SIP program candidate; repeat tick/reopen performed no extra trials. Master hash unchanged; receipt tamper rejected. The second test injected a failed action, retried it, enabled language publication after earlier indexing, replayed an original animation through the periodic scheduler, and verified retained receipts and unchanged master state.

## Remaining research
This is automatic matching by supplied policy and exact-program novelty, not independently learned selection or proof that a program improves an actual game task. No automatic ordinary native exploration, dynamic goal discovery, arbitrary generated Python, cross-device replication or all-specialist adoption into internal private engines is implemented. The Studio 0.10 asset gap remains. Next: explicit task goals, compare alternative verified programs with equal budgets, track measured outcomes, and use evidence to refine matching. Preserve all original work and test before publishing.
