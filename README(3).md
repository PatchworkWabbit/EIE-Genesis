# EIE Genesis 48.3 — Shared Operational Spellbook

PatchworkWabbit / Wabbit Quest. Standalone successor to 48.2. Retains the native exploration kernel, documentation and operational query bridge. Adds a persistent, versioned host-side spellbook; no new mathematical primitive or birth rule.

## Start offline

    python -u EIE48_3_Spellbook_Core.py

`>>` still bypasses the LLM. `>> help all` includes the spell menu. Fresh default journal: `eie_genesis_core_v0_48_3_spellbook.journal`. The spellbook lives next to the selected journal at `<journal>.spells.json`; save and back up both files. No existing journals are overwritten by default. Compatibility with every historical journal has not been tested. Run one writer per journal and spellbook.

## Your first reusable spell

    >> eie_spell
    >> spell create investigate
    >> spell add investigate pending
    >> spell add investigate workload
    >> spell add investigate shortcuts
    >> spell cast investigate
    >> spell share investigate all
    >> wabbit 0 spells
    >> eie_spell investigate

`>> spell cast NAME` casts the current draft; `>> spell cast NAME REVISION STEP_OFFSET` casts a specific published version (revision 0 means draft). Three steps per page; follow `next_step`. Each step returns a bounded native report; use `/magic COMMAND` or `eie_command` for detailed paging. `>> spell show NAME`, `>> spell archive [OFFSET]`, and `>> spell recall NAME REVISION` let you inspect history and restore a prior revision into the draft. Recall does not overwrite published history. `>> spell share NAME all` rehearses the reviewed steps and publishes a content-hashed revision visible to all identities in this registry. The hash detects accidental record corruption; it is not a digital signature or proof of authorship.

## Let the researcher learn operational magic

`llm key` sets the session key privately. `/test` tests connectivity. `/read` keeps the researcher read-only. The LLM can discover and cast published spells via `eie_spellbook(action,name,revision,offset,limit)`, or use temporary `eie_spell(commands)` recipes. To authorize LLM recipe authorship, use `/lab` and `>> spell author on`. The `eie_spellbook_edit(action,name,command,revision)` tool can then draft, add, recall and publish reviewed recipes. `>> spell author off` or `/read` disables authoring. The switch is not persisted; API calls may incur charges. Native exploration limits are unchanged. No automatic arbitrary code execution, shell, run, save, ask, export or credential access through spells.

## Evidence and resource boundaries

Spells are supplied host-side operational recipes, not native Holes. Publication rehearses the commands without claiming mathematical discovery. Reports can be incomplete or empty; they do not establish a proposition. All published recipes are visible to all Wabbits in the local registry. Native Wabbits do not yet independently invent/cast recipes during ordinary waves. Each spell permits up to 12 steps and 64 published revisions; registry up to 128 names and 2 MB. These are host metadata allowances, not Wabbit population caps. A distinct shared Librarium registry is available in the v0.5 network package; no automatic cross-device sync is implemented.

## Regression

Run `python TEST_SPELLBOOK.py`. The offline regression checks actual CLI aliases, help, native `>> status`, draft creation, publication, recall, LLM dispatch authorization, tamper rejection, unchanged native state, and a one-wave native replay. See TEST_RESULTS.txt. Live model behavior is not tested. The inherited docs folder describes the Stage 48 baseline.
