# Wabbit Visual Foundry 10 — Visual Verification Core
Priority 6 · v0.10.0 · Ink & Amber Wonderland

Extract the ZIP and enter its folder. The included demo contains 312 candidate records (48 scenes, 120 sprite poses, 120 animation clips and 24 derived scene raster alternatives). Earlier engines remain unchanged.

    python WVF_10_Visual_Verification.py --data wvf10_demo status
    python WVF_10_Visual_Verification.py --data wvf10_demo verify
    python -m http.server 8772 --bind 127.0.0.1

Open http://127.0.0.1:8772/wvf10_demo/exports/gallery.html. Compare original, contrast, hatch and grain versions. Score differences are measured visual similarity, NOT artistic quality. Stop server with Ctrl+C. The included gallery requires no extra library.

For new observations/refinements, install Pillow (`python -m pip install Pillow`; Android installation may need platform-specific dependencies). For a new independent archive using existing style memory and exported source builds:

    python WVF_10_Visual_Verification.py --data my_review --style-data /path/to/wvf01_demo init
    python WVF_10_Visual_Verification.py --data my_review import-build scene /path/to/wvf07_demo
    python WVF_10_Visual_Verification.py --data my_review import-build sprite /path/to/wvf04_demo
    python WVF_10_Visual_Verification.py --data my_review import-build animation /path/to/wvf06_demo
    python WVF_10_Visual_Verification.py --data my_review refine
    python WVF_10_Visual_Verification.py --data my_review export

Source manifests must have PNG exports and matching recipe archives. References remain frozen for each review archive. Importing again recalls identical records. `refine` currently tries the three fixed methods on variant zero of each eligible scene; repeated calls recall, rather than invent new techniques. Review via `review ID_PREFIX reviewed --note "My review"` or `rejected`. `reviewed` is not publication; no automatic publication or production asset replacement exists. Keep the entire archive directory including blobs when backing up. Earlier modes: `scene`, `animation`, `sprite`, `grammar`, `style` as first argument.

`verify` checks stored record scores, chronology and image bytes; `verify --pixels` remeasures pixels and replays raster refinements (requires Pillow, can be slow). The complete archive verification and six representative real pixel/refinement checks passed; the separate exhaustive pixel run did not finish in the tool time allowance. Run `python test_wvf10.py` to reproduce the 12 tests. Generated graphics are game-side candidates. No native EIE/Nexus exchange, GPU acceleration, automatic semantic art recognition, full motion aesthetic review, or Android performance testing yet. Refinements are flattened raster experiments; they do not rewrite layers, rigs or SVGs.
