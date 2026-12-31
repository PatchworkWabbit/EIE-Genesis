# Wabbit Visual Foundry 07 — Scene Composer
Version 0.7.0 · Priority 5 · Roots, Lanterns, Bridges & Realms

## Start on Android / Termux
Extract the ZIP into its own directory. Enter the extracted `Wabbit_Visual_Foundry_07` folder. The supplied demo contains 48 completed candidate scenes, using actual earlier WVF 03 and 06 archive snapshots.

    python WVF_07_Scene_Composer.py --data wvf07_demo status
    python WVF_07_Scene_Composer.py --data wvf07_demo verify
    python -m http.server 8772 --bind 127.0.0.1

Open http://127.0.0.1:8772/wvf07_demo/exports/gallery.html in your browser. Choose a realm and a variation, click Walk to entry/interaction/exit, Pause or Replay. Guardian scenes also expose a boss staging anchor. Use another port if 8772 is occupied. Stop the server with Ctrl+C. No internet or pip installation is needed to view the included renders.

## Independent new archive

    python WVF_07_Scene_Composer.py --data my_world explore 8
    python WVF_07_Scene_Composer.py --data my_world explore 40
    python WVF_07_Scene_Composer.py --data my_world verify
    python WVF_07_Scene_Composer.py --data my_world export

New archives with no source flags use authored fallback palettes and geometry. To use your original art observations and character identities, initialize with both real archive paths (folders containing shape_archive.json and animation_archive.json respectively):

    python WVF_07_Scene_Composer.py --data my_real_world --shape-data /path/to/wvf03_demo --animation-data /path/to/wvf06_demo explore 8

The source snapshots are immutable for each scene archive. Omit source flags on subsequent commands. Earlier sources remain read-only. Independent SVG export has no external library dependency. Optional PNG export requires CairoSVG and native Cairo; Pillow is needed for the raster regression tests, not ordinary SVG export.

    python WVF_07_Scene_Composer.py --data my_world export --png

## Compose, recall, inspect

    python WVF_07_Scene_Composer.py --data wvf07_demo compose "Skyland overlook" --variant 6
    python WVF_07_Scene_Composer.py --data wvf07_demo verify

Variants 1–6 are the current authored frontier. Duplicate scene requests record recall events. The included demo has exhausted all 48 scheduled variants, so further `explore` calls do not invent extra variations. Export again after a change to the archive. The manifest is authoritative; old exported files may remain after re-export. Back up scene_archive.json, manifest.json and published exports.

## Review and publication

    python WVF_07_Scene_Composer.py --data wvf07_demo review UNIQUE_ID_PREFIX verified --note "Reviewed the scene"

All included scenes and source graphics are candidates. Publication requires prior human scene verification AND published source prop/motion dependencies. Use earlier engine review commands to approve source assets, then create a new scene archive from those approved snapshots. `review ... published --note ...` is blocked until those dependency conditions hold. Do not copy candidates into production as approved assets.

## Retained modules

    python WVF_07_Scene_Composer.py animation --help
    python WVF_07_Scene_Composer.py sprite --help
    python WVF_07_Scene_Composer.py grammar --help
    python WVF_07_Scene_Composer.py style --help

The original WVF 06 ZIP is preserved byte-for-byte under previous_builds; it contains the earlier nested releases. The new standalone source is cumulative. No changes to your EIE, PRIME Battle or Wabbit Industries installs.

## Evidence and limitations
13 Python tests passed; a desktop Chromium interaction test with the real manifest and placeholder image fixture passed after correcting a JavaScript string-escaping bug. Local HTTP navigation was blocked by the test environment. Actual exported images/atlases were validated separately, not loaded in that browser test. Android performance and real GPU acceleration remain untested. CSS compositing is requested but not proof of hardware acceleration. The player preview follows an authored walkline, not collision physics or native EIE movement. Guardian is a Wabbit stand-in, not live PRIME combat. Animated lighting is layer-opacity modulation. No live Nexus/EIE exchange, autonomous art discovery, camera parallax, or game-side import in this release. The seven named workshop roles are metadata, not autonomous agents. Structural checks are not aesthetic judgments.
