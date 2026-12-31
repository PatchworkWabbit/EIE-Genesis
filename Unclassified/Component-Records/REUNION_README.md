# Multiworld Librarium v0.10 — Reunion

Local integration milestone. Preserves all files of Librarium v0.9 Chronicler and Seed 18 in their original relative directories. This is an additive release, not a replacement of EIE48.5 or Studio 0.10.

## Start

Extract the entire ZIP into a new folder. From its `Librarium` directory, with existing native writers/server stopped:

    python reunion.py refresh
    python reunion.py status
    python reunion.py read role:studio
    python reunion.py read native:0
    python reunion.py search spell

`refresh --include-language` also publishes explicitly taught Babel lessons. Review these before enabling it. The bridge includes verified native snapshot references, independently replayed network SIP programs and assembly jobs, published spell revisions, replayed visual shapes and taught labels, approved Tech Writer releases, and Scribe's build hash (not transcripts). It does not share private Scribe transcripts or raw player dialogue. Game releases and labels may contain authored content; this bus is intended for a trusted local workspace, not public hosting.

All eligible Wabbits read the same SQLite Nexus event stream; there is no ownership gate. New native identities are registered on refresh. Each reader has a durable cursor; `read` does not advance it until the consumer acknowledges the exact batch. `ack READER AFTER ID...` advances a confirmed batch. Global `search QUERY --after N --limit N` searches a page of the event stream, without changing cursors; paginate to examine older/later pages. Reader acknowledgements confirm receipt, not adoption or new native proof. No automatic execution of generated source or imported commands.

## Connect original Studio and other tools

From the `Librarium` folder, the shared bus path is `data/reunion/nexus.sqlite3`. Original modules support `--bus`; use exactly this path, and new separate save folders where necessary. For example (paths quoted for shells):

    python ../Wabbit_Seed_18_Workload/engine/Da_Vinci_Consortium_v0_1.py --help
    python ../Wabbit_Seed_18_Workload/engine/Wabbit_Studio_v0_10.py --help

Studio 0.10 requires its original `visual_foundry/catalogue` and `wcc_sources` directories; these are absent from the supplied Seed 18 ZIP. Restore matching original assets before attempting a full Studio 0.10 session. Then the command is:

    python ../Wabbit_Seed_18_Workload/engine/Wabbit_Studio_v0_10.py --bus data/reunion/nexus.sqlite3 --data data/reunion/studio10

Studio's original `nexus_sync` action consumes recognized legacy Nexus event types; new `librarium.*` types can be inspected through `reunion.py read role:studio` and need typed adoption adapters before they change the game. Studio 0.7 headless Nexus sync with a real Da Vinci construction is tested; its browser assets are not bundled. WEDE09's existing sync imports recognized Da Vinci game records. Independent Da Vinci archives import and verify releases through the same bus. This is not a claim every original module automatically consumes every new event type. Use module-specific help for their own options and save formats.

## Current synchronization contract

Refresh after committed changes, and stop other processes writing the same native journal before using refresh/status. The original Librarium server and EIE standalone consoles retain their own data paths. Scribe transcripts stay private. The EIE48.5 standalone spellbook, journal, and Scribe archive are not silently merged into network state. The native shared-world server is still Stage 48, with EIE48.5 available separately. The historical Master Library remains the source of indexed Hole and term details; the Nexus stream shares snapshot identifiers rather than duplicating every Hole. Local authoring and replay remain separate from exchange. No automatic multi-device replication, continuous polling, arbitrary Python execution, or native discovery from a game record is claimed. All modules can retain their own archives and independently interpret compatible shared records.

## Tests

    python TEST_REUNION.py

Uses temporary archives, a fresh verified native wave, actual network SIP replay, an approved spell and game release, a scanned shape, a Babel lesson, independent original Da Vinci construction archives, original Studio 0.7 headless consumption, and WEDE09 sync. See REUNION_TEST_RESULTS.json. 236 registered readers in the reference run, five explicit reader/ack tests. No test creates 236 independent running agents. No new population cap. No automatic language or game adoption.
