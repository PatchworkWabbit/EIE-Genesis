# Wabbit Quest — The Master Library v0.1

PatchworkWabbit · Ink & Amber Wonderland · 29 December 2026

A version-aware, shared native EIE evidence archive and multiplayer-service prototype. The Master Library is independent of the native engines; it never substitutes historical proof IDs for current native proof IDs.

## Start

Python 3.11+; standard library only. Extract the entire package into a writable folder. From that folder:

```sh
python master_library.py status
python master_library.py serve
```

Open `http://127.0.0.1:8768` in a browser. Copy the randomly generated invite token from the terminal into the page and choose an explorer name. The included `data/MasterLibrary.sqlite3` is the master archive, seeded from five independently executed and verified one-wave builds. The separate `data/shared48.journal` starts at Z0. To rebuild the archive from the bundled native engines in a new folder, run `python master_library.py --data new_library seed`.

For trusted LAN testing only, run `python master_library.py serve --host 0.0.0.0 --allow-lan`. On each client use the host computer's LAN address with port 8768 and the same private invite token. A phone hotspot may isolate clients depending on device settings. Loopback requires no internet. Do not forward the port or expose this development server publicly. Production hosting needs HTTPS, individual authenticated accounts, access roles, request quotas, backups, process isolation, rate limiting and independent security review. A shared invite token is not individual account authentication; names are attribution labels, not verified identities. No online hosting has been provisioned.

## Library records

Each checkpoint contains original journal bytes, SHA-256 journal and core digests, native state hash, version, and indexed terms and Holes. A fully qualified Hole is `snapshot:Hn`; numeric Hole IDs alone are not portable across builds. Archive rows remain separately identified, even if their contents match. The initial five sources contain 6,234 Hole records, not 6,234 unique mathematical discoveries. A separate zero-wave shared-world checkpoint contributes 18 terms. Conservative matching currently recognizes exact pure rational operations with identical typed operands and output (not approximate or general mathematical equivalence). There are 34 matching signatures represented in more than one version in the seeded library.

Import a **trusted local** native journal using its exact core version (44, 45.1, 46, 47, 48):

```sh
python master_library.py import 48 /path/to/eie_genesis_core_v0_48_workload.journal
```

Stop the native writer first or import a consistent backup. The original journal is copied and replayed, checked with its native verifier, and indexed. Do not import secrets, dialogue logs, arbitrary Python, or journals from strangers. Only compatible journal versions and a bounded import allowance are supported. Older engines need dedicated adapters. No remote journal upload endpoint. The included cores are unchanged from the source package. Existing phone archive data has not been imported automatically.

## One multiplayer world

All accepted advances target one authoritative Stage 48 journal. A lock serializes advances inside one server process, and a client's expected wave must match the actual wave. If two clients request the same next wave, one succeeds and the other refreshes. Player contributions and research events are indexed separately. Do not run multiple server processes against the same data folder. Work allowances (20 world waves, 100 research requests, and bounded journal imports) are prototype resource guards, not population caps or mathematical rules; configure/extend them with deliberate performance testing. Native natural births are unchanged. The browser refreshes the world every 15 seconds once connected.

## Cross-version investigation

Search Holes by version, operation, equation or actor; inspect full native evidence; view cross-version matching signatures. Select an eligible integer addition/multiplication record and reinvestigate it through Stage 48's existing request mechanism when both operands have been earned locally. The result reports the current native Hole and whether its typed signature matches the historical record. This is a controlled inquiry, not ordinary autonomous exploration. A previously witnessed result may be recalled without creating a new Hole. Other operations, slot references, movement frames and cross-version recipe translation require additional adapters. No bulk injection into native terms/proofs, no arbitrary execution of historical code or unverified data. The entire historical library is not yet automatically consumed by native wave scheduling.

## Content policy

The archive, computation and networking layers do not enforce a PG or other creative age-rating policy. A game developer may choose an appropriate presentation/content policy in the game layer later. Public multiplayer would still need privacy, moderation and abuse controls appropriate to its audience.

## Evidence and test status

See SEED_RESULTS.json and TEST_RESULTS.json. Native source replay, two-player direct service calls, stale-wave rejection, controlled cross-version matching, and restart replay were observed. HTTP end-to-end regression did not complete in the build environment; browser/LAN and internet hosting remain unverified. No proof of general equivalence, universal archive migration, or throughput improvement is claimed. Back up the SQLite database and native journal together while the service is stopped; the journal is authoritative for native world recovery. The index is a read/inspection layer and retains snapshot records. Database size grows with snapshots; production incremental indexing and compaction are future work.
