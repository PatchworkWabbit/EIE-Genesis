# Wabbit Industries — v0.5 Da Vinci Workshop

A complete copy of v0.4.1 with the existing animation archive, world, DNA, ArtVault, SIP Tea Party and launcher functionality plus a new bounded specialist workshop. The original Stage 44 source is included unchanged in `native_reference/`; no personal journals are included. New saves use `game_data_v05` or `world_data_v05`. Previous saves are not automatically migrated. Keep all older packages.

## Start (Termux or desktop Python 3.9+)

    termux-wake-lock
    python -u Wabbit_Launcher_v0_4.py 2>&1 | tee Wabbit_Industries_v05_run.txt

Open http://127.0.0.1:8771, select connected Studio, then open http://127.0.0.1:8770. Termux wake lock is optional and Android-specific. To stop, Ctrl+C in Termux, then `termux-wake-unlock`. Core runtime uses only Python's standard library and a browser. No API key. The optional desktop browser test needs Playwright/Chromium; Node is used only for JS syntax testing. Use a fresh folder and separate data paths for concurrent instances. No actual background service is installed.

## Da Vinci Workshop

In Studio, choose bridge, lantern, Wabbit, tree, or clockwork. Choose amber/sky/inverse, batch 1–12, and a game-space arm target. Recruit Wabbits, advance eight stages or 48 stages. The eight persistent specialist workspaces are observer, sculptor, painter, motion, engineer, verifier, reproducer, archivist. Each saves work receipts. Six identical jobs reuse a single released construction; batch scheduling interleaves the stages but is not parallel CPU execution. Every worker can access the shared archive. A bounded two-joint search explores poses until reaching the target within 5 game units; unavailable targets are deferred. Motion and wiring are cached. Reproduction starts again from the authored primitives with the same deterministic search/checker, not a second independent algorithm. Shapes and palettes are authored components. Da Vinci uses a typed dependency graph with an allowlisted button action, checks reachability, cycles, and game cog direction parity. This is not physical gear engineering or unrestricted code synthesis.

Select a release, replay joint motion, or press its wired control. Clockwork updates stored game cog turns; lantern toggles; bridge consumes one game wood unit when harvested; the Wabbit and tree controls report a wave/inspection effect. The workshop clearing has prototype canvas drawings, joint frame playback, rotating game cogs, a persistent bridge, tree and guardian. Existing ArtVault concept artwork is preserved; this is not the final fully articulated hand-inked sprite set. The original game map and animation archive are still available.

Fictional RPG interactions: harvest tree, construct bridge from a verified bridge release, cast a lightning spell, advance a magical rune flare, challenge the guardian. These are fixed toy rules and visual effects, not emergent physics or a real fire model. The offline director returns authored plans for player confirmation, not LLM output. No network or LLM is required for gameplay.

## Standalone modules

    python Motion_Core_v0_1.py reach --target 50 10
    python Engineer_Wabbit_v0_1.py clockwork
    python Wabbit_Workshop_v0_1.py submit --kind clockwork
    python Wabbit_Workshop_v0_1.py tick --budget 8
    python World_Interactions_v0_1.py status
    python DreamDirector_v0_2.py 'build bridge'
    python Wabbit_Studio_v0_5.py

Use separate archives when running standalone tools at the same time. To publish independent workshop releases to Studio, pass `--bus game_data_v05/nexus/events.sqlite3` to the workshop on each invocation; click Nexus Sync in connected Studio. Existing versions are retained in the package.

## Native Stage 44 connection

Run EIE44 separately from the game, from a separate working directory so its native journal remains independent. Stop journal writes during export or investigation. Set the paths below to your trusted source and committed journal. Use the same unique lineage for the same journal and a different one for unrelated journals. The included `native_reference/EIE44_Evolution_Core.py` is byte-identical to your upload.

    python GenesisBridge_v0_3.py --bus game_data_v05/nexus/events.sqlite3 export-eie --core native_reference/EIE44_Evolution_Core.py --journal '/actual/path/to/eie_genesis_core_v0_44_wabbit_evolution.journal' --lineage my-eie44 --limit 500

Click Nexus Sync in Studio and Sync DNA in Launcher. Workshop stores bounded native references; you may select one as provenance for a construction, not as a claim of native animation computation. See START_HERE_v0_4_1.md for paging.

Click **Request closed witnessed route** in Studio. In a separate Termux session from this release directory, run:

    python GenesisBridge_v0_4.py --bus game_data_v05/nexus/events.sqlite3 investigate --core native_reference/EIE44_Evolution_Core.py --journal '/actual/path/to/eie_genesis_core_v0_44_wabbit_evolution.journal' --lineage my-eie44

Click Sync route results. The worker copies and verifies the native journal, searches existing witnesses, independently replays a matching movement including exact formal state and heading, and returns its provenance. Closed route requires identical start/end state, not just position. If no result, the request remains deferred and can be retried on a new committed snapshot. Replay in Studio maps native action types to provisional display phases; it does not yet faithfully render exact signed/fractional movement or translate arbitrary native recipes. This is a request/response bridge with a manually invoked worker, not automatic live native job submission or a mutation of EIE. The native source is trusted executable Python; do not substitute untrusted code. Local Nexus is not an authenticated security boundary.

## Verified and remaining limits

31 unit tests (21 regression + 10 new), actual Stage44 route request smoke test, local launcher/Studio HTTP integration, artwork integrity (43 assets), and JS syntax checks passed. Browser execution in this environment was blocked by administrator policy; interactive visual appearance and Android performance are not verified. The game logic and server-side controls were tested. Reproducible test commands are in TEST_RESULTS_v05.txt. No native self-modification, unrestricted motion generation, generated art training, general physics, automatic live journal monitoring or automatic two-way native construction is claimed. Artist/Sculptor/Engineer are persistent game-side roles with bounded procedures, not independently reasoning LLMs. Work on true layered artwork, broader constraints, resource-aware evolution and native constructive requests remains.
