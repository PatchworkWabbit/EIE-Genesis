# Wabbit Quest — Roots of Possibilities
## Modular edition 0.3.0 · PatchworkWabbit — Ink & Amber Wonderland

This new package retains Studio v0.2's world, spells, native adapter and SIP Tea Party game-side experiments. It adds standalone Wabbit DNA, Nexus, ArtVault, Mega Wabbit and Launcher. The EIE research core itself is **not modified or bundled**. All executables use the Python standard library; no API key or internet connection is required for the offline game prototypes. Python 3.10+ is recommended. Keep the package together: standalone means each executable can run without starting another engine, not that shared Python modules and artwork can be deleted.

## Quick start — phone or laptop

Extract the whole ZIP into a new writable folder, not over v0.2. In Termux, navigate to the extracted `Wabbit_Quest_Modular_v0_3` folder (the exact location depends on your unzip app):

```sh
python Wabbit_Launcher_v0_1.py
```

Open `http://127.0.0.1:8771` in Chrome or another browser. Use the actual Start Studio button and open Studio at `http://127.0.0.1:8770`. Keep Termux running. Windows can use `py` in place of `python`. The launcher creates `game_data/` in this folder; its child Studio has a separate connected or offline save folder. Closing the launcher gracefully stops only the Studio process it started. Close Studio using its launcher stop button before closing Termux if possible. Do not run two writers against one engine JSON archive. Local server access is restricted to loopback, with a per-session action token. The event archive is trusted local storage, not an authenticated distributed system.

### First connected adventure

1. In Launcher, create Emberpatch or another Wabbit. Select a family and optionally override the seeded cosmetic traits.
2. Begin a Mega Wabbit machine and assemble seven dependency-ordered parts. A completed machine can search the Nexus event archive.
3. Publish the ArtVault catalogue if desired.
4. Keep Connect to Nexus checked and Start Studio. Open Studio and Start Game / Continue.
5. Press **Sync connected engines** in Studio. Select the identity you created. Its persistent portrait and traits appear on the character card, and machine status and catalogue count are visible. Cast spells, explore realms and try the existing 576-action tea party.
6. Sync again to publish committed game events into Nexus. Reopen the same connected world later to catch up. Uncheck Connect to Nexus before launching to use a separate offline world instead.

The selectable identity panel is a functional data/profile view; the moving canvas character still uses the provisional v0.2 sprite. Custom traits do not yet redraw its full body or change mathematics. Machine completion is a local dependency-checked game construction, not actual hardware, native EIE proof or self-rewriting software. Recall searches existing local events; no compressed lookup speed benchmark is claimed.

## Independent executables

All CLI commands below are run from the extracted package folder. Each module has its own state; `--bus` is optional except where sharing is required. CLI default state folders differ from the launcher-owned folders; this avoids accidental concurrent writes.

| Component | Start / example | Own data |
|---|---|---|
| Studio 0.3 | `python Wabbit_Studio_v0_3.py` | `world_data/` |
| Nexus 0.1 | `python Wabbit_Nexus_v0_1.py status` | `nexus_data/events.sqlite3` |
| DNA 0.1 | `python Wabbit_DNA_v0_1.py create Emberpatch --family nexus` | `dna_data/identities.json` |
| Mega 0.1 | `python Mega_Wabbit_v0_1.py start "Living Library"` | `mega_data/machines.json` |
| ArtVault 0.1 | `python ArtVault_v0_1.py verify` | immutable `assets/`, `ART_MANIFEST.json` |
| Launcher 0.1 | `python Wabbit_Launcher_v0_1.py` | `game_data/` |

For independent connected runs, choose the same bus path, e.g. `nexus_data/events.sqlite3`:

```sh
python Wabbit_Nexus_v0_1.py status
python Wabbit_DNA_v0_1.py --bus nexus_data/events.sqlite3 create Emberpatch --family nexus --traits '{"accent":"amber"}'
python Mega_Wabbit_v0_1.py --bus nexus_data/events.sqlite3 start "Living Library"
# Copy the machine id printed above:
python Mega_Wabbit_v0_1.py --bus nexus_data/events.sqlite3 advance MACHINE_ID
python ArtVault_v0_1.py --bus nexus_data/events.sqlite3 publish
python Wabbit_Studio_v0_3.py --bus nexus_data/events.sqlite3 --data connected_world
```

