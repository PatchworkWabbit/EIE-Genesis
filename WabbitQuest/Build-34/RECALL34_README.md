# Wabbit Quest 34 — Wabbit Laboratory Recall (first upgrade tranche)

Based on complete WabbitQuest33.zip. Fresh seed only; no user live journal is included. Shared Stage48 and independent Stage51 source unchanged. Original package members retained; previous versions of changed files in prior_v33/. The historical research engine's pool/verification logic is unchanged, so old Hunch history remains replayable. No external API required.

## Live run evidence / upgrade register (2026-12-31)

| Priority | Wabbit / owner | Observed issue | Upgrade | State |
|---|---|---|---|---|
| P0 | Librarian + Curiosity | H16 had a linked response but fell outside the last 256 eligible proofs; H1429 could be followed up | Source-specific historical candidate generation | Implemented; fresh two-wave H16 regression passed |
| P0 | Scribe + Babel | Hunch history printed 19,846-line session log, screen scrollback lost | Compact 12-row pages, filters, full trial trace on demand | Implemented; pagination and outcome-filter checks passed; hole/actor filters added after initial integration test |
| P0 | Sensory + Librarian | Missing private observation review | Trusted local portal `>> sensory review ID`; no public/browser/LLM registration | Implemented; private review and direct-route rejection tests passed |
| P0 | Babel | Unicode console errors on Windows | Explicit UTF-8 output in launcher | Implemented; Windows verification outstanding |
| P1 | Alice + Architect + Librarian | H3404 nine-to-seven slots, accepted adaptive trial index 8; fixed trials 5 and 11 | Derived deduplicated accepted recipe catalogue with source provenance and exact target-state replay | Implemented; source replay passed; cross-context reuse/generalization and normal native adoption outstanding |
| P1 | Curiosity + Librarian | Repeated equivalent research requests across Wabbits, terminal investigated state after one attempt | Collective recall with equivalence checks, explicit unresolved state and continuing alternate trials | Planned |
| P1 | Architect + Mad Hatter | Repeated assemblies and fixed 2-slot solo limit | Reuse validated assemblies, recursive delegation, earned workload allowance, dependency-aware scheduling | Planned |
| P1 | Architect + Sensory | Snapshot lacks RAM/GPU/load; machine receipt not allocation policy | Observe host resources safely, use real bounded adaptive scheduler | Planned |
| P1 | Counter, Spinner, Architect | Growing queue 66,051 offers; 320 failed/deferred trials | Fair scheduling, distinguish failure/defer, measure throughput, retain W0 and earned slots | Planned |
| P2 | Compression Wabbits + Architect | H1830 72-to-39 actions; remaining repeated moves | Iterative substitution with termination, original provenance and complete-state checks | Planned |
| P2 | Anima + Da Vinci | Media metadata only; no semantic interpretation | Evidence-grounded media analysis and retained visual recipes, independent rendering budget | Planned |
| P2 | P researchers | P-frame investigation via supplied policy | Independent frame experiments and ordinary-exploration verification | Planned |

## Commands

`>> hunch history` — latest round, first page of 12 summary records.
`>> hunch history 2 adaptive block-delete accepted` — zero-based round 2 (wave 3), adaptive accepted block-deletion records.
`>> hunch history 2 hole=H3404 actor=counter.6.echo page=1` — filter by original Hole and actor.
`>> hunch trace 2 adaptive 8` — full original trial (all stored traces). No trace data deleted.
`>> hunch recipes` / `>> hunch recipes 2` — derived, eight recipes per page. Sources retain each trial identity; deduplicated by original program, candidate, start and end state.
`>> hunch replay RECIPE_ID H3404` — exact endpoint comparison on a target Hole with the same original program. Read-only; not automatic native adoption.
`>> sensory review 5` — local trusted terminal only; prints full private observation metadata/text to your local terminal log. Not available through shared investigator, external model or browser workshop route. Does not share it. Use `>> sensory share ID` separately.
`>> curiosity tick 4` — resume linked historical requests using original anchor candidates instead of only the recent exploration pool. Existing semantic limitations unchanged: the reply triggers next unused candidate; it does not supply an interpreted solution. A rejected follow-up still leaves original gap unresolved. No automatic external requests.

## Preserve your live wave 3

Extract the entire ZIP to a NEW directory, e.g. WabbitQuest34, keeping WabbitQuest33 untouched. After all old writers are stopped, COPY the entire original Librarium/data directory (including SQLite sidecars) to a NEW live33-copy directory in the new installation. Do not overwrite the packaged fresh seed. Launch from the new installation: `py -3.13 -u START.py portal --data .\live33-copy`. First run status and verification commands; compare wave 3 baseline (6345 terms, 5017 Holes, 725 Wabbits, 151 slots, 747 workspaces, 93 shared witnesses, 31 workspace actions, 6 jobs, 3 sensory receipts, 7 curiosity requests, 31 curiosity events). Then try `>> curiosity tick 4` and inspect H16. No extra wave needed. Original live archive not available to the build environment and migration of that particular save has not been verified.

## Validation

Python compile and original family-source audit passed (143 originals, ten families). A clean temporary data folder produced waves 1 and 2 (1280 and 2908 Holes). Integration regression passed compact history, full trace, source-context recipe replay, private owner review and shared direct-route rejection, and verified H16 resumed after falling out of the recent pool without modifying native state. Curiosity and Sensory verification passed at that checkpoint. The test command timed out before the final reopen assertion; see RECALL34_TEST_LOG.txt. Run `python -u TEST_RECALL34.py` for the full regression. No claim of a full suite, Windows validation, live-save migration, new native arithmetic or ordinary native reuse. Prior historical tests can contain old version/command expectations.
