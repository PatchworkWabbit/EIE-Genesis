# Wabbit Quest — Multiworld Librarium v0.3: Personal EIE Network

PatchworkWabbit · Stage 49 workspace architecture milestone · 29 December 2026

This is a new modular workspace layer over the unchanged EIE48 native core, **not** a rewritten standalone EIE49 core. The five prior cores, seed archive, dialogue engine, workshop and game release system are retained. Standard-library Python 3.11+; no API key required. Each specialist has a lazy, full native EIE with its own journal and also a light SIP workspace. Native Wabbits in the master world receive independently recorded SIP states on sync. No population limit is introduced.

## Start on Android or PC

Extract the complete ZIP, enter its `Librarium` folder and run:

```sh
python -u master_library.py serve
```

Open `http://127.0.0.1:8768/network` and use the private invite token printed by the server. Click **Sync native Wabbits**. Select a specialist and run a native wave, or enter a local SIP program. Browse witnesses, copy a witness ID and adopt it in a different workspace. The existing master library and Tech Writer pages remain linked. No internet required for local use.

Or, with the server stopped, use the command line:

```sh
python wabbit_network.py sync
python wabbit_network.py status
python specialists/architect_wabbit.py personal --wave
python specialists/dialogue_wabbit.py personal
python wabbit_network.py explore role:architect 'SIP[1/2]S'
python wabbit_network.py search
python wabbit_network.py adopt role:animator WITNESS_ID
python wabbit_network.py tea 'SIPS[1/2]IP' architect animator physicist
python wabbit_network.py verify
```

The six `specialists/*_wabbit.py` entrypoints use the same reusable interface and each defaults to its own specialist's native journal. They are adapters, not wholesale rewrites of existing specialist programs. The library is the shared exchange, not a single mutable engine object. To avoid concurrent writers, use one server or one command process at a time per data folder. All commands accept `--data` before the command name for a separate folder.

## Architecture and evidence

- Personal native engines: lazy load from Z0 or their own journal; run one wave per request; native verify; atomic journal replacement; index checkpoint into shared master archive. Identical snapshots deduplicate. Full engines are executed serially, not simultaneously kept in RAM.
- Native mini workspaces: `native:ID` anchors a local state to a witnessed master snapshot and actor ID, on first sync. Subsequent sync creates missing workspaces only; it does not overwrite personal state. It is explicit; new births receive workspaces when sync is called. Mini workspaces do not create additional native Wabbits or alter native proof lists.
- Specialist mini workspaces: `role:ROLE` starts at an independent local origin. Uses actual EIE48 SIP parser and motion kernel (S step, I heading turn, P local frame rotation). These are controlled kernel-replay witnesses, **not** additional native Holes. Each witness records core SHA-256, initial state, program, complete trace and endpoint. Same content has same witness ID; a different start requires a fresh witness. Every workspace has a separate action sequence.
- Shared knowledge: any mini workspace can replay a shared witness. Stage 48 movement Holes from the library can be recalled after matching core hash and replaying native start/end/trace. This does not inject an archived result into a native engine. Personal native results are indexed into the library for lookup, not bulk-imported automatically into every personal native engine.
- Tea Party: split supplied SIP program into ordered chunks; execute chunks in specialist workspaces and reconstruct the dependency-ordered assembly trace from origin. Compare endpoint and full program with independent whole-program execution. This is bounded cooperative replay, not autonomous task discovery or recursive delegation.
- Tech Writer: make a draft in `/workshop`, copy its ID, then open `/network` and investigate that draft with three specialists. The network replays the draft's genuine W0 source program in the writer, architect and animator mini workspaces, saving a linked research record. The draft's approval/release pipeline stays independent. This does not optimize or autonomously create new game code; it is a first integration point.

## Storage and limits

`data/network/workspaces.sqlite3` stores all mini states, witness records, histories and assembly/design jobs. `data/network/ROLE.journal` stores each activated personal native engine. `data/MasterLibrary.sqlite3` is the master exchange. Preserve these and the original core versions. No age-rating policy is imposed. Local/LAN only; no public accounts, TLS, internet hosting or remote untrusted program execution. Shared invite token is not per-user authentication. No simultaneous multi-process writes supported. Explicit guards include a one-wave specialist request, 20-wave prototype native allowance, bounded SIP input, 10,000 actions per mini workspace, and 2–6 specialists per Tea Party. These are scheduling/storage guards, not birth limits.

## Test and next steps

`python TEST_NETWORK.py` runs the native and mini integration checks in temporary storage; `python TEST_NETWORK_HTTP.py` checks HTTP, WEDE09 draft research and prior workshop behavior. `NETWORK_TEST_RESULTS.json` records results. No pre-generated test workspaces are shipped; they grow from the user's own run. Historical library starts with 6,234 archived Hole rows across five versions; these are not all distinct discoveries.

Next: automatic birth synchronization and mini-work scheduling, compatible native recipe adoption, full integration of actual specialty module code (Da Vinci, Studio, physics, dialogue, etc.), per-world isolation of specialist labs, recursive dependency-aware Tea Parties, controlled performance comparisons and authenticated online hosting. The network is currently a local shared research environment, not arbitrary self-programming or a demonstration of autonomous intelligence. Preserve existing engine releases; never execute generated Python without deliberate review and isolation.
