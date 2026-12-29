# Multiworld Librarium v0.2 — Game Tech Writer Wabbit

PatchworkWabbit / Ink & Amber Wonderland. Companion to EIE Genesis 48 and the Master Library v0.1. No age rating is imposed. The original five native engines, verified seed database, and separate shared native journal are preserved.

## Start (offline, Python 3 standard library)

Extract the whole package, enter `Librarium`, then:

```sh
python -u master_library.py serve
```

Open `http://127.0.0.1:8768/workshop` in your browser. Use the invite token printed in the terminal. Enter a player name and world ID, such as `wonderland`, then open/create that world. The original Master Library is at `/` and remains available. Different named worlds have separate game designs and dialogue archives; they share one native EIE journal and historical library. This is a local/trusted-LAN prototype, not a deployed online service. Player names are labels, not authenticated accounts; any invite holder can access the named game worlds. Do not expose the server to the public internet.

## Example game workshop

1. Ask: `Make a violet lantern size 6 speed 3` and name it `Moon Lantern`.
2. Review the tested candidate, including its W0 Hole and simulation checks. Click Approve release.
3. Interact to activate the lantern; tick to advance the game state; reset to return to its starting state.
4. Request `Make the lantern azure speed 5` using the same world and name. Approve the revision. The original version remains in the archive; unchanged parameters are inherited.
5. Open another world ID `skyland`. Ask for a `verdant garden speed 4`. Approve, interact and tick to see the growth counter change. This does not modify the first world.
6. View Python to inspect the generated `design()` program and test receipt.

Supported behavior templates: lantern, bridge, portal (toggle); garden (growth); clock, wabbit, library, crystal (cycle). Custom names and bounded parameters are supported. Unknown or ambiguous requests ask the player to choose a supported template. Bridges/portals currently have toggle-state behavior, not geographic traversal. The browser is a functional schematic game workshop, not the finished illustrated Wabbit Quest scene.

## Cooperation and provenance

- Original WEDE09 records shared (within this world) player observations, replies, induced language patterns and hashes. No raw dialogue is published to Nexus. This release opens a new per-world WEDE archive rather than automatically ingesting an existing user's private dialogue database.
- The writer retrieves a Stage 48 Wabbit 0 native movement Hole containing an actual SIP P frame action, retaining the full action data, source snapshot, Hole number, core/journal fingerprints and raw witness digest. It uses the witnessed action labels for game playback. It does not treat a native motion as a proof of an authored game mechanic.
- The bounded compiler produces an inspectable Python `design()` module. A restricted AST/literal reader verifies roundtrip and rejects imports, executable statements and arbitrary expressions. The game interpreter executes the supported object behavior, not arbitrary Python from player dialogue. This is a template-based first implementation, not autonomous Python algorithm invention or trained LLM weights.
- Tests check activation, inactive pause, playback, speed, reset, growth (garden), parameter bounds and reproducibility. Approved releases receive a stable game entity ID, a revision-specific programmed Wabbit ID, parent release, dialogue observation/turn and native Hole reference. Publishing also emits a `game.design.release` event into the workshop's independent Nexus SQLite database.
- The seven workshop stages are authored pipeline responsibilities, not seven autonomous native Wabbits. Native identity/birth/knowledge rules and computational source are unchanged. No new native proofs are created by the game-side experiments.

## Standalone command-line writer

Run separately only while the browser server is stopped (single writer).

```sh
python tech_writer.py --world wonderland --player Bunny ask "Make a violet lantern speed 3" --name "Moon Lantern"
python tech_writer.py --world wonderland --player Bunny release DRAFT_ID
python tech_writer.py --world wonderland status
python tech_writer.py --world wonderland action ENTITY_ID interact
python tech_writer.py --world wonderland action ENTITY_ID tick
python tech_writer.py --world wonderland source RELEASE_ID
```

The CLI uses the same archive and validation path as the browser. No API key or network connection is required. Optional WEDE09 LLM features are not invoked by the writer.

## Persistence and scope

Native journal and historical archive remain in `data/`. Game writer data: `data/tech_writer/worlds.json` (checksummed versioned releases and game states), `dialogue/<world>/dialogue.sqlite3`, and `nexus.sqlite3`. Keep backups and avoid multiple writers. Releases are rechecked against existing native source records and deterministic game experiment receipts at startup. The checksum is corruption detection, not an adversarial signature. Historical native archives should not be deleted while game releases reference them. No user secrets should be entered in dialogue.

Current limitations: generated programs use a bounded authored vocabulary; automatic novel algorithm construction, recursive autonomous specialist teams, full native DNA/Studio/ArtVault integration, cross-world sharing of approved designs, richer game physics, strong multiplayer permissions, and public hosting are future work. The current module publishes a versioned game event for downstream integration; existing Studio has not been modified to consume this new event. It does not self-modify or run untrusted Python.

## Verification

`python TEST_TECH_WRITER.py` and `python TEST_TECH_HTTP.py` (temporary test archives). Tested dialogue-to-release, revision inheritance, stale revision rejection, named-player approval check, duplicate release idempotence, two independent world states, interaction/growth, Python AST restriction, native provenance, Nexus publishing, unchanged EIE core and Hole count, restart/reload, tamper rejection, HTTP invite requirement and HTTP proposal/release/action/source retrieval. No external API calls. HTTP tests used localhost; no public or real multi-device LAN test yet. Prior v0.1 tests are retained separately.
