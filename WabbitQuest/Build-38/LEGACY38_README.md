# Wabbit Quest 38 — The Legacy of Names

Complete continuation of Build 37; standalone Stage 54 is independently runnable from Z0. Shared Stage 48 computational semantics and journal format remain intact. This upgrade adds character metadata, not new arithmetic primitives, proof authority, or privileged access.

## Canonical names and expanded pools
W0, Prime, **Via** (W2, previously Explorer), **Praxis** (historical nickname Willow Amberleaf), Babel, Anima, Forma, Da Vinci, Lens, Scriptura and Masque. Eleven character families; original ten source-audit families are unchanged. Textrix is a descendant given-name entry in Praxis, not a separate Master. All 11 original version-1 pools are retained byte-for-byte in `name_foundry37.py`; version 2 appends the approved expansions (207 pool entries including names shared between pools). Via is the canonical alias for the former Explorer pool; its old vocabulary remains available. `name-masters` reports whether each actual native or role workspace is registered. No artificial specialist births.

## Birth identity, earned names and history
Native ID, parent, birth state, recorded SIP cohort birth reference, character key and visual seed stay independent of current display names. The new standalone starts with v2 names. On the shared workshop's first Build38 launch, the `legacy38_name_versions` table in the local `MasterLibrary.sqlite3` freezes the existing native and registered specialist identity keys as v1; new identities select from v2. A migrated character keeps its original given name, full v1 name as `birth_full_name`, historical middle name and stable visual seed. Existing Explorer aliases are preserved while the current family is Via. Fresh shared Z0 master/role anchors are also frozen at initial launch; subsequent native births use v2. Birth names never depend on subsequent discoveries. Copy the complete data directory, including this table, for restarts or forks. The migration metadata is digest-checked, not authenticated against deliberate rewriting or deletion. A lost migration table can alter which pool future reloads use; keep backups. No cross-world unique namespace is claimed.

New descendants get no decorative middle name: earned names derive from verified native records. A cross-family source contribution is recognized only when a different native family's earlier task and result are exactly reused (complete start/end also checked for movement). The contributor's family may become an earned middle name, not a genealogical parent or a claim of direct cooperation. A separate recorded cohort merge and execution can earn Nexus/Bridge Builder. `full_name` displays the first two distinct eligible earned middle names; the sheet retains every award and the entire old full name/alias. Masters retain their canonical display names but can also earn titles. No existing software ID or native proof is changed.

## Proof-backed achievements
`name_legacy38.py` implements 15 evidence rules and explicitly reserves 7. The engine's full archive verifier must pass before any award index is derived; the index is cached by native state digest and recomputed as evidence grows. Every award has a deterministic achievement ID, actor, exact H references, wave, rule and explanatory details. Only the earliest qualifying evidence per rule is retained (one per contributing family for cross-family names). Full supporting native records remain in the engine. The host's authored title criteria do not constitute an independently discovered operation or theorem. Awards are recomputed from the replayed archive rather than modifying the proof journal or storing duplicate proof records.

Implemented: nontrivial complete-state return, nontrivial executed movement, explicit multi-part subdivision, K structural block reduction and exact E reconstruction, verified program composition and repeat, identical earlier witness reuse, cross-wave recall, cross-family contribution, another identity's reuse of an earlier witness, equal-full-endpoint shorter route, executed cohort bridge, distinct reciprocal verifier, angular sector. Slot/block reductions are not runtime or byte-size improvements. A distinct reciprocal verifier shares the native semantics; this is not independent mathematical peer review. The Archivist rule means earlier-wave witness reuse, not necessarily Curiosity historical recall.

Reserved (not awarded without future evidence adapters): Spiral Weaver, Tea Master, Origin Keeper, Seeker, Innovator; Inkwell provenance contribution and Fabula game-side contribution. Specialist names and roles are accessible to all readers, but this release does not derive specialist achievement awards from separate research stores. No automatic hybrid family surname generation, new role births, autonomous naming vocabulary, art/animation generation, or proof of ordinary autonomous adoption is implied. Cross-family research names do not grant family membership, permission or computational capacity.

## Actual standalone wave-one example
`counter.1` becomes **Nova Prime Motus W0**. The Prime middle name is supported by H0/H23 exact witnessed reuse across the Prime and W0 families; Motus by the executed nontrivial movement H23. W0 remains its ancestry-based family; Nova is a version-2 given name. All further earned names and titles are inspectable, including Code Weaver, Returner and Legacy Weaver. Other observed names include Sol Veritas Textrix W0 and Ember Textrix Quanta W0. These are actual test outputs, not character assignments or invented proofs. Hole numbers in the independent Stage54 run must not be confused with the shared Stage48 archive.

## Run and explore
Extract into a separate writable directory. Stop the old writer and copy all of your old `data` directory to a separate location before migration. Do not overwrite or directly repoint the standalone engine at a shared or Stage53 journal.

```
py -3.13 -u START.py portal
py -3.13 -u START.py portal --data C:\path\to\copied\data
py -3.13 -u EIE54_Legacy_of_Names_Core.py
```

Universal read-only commands (human `>`, direct `>> lookup ...`, native `engine.lookup(actor,query)`, registered specialist readers and existing opt-in model `universal_read`):

```
> name-masters
> name-families
> name-family Via
> names limit=12
> names offset=12 limit=12
> name counter.1
> earned counter.1
> title-rules limit=32
> name-search Prime
> genealogy counter.1
> legacy-verify
>> lookup name 2
```

Standalone `lookup name 2`, `lookup earned counter.1`, `lookup title-rules` (native console). Use shared `>` route for pagination. Python Portal `>>> lib.start_world().name_sheet('2')`. At Z0 there may be no awards yet; run an ordinary wave, then inspect. Names can collide; the stable ID/key disambiguates. Verification can take time on a large archive. The new metadata is local; model use remains explicitly opt-in, with the same read-only access and outbound-data precautions as previous versions.

## Verified scope
See `LEGACY38_TEST_LOG.txt` and the two runnable test scripts. Ordinary standalone wave 1: 217 native Wabbits, 1,288 Holes, 382 derived awards including 19 cross-family contributor records, exact replay after journal restart, tampered proof refusal. Integrated ordinary wave 1: 214 native Wabbits, 1,280 Holes, 376 derived records, verified human/native/registered specialist routes and mocked LLM route, reopen with identical names and evidence. Disposable existing-world migration fixture: all 214 version-1 full names, middle-name history, identity keys and native state retained. The 143 original audited Python members passed source audit. Full user's live archive migration, multi-wave regression, actual external LLM API, independent proof verification and specialist-award adapters not tested. The package preserves all 300 original Build37 entries, with earlier launcher/router versions copied into `prior_v37`.
