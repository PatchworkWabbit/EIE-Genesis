# Wabbit Industries v0.8 • Visual Nexus / WVF 11

Complete integrated release, with 112 original Industries v0.7 files unchanged. The original WVF 10 ZIP (including nested prior Foundry releases) is in previous_builds. The verified WVF10 source archive and generated profile catalogue are included. No personal game saves, API keys or live native journals are included. Use a fresh data folder; back up existing saves before trying any migration (migration not tested).

## Start the game on Termux

Extract the ZIP, navigate into `Wabbit_Industries_v0_8` and run:

    termux-wake-lock
    python -u Wabbit_Launcher_v0_8.py 2>&1 | tee Wabbit_v08_run.txt

Open http://127.0.0.1:8771, start connected Studio, open http://127.0.0.1:8770 and press START GAME / CONTINUE. Scroll to **Visual Foundry · Graphics & Nexus**. Choose a quality, treatment and discovery allowance, then Apply graphics settings. The preview canvas shows the selected cached scene and animated Patchwork atlas. Enable experimental map backdrop to use Foundry scenery on the main map; disable to restore the original background. The current scene pictures contain baked-in scenery/characters, so this is a decorative map backdrop, not a new playable scene renderer. The profile affects the new preview resolution, update cap and effect count; it also changes the main map spell shadow. Other game renderers retain their previous settings. Settings are separate from the world save.

Press Publish candidate catalogue to Nexus, Sync visual requests, then Advance discovery jobs. Pause leaves jobs pending; Background advances 1, Balanced 4, Workshop 16 per click. This is an explicit step allowance, not an automatic background thread. Jobs select existing scene recipes from the full saved catalogue by source category and score. They do not create new drawing methods. Best measured similarity is not artistic approval. All 312 source records remain candidates, and experimental viewing does not publish them as canon.

## Independent Visual Foundry

    python WVF_11_Nexus_Integration.py status
    python WVF_11_Nexus_Integration.py verify
    python WVF_11_Nexus_Integration.py --data independent_visual --bus game_data_v08/nexus/events.sqlite3 sync
    python WVF_11_Nexus_Integration.py --data independent_visual --bus game_data_v08/nexus/events.sqlite3 advance

Use a distinct visual data folder per writer. Studio has its own visual save; do not write it concurrently from the CLI. Export regenerates profile assets from the WVF10 archive (requires Pillow); viewing pre-rendered assets needs no third-party Python packages. The cumulative previous commands remain accessible through `verify-core`, `scene`, `animation`, `sprite`, `grammar`, `style` prefixes. Run `--help` for each mode.

## Connect independent EIE and PRIME

In a separate Termux session inside the same extracted folder:

    python GenesisBridge_v0_3.py --bus game_data_v08/nexus/events.sqlite3 export-eie --core native_reference/EIE44_Evolution_Core.py --journal /path/to/committed.journal --lineage my-genesis

Replace the journal path with an actual saved journal. The native adapter copies and verifies the journal without editing it. Or run PRIME independently:

    python -u PRIME_Battle_02.py --encounter boss --steps 20 --eie-core native_reference/EIE44_Evolution_Core.py --bus game_data_v08/nexus/events.sqlite3 --encounter-id guardian --save guardian_02.json --export guardian_events_02.json

Sync Studio and visual requests. Original PRIME and EIE engines are unchanged; outputs remain separate. The Foundry reads verified snapshot references, PRIME encounter records, animation recipes, world regions, DNA, workshop/Consortium and Living Library events. It publishes only asset-labelled candidate catalogue and recall-result events. Native proof attribution is not granted to art.

## Graphics profiles

Potato uses quarter dimensions; Mobile half; Standard three quarters; High, Ultra and Dreamland retain exact original PNG bytes. In the preview, frame rate cap is 8/12/24/30/60/60 fps, not a measured device benchmark. Effects caps are 0/25/60/80/100/100%. These are preset renderer policies, not guaranteed hardware performance. High/Ultra/Dreamland do not currently add actual image detail. Scene style treatment (original/best/contrast/grain/hatch) is separate from resolution; Dreamland with original selects highest measured similarity by design. Treatments unavailable for a family/variation fall back to original. All animation rectangles scale exactly. No artificial upscaling, GPU acceleration or new visual neural model is claimed. Browser JS syntax, local HTTP and asset delivery were tested; Android performance and full graphical browser playback remain untested.
