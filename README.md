# EIE Genesis v0.1.0 — Stage 1

Independent experimental engine. Python 3.8+; standard library only; no internet or packages needed. This does not modify any older EIE source or archive.

## Start on Android / Termux

Download `eie_genesis.py` and place it in a writable folder. In Termux:

```sh
termux-setup-storage
cd ~/storage/downloads
python eie_genesis.py
```

If Python is missing: `pkg install python`. If the file is in a different directory, change to that directory first. On Pydroid 3, open the Python file and run it. The archive is written in the current working directory; use `--archive /path/to/file.json` to choose a different writable location.

Start with `help`, then `run [1 10]`, then `lookup 1`. `lookup [1 4]` includes both boundaries. `run [11 20]` extends a saved run; overlapping ranges verify existing counters before adding new ones. Skipping unavailable counters is rejected. `run` advances one counter. `debug help` opens a separate help menu.

### Navigation

- `lookup 1` or `1`: all recipes born in generation 1, symbolic evidence, search paths, wabbit identities and diagrams.
- `lookup class`: separate counter, recipe, wabbit, direction, endpoint, slot, role, discovery, master classes.
- `lookup class recipe`: browse IDs; `lookup path R4:E` draws and describes one route.
- `lookup class endpoint 0`: origin-ending paths; positive values match radial step counts, not arbitrary algebraic expression values.
- `lookup class wabbit W10:E`: wabbit identity, ancestry and recipe.
- `lookup discovered` or `discover`: evidence records; `discover recent 1`: most recent run only; `discover class split`: split records only.
- `debug verify`: replay archived paths; `debug replay [1 4]`: bounded verification.
- `debug clear`: clears only debug messages. `clear` clears screen only. Neither deletes discoveries.
- `runs`, `status`, `save`, `exit`.

A fresh run generates `eie_genesis_v0_1_0_archive.json`. Saves use temporary-file replacement and a SHA-256 checksum. Keep backups; a checksum detects accidental changes but is not a signature or a substitute for backups. No archive is bundled as the default starting state.

## What the foundation implements

Successor words grow by appending S. At the first four counters, the supplied four-state orientation graph is revealed; its closure is replayed. Each subsequent successor opens one symbolic midpoint on the least-refined live arc. Existing rays inherit their previous wabbit endpoint, and the next radial path is extended with one step. New rays start at zero with a recorded founder. Every route is retained in raw form and compared to its expandable parent-linked representation. Cached endpoint extension is checked against raw primitive replay. Search wabbits share the same archive and slot frontier. A few mixed cardinal paths are scheduled for exploration. No trigonometry, pi or complex arithmetic library is used.

This is an executable seed, not a completed autonomous geometry engine. The orientation graph, symbolic midpoint operation, radial scheduling and lattice steps are supplied; no Euclidean circumference or pi has been discovered. Subdivided rays are symbolic coordinates, drawn as rays rather than fictional geometric angles. See cumulative limitations log for remaining work.

## Test

With `test_genesis.py` in the same directory:

```sh
python test_genesis.py
```

Tests run on isolated temporary archives, never on the default archive. `test_results.txt` contains the observed test output. `sample_run.txt` is output from a separate sample archive.
