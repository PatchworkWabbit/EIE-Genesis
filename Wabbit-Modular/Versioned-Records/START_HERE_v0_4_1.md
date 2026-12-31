# Wabbit Industries v0.4.1 — Research44 connection

This complete copy of the v0.4 Animation Workshop adds the independent GenesisBridge v0.3 and an updated launcher. Earlier packages and native sources are unchanged. Use a new data directory; old saves are not migrated. No external API required. See Wabbit_Industries_v0_4_README.md for the original game instructions; the native snapshot status in that document is superseded by this supplement.

## Start

    python Wabbit_Launcher_v0_3.py

Open http://127.0.0.1:8771, start connected Studio and open http://127.0.0.1:8770.

## Import the actual independent EIE44 engine

Run your own EIE44_Evolution_Core.py in its own folder, save and exit (or otherwise stop journal writes during the export). From the extracted Wabbit Industries directory, replace the example paths with the actual locations:

    python GenesisBridge_v0_3.py --bus game_data_v04/nexus/events.sqlite3 export-eie --core '/path/EIE44_Evolution_Core.py' --journal '/path/eie_genesis_core_v0_44_wabbit_evolution.journal' --lineage my-eie44

Use a trusted core only. The bridge imports executable Python and replays a temporary journal copy before publishing. Use a distinct lineage for each independent archive; keep that lineage stable for successive pages. For subsequent pages pass --after and --wabbit-after with the preceding proof_next and wabbit_next values. The default page is 300 proof records and 100 Wabbit records; use --limit 500 to request a larger proof page. Only movement proof records yield route records. Repeated event exports are content-deduplicated. Click Sync DNA in Launcher and Nexus Sync in Studio; repeat until pages drain. The local event archive is not an authenticated security boundary.

Stage 44 metadata includes release IDs, states, candidate and descendant proof references, lineage and prime roles. It is information for future specialization, not an executable cross-engine recipe translation. New Studio labels include the actual native build. The previous direct in-process Studio native mode is still Research43-only; use the snapshot bridge for independent Research44. Stage43 backwards compatibility has not been rerun with a genuine Stage43 executable. The package does not include the uploaded EIE44 core or personal journals; retain your original copy separately.

## Verification

    python test_native44.py '/path/EIE44_Evolution_Core.py'
    python -m unittest test_studio test_tea_party test_modular test_v04

The native test uses a fresh temporary journal, three default exploration waves after game initialization, then verifies native replay and imports a bounded first 500-proof / 100-identity page. It checks the original source and test journal bytes remain unchanged, 71 native movement records, 26 WorldRoot regions, 100 DNA profiles, two active release records, Studio projection and restart. The 21 existing regression tests also passed. See NATIVE44_TEST_RESULTS.txt and REGRESSION_041.txt. No live two-way native requests, Android performance or browser visual verification was performed in this release. No automatic self-rewriting is added.
