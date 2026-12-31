# Wabbit Industries v0.6 — Da Vinci Consortium

A full, versioned copy of v0.5 plus the independent Da Vinci Consortium v0.1. All prior files and concept art are preserved. Native Research44 is included byte-for-byte unchanged. No personal journals or generated saves are bundled. New saves default to separate v0.6 paths; no automatic migration of earlier saves.

## Start on Termux (Python 3.9+)

From the extracted release folder:

    termux-wake-lock
    python -u Wabbit_Launcher_v0_5.py 2>&1 | tee Wabbit_v06_run.txt

Open http://127.0.0.1:8771, start connected Studio, then open http://127.0.0.1:8770. Choose Start Game / Continue. Scroll to **Da Vinci Consortium · Clockwork Zords**. Select Zord, amber, capacity 3, recruit consortium, and advance 128 tasks. Select the completed construction and activate its control. Build again to see assembly recall. No API key or extra package needed. Stop Studio in launcher, Ctrl+C to stop launcher, then `termux-wake-unlock`.

## Standalone construction engine (single Python file)

    python Da_Vinci_Consortium_v0_1.py submit --kind zord --capacity 3
    python Da_Vinci_Consortium_v0_1.py tick --budget 128
    python Da_Vinci_Consortium_v0_1.py activate --id 0
    python Da_Vinci_Consortium_v0_1.py status

Commands save to `consortium_data/archive.json`, created on first start. A lone copy of the Python file works in an empty folder. Four supplied blueprints: zord, bridge, clockwork, portal. Three palettes. Capacity is a maximum number of raw slots assigned to a leaf team, not an EIE-earned capacity. Jobs above that capacity recruit two descendants recursively. Parent assembly consumes child releases rather than recreating their raw parts. Geometry recipe keys and construction recipe keys are universally available. Identical prior assemblies can be recalled regardless of team capacity. Reproduction recomputes from the same supplied rules, not a separate validation algorithm. Each team has persistent sculptor, engineer, painter, verifier, reproducer and archivist receipts. The scheduler interleaves ready jobs; this is not multiprocessing. Archive is single-writer; do not open the same archive with simultaneous writers. Use distinct --data paths for separate engines.

## Connect independent builds

    python Da_Vinci_Consortium_v0_1.py --bus game_data_v06/nexus/events.sqlite3 submit --kind zord
    python Da_Vinci_Consortium_v0_1.py --bus game_data_v06/nexus/events.sqlite3 tick --budget 128

Click Nexus Sync in connected Studio to receive the release and all its dependency recipes. Each consumer replays the release before accepting it. Repeated sync is idempotent. Additional pages can be fetched by pressing sync again. Recalled external assemblies are usable in local jobs. Studio controls persist locally per build instance, not as a shared live machine state.

## EIE44 connection

Use the native route request and snapshot instructions in START_HERE_v0_5.md, replacing `game_data_v05` with `game_data_v06` throughout. After the independent route worker returns a verified route, click Nexus Sync and select that native reference in the Consortium panel. The resulting release bundle carries native proof ID, owner, lineage, build and source/journal hashes. It does not turn a game-side construction into a native proof or derive its geometry from that route. Existing EIE44 remains standalone. No modifications to Wabbit 0, Wabbit 1 or native scheduling.

## Evidence and limits

38 unit tests passed (31 retained + 7 new), launcher/Studio HTTP smoke test, JavaScript syntax check, standalone empty-folder test, and native Stage44 ordinary-wave test. Native closed route P136 attached to a verified portal release. Actual browser rendering and Android performance were not tested. The canvas uses generated vector shapes, hatching, palette and verified gear directions; not final hand-drawn art or physics. Cogs are fictional graphical controls. Native builder identities, arbitrary geometry generation, engineering evolution beyond these bounded rules, automatic continuous worker scheduling and two-way native program creation remain future work. No LLM used. Local Nexus is not an authentication/security boundary. See TEST_RESULTS_v06.txt for reproducibility.
