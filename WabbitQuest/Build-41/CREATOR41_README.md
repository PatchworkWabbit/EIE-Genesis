# Wabbit Quest 41 — Creator's Gateway & Scientia Genesis

Two complete editions, identical Python code: Creator Edition (lean, without the 12 Build40 personal concept PNGs) and PatchworkWabbit Edition (original concept PNGs and reference index). The separate Ink & Amber pack contains all 12 original images, unmodified, and declarative palettes. All previously audited Python sources are retained. Legacy seed/UI art and historical documentation remain in both editions for backward compatibility. Creator Edition is not a scrub of every historical brand reference. No external API or third-party library is required for the new foundations.

## Start in a new folder

    py -3.13 -u START.py portal
    py -3.13 -u START.py portal --data C:\path\to\copied\data
    py -3.13 -u EIE57_Creator_Gateway_Core.py
    py -3.13 -u Scientia41.py explore --budget 18
    py -3.13 -u Scientia41.py verify

Copy the complete old data directory while all old writers are stopped; use only the copy. Shared native Stage48 journal semantics/format remain unchanged. Standalone Stage57 starts from Z0, has its own journal, and does not require any earlier source or journal. Scientia41 has its own atomic JSON archive, for one local writer at a time. Do not point standalone Scientia directly at a live shared research file. Read the Build40 documentation for previous interfaces.

## Integrity repair

All eight native proof-tuple fields are captured as SHA256 seals as the native engine generates the proofs. Existing replay journals regenerate these seals when reopened, without rewriting earlier proof records. Verification compares every captured field before the inherited mathematical verifier. Standalone Stage57 and the shared runtime use the same guard. The new guard is deliberately not a claim of authentication: an attacker able to rewrite executable code, generation process, and all saved hashes is outside scope. It detects post-generation mismatches and does not independently prove semantics of every metadata field. Other auxiliary non-proof stores retain their earlier verification limitations. No new arithmetic or privileged access.

## Disciplinary foundations and science

`> disciplines` lists the 12 supplied interface vocabularies. These are declared starting concepts, NOT 12 fully executable independent disciplinary engines. `> science-names` lists 18 approved scientific vocabulary pools, with earlier names retained. Psychology and mathematical science are added to the registered role catalogue; the 12 Master definitions are unchanged. Praxis's own canonical role:foundry-9acdf986d701040547e33d05 is registered on clean seed, rather than using Tech Writer as the current proxy. Prior proxy records remain historical. Old names, ancestry and character keys are not rewritten.

Scientia41 is a standalone abstract graph-rewrite experiment workspace with supplied three-node environment and connect/disconnect primitives. It enumerates actual baseline sequences and candidate deletions, records complete traces, supported/rejected endpoint hypotheses and the most recent consulted successful reduction. The Hunch candidate generator and bounded enumeration are supplied; Consult presently records a relevant earlier result, not an autonomous reasoning/planning system. A shorter equal-endpoint sequence becomes a reusable experimental capability; a different actor can actually execute it to earn an adoption record. Results are model-local, not new native Holes, real chemistry, medical conclusions or independent discovery of physical laws. The shared adapter validates a native movement witness and links its snapshot/Hole/hash as context; the graph environment does not derive graph rules from that native witness. Existing native motion experiments remain available. Future domains need distinct executable model kernels, evidence adapters and independent tests. No domain-specific medicine, chemistry or psychology simulator is claimed.

The explicit research command chooses up to eight eligible actual native identities, preferring waiting/unused identities, excluding W0/W1/W2 and existing native reserved/busy workers. Their graph experiments use separate research workspaces, without interrupting or reassigning their native jobs. This is bounded host scheduling, not autonomous/recursive workforce conscription. Every researcher retains identity and history. Actual experiment and adoption contributions can earn Empiria and Methodia respectively and a replay-backed game research title; specialist role labels alone still do not grant qualifications. Unresolved occupations remain provisional. A complete arbitrary cross-profession discovery engine is future work.

## Creator packs

Copy `creator_template41` into a new folder, edit `pack.json`, and add your own PNG/JPEG files (single-folder basenames, each <=20 MiB, total <=128 MiB). `styles` defines named six-digit RGB palettes and line width 1–8. `lore` is local user-provided text. `assets` entries have `file` and `family`; the family tag is a creative reference, not computational genealogy. Packs cannot contain executable code, change proof semantics or silently rename a native identity. Basic image signatures and size/path constraints are checked; this is not a malware scanner or full image decoder.

    py -3.13 creator41.py validate C:\path\to\my-pack
    py -3.13 creator41.py install C:\path\to\my-pack --destination C:\path\to\copied\data\creator-packs

Install into the same data directory the portal uses (default Librarium/data/creator-packs). The importer stores immutable versions under ID/digest and does not overwrite another version. If more than one version of the same ID exists, the current stroke command refuses an ambiguous selection. Install the optional art pack the same way, if desired. Pack reference images are accessible through `> creator-packs`; importing them does not automatically change the legacy Build40 renderer or game scene assets. User-supplied art is separate from native mathematical evidence. The supplied Ink & Amber reference art in the full edition remains available under `> art-references`.

The new stroke renderer takes a verified movement program and maps its action symbols into a supplied aesthetic four-direction projection. It retains SVG, recipe, exact source hash and stable character key. This is an exploratory visual primitive (not native coordinates, not high-definition generated character artwork). It allows user-defined palettes while preserving identity. Earlier Build40 procedural avatars and original artwork remain independently available. No arbitrary user-code execution, learned render model, complete custom game/lore editor or autonomous HD image synthesis is implied.

## New universal read commands

    > disciplines
    > science-names
    > proof-integrity
    > workforce
    > research-lab
    > capability-ledger
    > creator-packs
    > creator-art counter.1.echo

All earlier lookup commands remain. Use `>> lookup ...` for direct reads, and `engine.lookup(actor,query)` for shared native access. The new standalone core exposes `lookup disciplines`, `lookup science-names`, `lookup proof-integrity`; the independent graph lab uses its own CLI and archive. Shared portal explicit local commands (run an ordinary wave first and inspect the source Hole):

    >> research explore H16 18
    > capability-ledger
    >> research adopt role:foundry-9acdf986d701040547e33d05 TRIAL_ID
    >> research verify
    >> creator stroke counter.1.echo H16 blank-canvas:neutral

H16 is an example; select an existing P Hole in your actual archive, preferably with nonzero S actions for visible strokes. Use a full capability ID for adoption. A different actor must adopt it. The new commands use existing human/native/specialist read routes; actual external LLM calls are not required and not tested. The graph and art source references remain local; never upload private user saves or credentials.

## Testing and remaining scope

Run separate bounded suites rather than a single monolithic regression: `TEST_CREATOR41_NATIVE.py` and `TEST_CREATOR41_SHARED.py`. The release includes separate test logs; interrupted or incomplete tests are explicitly marked. Ordinary wave-one verification is not a broad multiwave/endurance regression. Full live migration, full legacy command regression, all-domain experimental adapters, automatic cross-discipline/recursive recruitment, all visual workflows, independently emerged HD art, and full model routing remain future verification/work. See CREATOR41_TEST_LOG.txt for observed results and CREATOR41_MANIFEST.json for exact preservation. Both editions are standalone complete downloads; the optional art pack is not a requirement to run either.
