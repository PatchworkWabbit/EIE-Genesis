EIE Genesis CORE v0.32.0 / Stage 32
Original Stage 31 remains unchanged. New archive: eie_genesis_core_v0_32_0.journal.

CORE (Python 3, no third-party dependencies):
  python EIE32.py
  run 7
  counter-chain 26
  symbolic
  symbolic 0
  debug verify

MATRIX OBSERVER (separate optional wrapper):
  pip install pygame
  python EIE32_view.py
Both files must be in the same folder. Use a Python environment supporting SDL/Pygame graphics. On Android, bare Termux does not provide an SDL window; an appropriate graphical environment or Pygame-capable Python app is needed. Pygame availability depends on platform and Python version. No engine math uses Pygame or math imports.
The wrapper computes and saves one real wave, animates its actual proof records in order, then requests the next wave when playback drains. It is not a live frame-by-frame execution debugger. It initially replays saved archive records. Use only one writer per journal. Closing the wrapper lets an active wave finish saving. Space pause/resume, N single playback event while paused, left/right speed, up/down or wheel zoom, drag pan, G symbolic graph, C clear visual history only, R reset camera.
Green: outward paths; cyan: reciprocal paths; amber: splitting; purple: merger/expression interactions and symbolic addresses; white: discovery flash and births. Symbolic graph layout and formal-ray screen projection are display conventions only, not proven Euclidean positions or invented travel. Symbolic coordinate results are purple markers, not physical actor relocation. Physical movements show witnessed expanded proof traces, including reconstructed linked echoes.

Symbolic navigation: each successful E proof gives its owner a typed symbolic address. Canonical expression/result links are stored once; visits retain proof IDs. A symbolic address is separate from physical position. It does not yet implement arbitrary mathematical domains or a physical teleport operation. Existing typed mixed-expression evaluation and feedback continue to execute in the core. No sphere is claimed. Stage 32 does not prove Euclidean noncardinal lengths, 3D geometry, pi, arbitrary complex algebra, or the original metric entropy equation.

Tests: seven ordinary waves; counter W26; exact two-wave journal replay; symbolic index/physical separation; observer trace and event extraction. Pygame unavailable in test environment, so window/display/touch runtime unverified. See EIE32_results.txt and cumulative limitations log.
