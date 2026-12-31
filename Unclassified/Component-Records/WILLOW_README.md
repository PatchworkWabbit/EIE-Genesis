# Wabbit Quest v0.19 — The Programmer's Gateway

Additive release for v0.18. Council server remains v0.18.0, native EIE unchanged. Python 3.11+; standard library. Use a writable folder. Stop other processes using the same data before running. No API keys or network calls are required for this lab.

From `Librarium`, `python -u START.py` opens a menu for Council gameplay, Python Portal, or the lab catalogue. `python START.py portal` deliberately opens the interactive Python prompt. `python START.py play` runs the existing local Council server; open Chrome at http://127.0.0.1:8774/ and leave Termux running. These are alternative modes, not concurrent writers. All previous standalone commands are retained. There is no automatic multi-engine background orchestration yet.

## Experiment

In the Python Portal (`>>>`, do not type the prompt):

```python
lab.catalog
n.search()
```

Use an actual witness ID from `n.search()` (or create one explicitly with `r=n.explore(anima,"SSSIIP")`). Researcher must be a registered workspace. To use Anima, for example:

```python
r = n.explore(anima, "SSSIIP")
recipe = lab.discover(anima, r['witness'])
print(recipe['graph'])
lab.library('role:babel')
lab.apply('role:babel', recipe['id'], r['witness'])
lab.verify()
```

This writes local mini workspace and recipe evidence, not a native Hole. The generic recipe can be reused with other bounded witnessed programs. `exit()` closes the portal. `lab.library(reader)` accepts any registered reader, including future Foundry specialists, and retrieves the common local recipe archive. `lab.apply` explicitly replays a recipe on the recipient's current state and publishes its SIP witness in the existing workspace library. Existing exchange refreshes can distribute those SIP witnesses, not the new call graphs. No automatic Python recipe adoption or peer export is implemented.

Willow Amberleaf's stable recorded ID is `role:foundry-9acdf986d701040547e33d05`. The regression creates her by reproducing the v0.15 native:0 observed-action `SSSII` compression experiment in a fresh archive, through the original Foundry and Babel profile machinery. It does not silently create her in an existing player's save. Inspect `c.d.c.profiles()` to check which specialists exist. If Willow is present use her exact registered ID as `lab.discover` researcher instead of Anima. Do not assume every saved world has her or that repeating the experiment in a populated world releases a duplicate; Foundry may recruit an existing provider. For an explicit local Foundry experiment, `w=n.explore('native:0','SSSII')`, `g=c.d.c.goal('native:0','compress',source=w['witness'])`, `out=c.d.c.process(g['id'])`; inspect `out` before requesting a profile with `c.d.c.profile(out['provider'])` (only for a released Foundry role). This modifies local workspaces, not native exploration state.

## Research limits

Host provides five reviewed native functions and their input/output type contracts, typed inputs, a sample constant S program, and full-trace equality objective. Actual Python signatures are introspected. A bounded dataflow search enumerates calls/wiring rather than supplying the successful composition. It accepts the first graph that matches 11 replay examples (8 starts including the original witness, plus 3 other programs). It is not general Python synthesis, unbounded learning, autonomous discovery of the interpreter or mathematical proof of all possible inputs. The executable recipe is a structured call graph; no candidate eval/exec, arbitrary imports, shell, networking, or file operations. Search and comparison are host-side, with existing native SIP kernel semantics; no CPU arithmetic rules added to native EIE. This is a new adapter, not a native primitive. The human Python Portal remains unrestricted trusted local Python; never paste unknown code. No private Chronicle text is accessed. Recipe and receipt records are hashed and rechecked against core and witnesses, not cryptographically signed against a malicious local owner.

Run `python TEST_WILLOW.py` for the isolated regression. `python willow_lab.py verify` checks the current archive. See WILLOW_TEST_RESULTS.json and WILLOW_MANIFEST.json. Existing v0.18 player save can be preserved by copying only new files into its Librarium folder; back up the save first. Do not overwrite your existing data directory with the full package's starter database. The full release includes the original v0.18 starter data, not your phone's live save.