The Mega command advances one stage each time. `list` and `--help` display identities, machine IDs and available options. `python ArtVault_v0_1.py gallery` writes a local browser gallery HTML file. Its printed file URI may need to be opened from your file manager on Android. The launcher serves the gallery over HTTP instead. `python Wabbit_Nexus_v0_1.py pull --after 0 --limit 100` retrieves an event page. A launcher-owned Nexus uses `game_data/nexus/events.sqlite3` instead; explicitly use that path when sharing with Launcher. Do not point CLI writers at launcher-owned DNA or Mega saves while Launcher is running.

## EIE Genesis: separate engine, optional connection

The new Nexus adapter reads a **copy** of a committed Research 43 journal, loads it with your trusted local core, requests native verification, and publishes a bounded snapshot of movement edges and Wabbit roles only if verification passes. Use a stable unique `--lineage` for each independent journal history; do not reuse a lineage for unrelated fresh runs or divergent branches. Do not edit core files to add keys; use an unmodified trusted source. Keep a journal backup and export a consistent committed journal (prefer a saved copy of an idle engine). Example with the launcher bus:

```sh
python Wabbit_Nexus_v0_1.py --bus game_data/nexus/events.sqlite3 export-eie --core /path/EIE43_Recall_Core.py --journal /path/committed_copy.journal --lineage genesis43-main
```

The default snapshot scans 300 proof records and 100 Wabbit identities; repeat using `--after` and `--wabbit-after` based on the reported `proof_next` and `wabbit_next`. `--limit` controls proof scanning (maximum 500). DNA's Sync imports native identity references, ancestry and operation counts, assigning stable cosmetic seeds; repeat sync for further pages. Studio imports visual topology connections and labels them as an EIE snapshot with proof IDs. Its entry gate and positions are artistic projections, not native movements. Native snapshot events are separate from game-generated events. Native verification is called by the adapter but has **not** been tested here against the real Research43 core; automated tests used a labelled fixture. A source that falsely reports verification could still produce false data, so only use trusted source/journals. The local event bus is not a proof authority.

The existing optional `--eie /path/EIE43_Recall_Core.py` Studio v0.2 adapter is retained, with its own separate journal and the v0.3 data folder. Its native queue and construction functions remain experimental. No live two-way interprocess native spell submission exists yet, and no native 500+ action cooperative proof has been established by this package. EIE can continue independently without Nexus or Studio.

## Compatibility contract and upgrade rules

Nexus uses SQLite and the `wabbit.nexus/1` event envelope: source, component version, kind, evidence class, origin, payload, deterministic SHA-256 content ID, monotonic database sequence. It records capabilities, not process liveness. Identical event content is deduplicated. Consumers pull bounded pages and persist their own cursor; a database instance ID prevents accidental reuse of a cursor with another bus. Game, asset and research snapshot evidence classes are distinct. This first protocol is same-machine, manually synced, and lacks remote transport, schema migration tooling and distributed worker orchestration. It is not cryptographically authenticated; SHA-256 checks integrity, not who authored an event. Use new data folders for incompatible versions and back up the whole game_data folder plus any standalone data folders.

Wabbit DNA uses a stable identity namespace and seed. Native identities are namespaced by journal lineage. Unknown native families are presented as generic explorers, not as proven new native roles. Original five archetypes use cropped portraits from the exact approved reference; other portraits derive from the extended concept sheet. Cosmetic data is separate from native history. All native earned knowledge remains under EIE's own sharing semantics. No asset or class gates native mathematical knowledge.

ArtVault preserves actual original bytes, including animated GIFs, and 10 portrait derivatives. The style reference is **PatchworkWabbit — Ink & Amber Wonderland**. Underland is dark monochrome ink with selective amber; Skyland is colourful; Wonderland is lush; inverse worlds are violet/cyan. The original reference image, family sheet, spell concepts, character selection, DNA template, Emberpatch character sheet, gameplay and system flows, village and clockwork animations are included. Exact image generator seed/settings were not available. The assets are concept sheets and loops, not aligned production sprite sequences; they do not yet constitute a generated 3D world or LLM animation model. Do not upload private original photos or credentials publicly unless you deliberately choose to.

## Verification

Run `python -m unittest -v test_studio test_tea_party test_modular` and `python smoke_http.py`. See `Wabbit_Modular_v0_3_TESTS.txt` for observed tests. The JavaScript was syntax checked and the actual loopback HTTP endpoints were exercised; visual browser performance, Android/Windows devices and the real EIE adapter remain unverified. No previous release or journal was modified. No GitHub write was attempted. `STUDIO_V02_HISTORY.md` is retained for historical documentation only; use this README for current filenames and instructions.

Next: native bridge testing, actual character layer rendering, richer independently executable SpellForge, LLM recipe director, production asset extraction, procedural walkable scenery, native job submission and tested interface compatibility across upgrades.
