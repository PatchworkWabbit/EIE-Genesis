# Wabbit Quest v0.27 — PRIME Wonderland / The Cycle of Renewal

Complete additive game-side integration, not a new EIE mathematical core. The exact uploaded PRIME_Battle_02.py is included as PRIME_Battle_02_uploaded.py. Its original standalone mode remains runnable; the separate earlier Battle member inside the Studio family is unchanged. The uploaded file's standalone bridge targets Research44; the new PrimeWorld adapter reads Stage48 indexed motion records instead, checking the core hash, endpoint and full trace. The original arena's reward, personalities, family/relationship tracker and phase dynamics remain authored game mechanics.

## Start (one complete ZIP)
Extract into a new writable directory. Stop old writers. In the extracted root:

    python -u START.py

Open http://127.0.0.1:8774/world (or Council > PRIME Wonderland).
The same five-route universal prompt remains visible. For a Termux workshop instead:

    python -u START.py portal

Examples, entered into the Wabbit prompt (not the shell):

    >> world status
    >> world identity native:0
    >> world learn role:architect
    >> world build role:engineer
    >> world evolve role:tech-writer
    >> world dismantle role:architect
    >> world rebuild role:animator
    >> world chaos 2
    >> world tick role:animator
    >> world verify
    > >> world status
    >>> world.status()

Any registered workspace may participate; no exclusive ownership. Learn first, then build or evolve; dismantle an existing active structure and rebuild an inactive one. The current route catalogue is bounded, deduplicated, and drawn from indexed verified Stage48 snapshots (including historical seed). Evolve requires an unused repeated route. Actual EIE K compress/expand checks exact program equality; this is structural compression, not a claimed byte or runtime saving. Learn/build/evolve/rebuild produce real mini-workspace witnesses through the existing kernel; dismantle preserves a recoverable game record. These are not new native Holes. The native journal is not modified by this layer. Run native waves normally via >> run 1.

Arena steps use the original uploaded PRIME Battle adaptive simulator and a verified route suggestion pool. Arena characters (Echo avatars, descendants and travelers) belong to a separate fictional simulation, NOT the native Wabbits. Their game defeats, marriages/ancestry, personality and stats never remove native agents, proofs or inherited knowledge. PRIME's original lineage and relationship trackers are retained; family mergers, earned names and personas have not yet been connected to the native character identity system. Identity reads show actual workspace/native identity and game objective counters separately. The phase-to-objective rule is supplied, not independently discovered. `tick` advances one arena step and attempts a phase-based objective, deferring unavailable ones. No independent continuous simulation without user execution. Arena weighted draw checks are not full battle replay. No new native population cap; existing PRIME game limits and shared-world prototype limits remain.

## Saves and test boundaries
The game ledger, active/inactive structures and arena state are stored in the existing network/workspaces.sqlite3 with separate tables. Game objectives and their workspace witnesses share a transaction. The arena step and following objective are separate commits. The archive chain detects corruption; it is not malicious-tamper-proof. State history can grow. Existing fresh seed included, no user's phone save. Back up previous data folder and use --data ABSOLUTE_PATH as in START_HERE. Only one writer per save. Local HTTP and focused tests passed on desktop Python, including native state comparison, route checks, K replay, persistence and tamper rejection. Not all older regression suites rerun, no Android visual test or live model call. Game rendering is an initial dashboard rather than full Studio animation. See PRIME_WORLD_TEST_RESULTS.json.
