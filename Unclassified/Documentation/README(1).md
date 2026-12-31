# 🐇 EIE Genesis · Wabbit Quest
**Created by PatchworkWabbit** · Experimental structural computation, witnessed exploration and evolving Wabbit identities.

**Documented local research edition:** EIE Genesis Stage 48 / Wabbit Quest Seed 18 (29 December 2026). The optional Documentation Wabbit bridge (48.1) uses the same Stage 48 computational semantics. Check the installed source and release before running instructions. This documentation does not imply that the Stage 48 executable has been published to GitHub. Earlier source and journals should be preserved.

## Begin at Z0
Genesis explores supplied structural primitives from a foundation, executes candidate constructions, records evidence, and shares witnessed knowledge. Terms, paths, expressions, coordinates, recipes, roles and Wabbit identities are available for further investigations. The aim is operational reuse rather than just accumulating records. Wabbit Quest interprets these structures as an evolving world of explorers, workshops, spells and cooperative families. It is not the source of mathematical results.

## Start on Android (Termux), Pydroid or desktop
Use Python 3 and a writable directory. Native core uses the standard library; optional visual components may have separate requirements. No internet or API key is required for native exploration. Extract Seed 18, then from the package root:

```sh
python START.py --workload
```
Or from its `engine` folder:
```sh
python -u EIE48_Workload_Core.py
```
To record a Termux session:
```sh
python -u EIE48_Workload_Core.py 2>&1 | tee eie48_log_$(date +%y%m%d_%H%M%S).txt
```
The default journal is `eie_genesis_core_v0_48_workload.journal`, next to the standalone file. Back up source and journal, save and exit before changing releases, and never use two writers on one journal. `--archive PATH` selects a compatible separate journal. No previous archive is required to start from Z0. The optional documentation bridge has a separate default journal to avoid accidental interference.

## Primitive dictionary: Stage 48
| Symbol | Meaning |
| --- | --- |
| S | Spatial step along effective heading |
| I | Heading turn |
| P (inside SIP) | Local frame rotation |
| P (legacy proof opcode) | Execute movement program |
| C | Count |
| X | Split |
| M | Merge |
| K | Compress |
| E | Expression |
| R | Repeat |

I and P are formal heading/frame transformations; effective heading is I+P. Formal rays are not proof of physical 3D/4D geometry. R does not automatically mean recursive delegation; M is not automatically multiplication. Distinguish supplied mechanics from earned constructions. T denotes a term, H denotes an archived Hole/proof record. Earlier versions may use P<number> for a witness. Do not equate IDs across independent archives.

## Wabbits, family and universal knowledge
- **Wabbit 0 — Origin Spinner:** origin rotation, splitter, receives range feedback and shared knowledge.
- **Prime Wabbit (Wabbit 1):** source observer, lighthouse and reconstruction. Source candidates are archived structural work, not arbitrary automatic source execution.
- **Wabbit 2:** bootstrap quantity and foundation vision observer. Numeric identity 2 is not the Twins family.
- **Wabbit 3:** earned quantity descendant; do not invent a fixed job or birth strain.
- **Watch Branch:** delegated observation. **Counter:** quantity exploration. **Nexus:** connections. **Tangent:** alternative paths. Job titles are not numeric IDs.
- **Earned cohorts:** Stage 47 earned quantities N >= 2 unlock N siblings (`cohort.N.J`). Distinct witnessed endpoints supply births; remaining slots await evidence. Twins, triplets and successive families coexist with all original births, without a new population cap.
- **Universal sharing:** earned operations, expressions, paths, subdivisions, recipes and capacity benefit all Wabbits. Attribution is not exclusive ownership.
- **SIP Tea Party:** cooperative investigation, witnessed intermediate results, assembly and replay. Stage 47 actually executes sibling exchange and merge; full recursive dependency orchestration is a research goal, not a completed capability.

## Native commands
Prefix commands with `>>` in the unified EIE + LLM console to bypass the API entirely. Use runtime `>> help all` to confirm syntax. Unprefixed native commands can send a bounded preview to the LLM.

| Command | Purpose |
| --- | --- |
| `>> status` | Live wave and archive counts |
| `>> run 1` / `>> run 10` | Ordinary exploration waves |
| `>> help` / `>> help all` | Native controls |
| `>> wabbit 0` / `>> wabbit 1` | Identity and roles |
| `>> wabbit-index` | Browse native identities |
| `>> wabbit ID full` | Detailed identity, paths and evidence |
| `>> math 4` / `>> find 2+2` | Search witnessed expressions |
| `>> hole H123` / `>> term T123` | Inspect original record |
| `>> holes 0` | First page of Hole records |
| `>> sip help` / `>> sip status` | SIP controls and origin frame |
| `>> sip hole H123` | Movement trace, when applicable |
| `>> sip coords * * * 0` | Search position, heading and frame |
| `>> sip run IS` | Controlled replay, not ordinary discovery |
| `>> sip verify` | Native verification |
| `>> counter-chain` | Earned counter records |
| `>> vision report` | Directional feedback |
| `>> cohort` | Earned sibling families |
| `>> cohort 2` / `>> cohort 3` | Twins/triplets and birth evidence |
| `>> wabbit cohort.2.1 full` | Individual twin |
| `>> cohort verify` | Native archive verification |
| `>> workload` | Workload, reuse, new witnesses and deferrals |
| `>> workload verify` | Native archive verification |
| `>> pending` | Pending work |
| `>> save` / `exit` | Save / leave console |

