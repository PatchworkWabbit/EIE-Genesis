# Wabbit Industries — Emergent I Engines Inc. v0.4
## Roots of Possibilities · Animation Workshop

Retains the prior Studio, DNA, Nexus, Mega Wabbit, SIP Tea Party and all 37 images. Adds independently runnable animation exploration and environment engines and six transparent scenery props. No original Genesis code or journals modified. Standard-library Python at runtime. Original v0.3 ZIP remains unchanged.

## Start
Extract the entire ZIP into a new folder. In Termux, cd into the extracted Wabbit_Industries_v0_4 directory and run:

    python Wabbit_Launcher_v0_2.py

Open http://127.0.0.1:8771 in Chrome. Start Studio with or without Nexus and open http://127.0.0.1:8770. Select Start Game / Continue. Click Explore 24 recipes in the Animation Workshop, replay an archived recipe or select a Director intent. Cast S to create a persistent location, P to change realms and R to recall. The original topology map and gallery remain. No API key needed. Do not run two servers on the same port.

## Independent commands

    python Wabbit_Studio_v0_4.py
    python Animation_Archive_v0_1.py explore --budget 100
    python Animation_Archive_v0_1.py verify
    python WorldRoot_v0_1.py seed --realm Underland
    python DreamDirector_v0_1.py portal
    python ArtVault_v0_2.py verify
    python Wabbit_DNA_v0_1.py create Emberpatch --family nexus
    python Mega_Wabbit_v0_1.py --help
    python Wabbit_Nexus_v0_1.py status

Bundled Python modules are local dependencies; separate running engines are optional. DreamDirector uses the animation archive implementation. Use separate data folders for simultaneous JSON writers; SQLite Nexus is shared. v0.4 uses new save folders, not automatic old-save migration. Keep previous saves backed up.

## Experimental native Research43 bridge
Use your trusted Research43 source and a committed journal. Stop writes to that journal during snapshot export. Example using the launcher's Nexus path:

    python GenesisBridge_v0_2.py --bus game_data_v04/nexus/events.sqlite3 export-eie --core /path/EIE43_Recall_Core.py --journal /path/archive.journal --lineage my-genesis

Keep lineage stable for continuations of the same archive and distinct for different archives. Use --after and --wabbit-after with the returned proof_next and wabbit_next values to export additional pages. Click Studio Nexus Sync repeatedly to drain bounded event pages; sync DNA separately in launcher. Standalone modules accept --bus and sync commands. Export verifies a temporary copy of the native journal; it never writes the original. Only trusted Python source should be executed. Exports P-movement endpoint and proof references, not complete action sequences. Native Studio mode still uses its own journal. Live external native construction requests are not implemented. Research43 source was inspected but its executable bytes could not be materialized here; native tests use controlled fixtures only.

## What actually grows
Nine authored renderer phases are the animation vocabulary. Explorer enumerates ordered combinations of length 2–6 with a persistent frontier; composer builds parent references; verifier checks exact expanded phase/timestamp sequence; compressor run-length-encodes repeated phases; archivist searches universal recipe pool. Specialist functions/counters are not autonomous evolving agents or native Wabbits. Studio archives its own playback sequences too. Timeline validity is not artistic quality. Offline DreamDirector selects or composes recipes using authored intents; it is not an LLM. WorldRoot creates deterministic seeded scenery (14 props per region) and realm palettes. Imported endpoints keep source references but do not prove scenery. Six new prototype props complement the preserved reference images. Full hand-illustrated world quality, custom DNA rigs, LLM-directed production, actual native path translation and feedback remain future work.

## Verification
21 unit tests, local HTTP integration and JavaScript syntax checked. No visual browser test or Android performance test. Native snapshot tests are fixtures, not actual Genesis execution. See Wabbit_Industries_v0_4_TESTS.txt.