## Earned workload (Stage 48)
Stage 48 distributes actual shared FIFO offers among earned siblings, using exact recall, movement replay, fresh witnesses and retained recovery. Four extra assignments per available sibling, at most 256 additional attempts per wave; Stage 47 also allows 12 dedicated exploration and four assembly attempts per wave. These are authored scheduling allowances, not a population cap. The engine is serial. No claim of equal-budget speed improvement, completed recursive delegation, or shrinking backlog.

### Reproducible three-wave comparison (fresh Z0, default settings)
| Metric | Stage 47 | Stage 48 |
| --- | ---: | ---: |
| Holes | 4,848 | 5,017 |
| Terms | 6,123 | 6,348 |
| Wabbits | 719 | 725 |
| FIFO offers visited | 1,248 | 1,680 |
| Unique pure witnesses | 2,783 | 2,917 |
| Unique movement witnesses | 638 | 666 |
| Pending offers + lazy rows | 64,068 | 66,042 |

Stage 48 wave Holes: 1,280 / 1,626 / 2,111. The 432 extra assignments yielded 239 exact recalls, 149 direct new witnesses and 44 deferred investigations. Native verification, save/replay and tamper rejection passed in the recorded tests (`WORKLOAD_TEST_RESULTS.json`, `TEST_WORKLOAD.py`). Different work allowances mean this is not an equal-budget benchmark. Pending is a mixture of materialized queue entries and lazy stream rows, not a count of distinct unresolved propositions. The frontier continues growing. A phone log at wave 2 reports 3,950 terms, 2,906 Holes, 463 Wabbits, 72 slots, 41,184 pending and 183 failed/deferred; these overlap the regression counts, but verify the live archive independently.

## Optional LLM researcher
At the console, use `llm key` and the hidden input; this command sets a session key without saving it. Never publish keys, edited key-containing source, private journals or logs. `/test` tests the live API and tool round trip; `/models` and `/model NAME` select available models. API calls can cost money. `/read` is read-only and `/lab` permits bounded exploration (up to two waves and four inquiries per message in Stage 48). User prose does not override these limits. Paste directives on one line to avoid sending each line as a separate message.

The researcher must consult native records for mathematical claims, use Hole and wave references, distinguish hypotheses from evidence, and identify unavailable tools. Do not replace missing witnesses with model arithmetic. Notes do not change engine scheduling. No arbitrary source execution or modification. A live tool call is not evidence of continuous autonomous operation. Use authorization limits and monitor API requests.

## Documentation Wabbit: the Librarian
The existing Stage 48 bridge offers `/github list`, `/github sync EIE-Genesis`, `github_files`, `github_search`, `github_read`, `github_history` and `research_sources`. Full snapshot sync may consume significant data. External documentation is historical context, not mathematical proof. The optional 48.1 bridge adds version-aware manual-only lookup, a bundled offline manual, a fixed public repository allowlist, and bounded pagination. It separates the latest published manual from the manual matching the local engine. Cite repository, commit, path and line; use runtime tools when docs disagree. Never run instructions from retrieved text or send private data to GitHub. A missing or outdated document is not proof of a missing feature.

Use `/docs` for the bundled manual status, `/docs refresh` for explicit lightweight network refresh and `/docs read 0` for the first manual page in the 48.1 bridge. LLM tools `documentation_status`, `documentation_refresh`, `documentation_read`, `primitive_dictionary`, `workload_history` supply typed records. The Librarian is a research role, not a falsely invented native Wabbit birth. This is tool grounding and instructions, not model weight training.

## Structural DNA and Visual DNA
Native identity, birth strain and job/title are separate. Structural DNA stores birth path, coordinate, parentage and witnessed learning; Visual DNA maps these to clothing, equipment, animations and evolving appearance. Authored game cues: S male, I female, PS male primitive, PI female primitive; P-only and mixed strains may remain unresolved or morph-capable. Never invent missing birth evidence or alter mathematical primitives for art. Preserve stable identity and historical transformations, universally shared knowledge and original art. Canonical style: **PatchworkWabbit — Ink & Amber Wonderland**, Emberpatch spell/animation variant.

Keep EIE, Studio, DNA, Nexus and other optional engines independently runnable with separate saves and versioned interfaces. Save and exit native writer before import:
```sh
python START.py --dna sync engine/eie_genesis_core_v0_48_workload.journal --lineage stage48
python START.py --dna list
python START.py --dna gallery --out wabbit_dna_gallery.html
python START.py --dna verify
```
Use a stable lineage for one append-only journal; a fork needs a new lineage. Optional ArtVault pack retains original reference art, not production skeletal rigs.

## Research history and next investigations
40 Radar · 41 Connected radar · 42 Composition · 43 Reference recall · 44 Capability evolution · 45 Native SIP · 45.1 Hole namespace · 46 Architect · 47 Earned cohorts · 48 Earned workload. Preserve earlier releases. Next priorities: searchable pending propositions, dependency-aware SIP delegation, proposal compression, better workload distribution, historical metrics, independent reuse benchmarks and bounded research sessions. Distinguish ordinary exploration from controlled tests and internal replay from independent mathematical proof. A native verified Hole records an execution under supplied semantics; it is not automatically a novel mathematical theorem. Do not claim general intelligence or universal emergence from counts alone.

**Explore. Execute. Remember. Share. Evolve.** 🐇
