# Wabbit Quest 37 — Wabbit Name Foundry

Complete continuation of Build 36, with a standalone Stage 53 engine. Original Stage 48 shared journal format and all earlier engine sources remain unchanged. The new capability is game identity metadata, not a mathematical primitive, proof, or evidence of autonomous language invention.

## Canonical Masters
W0, Prime, Praxis (formerly Willow Amberleaf), Babel, Anima, Forma, Da Vinci, Lens, Scriptura, Masque. Praxis is the family surname; Textrix is one selectable given name, never an extra Master or mandatory programmer name. W2 is the original Explorer, not an eleventh Master family. Existing role identifiers are unchanged. The roster reports whether each canonical role workspace is actually registered; no phantom birth or workspace is created.

## Name generation
`name_foundry37.py` freezes version 1 name pools. A deterministic SHA-256 seed over native identity, recorded parent, birth state and recorded proof boundary produces a given name from the family pool, a middle name from the shared vocabulary, and a stable character/visual key. Explicit recorded cohort birth SIP evidence also enters the seed; unavailable evidence remains null. Middle names are creative vocabulary, not evidence of ancestry. Native parentage is taken only from the engine. Architect affiliation is marked separately from native parentage. Specialist name families are authored role affiliations; registered anchors are exposed but no native genealogy is invented. A registered role identity's stable seed is its existing role ID. Canonical master names are aliases, not replaced IDs. Names are reconstructed deterministically rather than writing to or mutating proof journals. Identical names can occur; stable character keys and native IDs disambiguate them within a world. Independent forks with identical origin histories may share character keys; world-level fork namespaces remain future work. Later expansion of the vocabulary requires preserving v1 or a versioned migration. Future hybrid family names must be supported by actual lineage/collaboration evidence, not inferred from a middle name. No automatic title awards, artwork creation, new specialist births or autonomous naming research are claimed.

## Try it
Extract the complete ZIP into a new folder. To migrate, stop previous writers and copy the entire old data directory to a new location before starting:

```
py -3.13 -u START.py portal
py -3.13 -u START.py portal --data C:\path\to\copied\data
```

Read-only universal lookup:
```
> name-masters
> name-families
> names limit=12
> names offset=12 limit=12
> name 0
> name cohort.2.1
> name role:architect
> name-search Textrix
> name-family Praxis
> genealogy cohort.2.1
> wabbit 0
>> lookup name 1
```
`name-search` searches actual generated identities, not merely vocabulary; `name-families` shows available names. A name query without a target selects the requesting native or registered specialist, defaulting to W0 for a human/model. All role-specific requests are read-only. Python Portal: `>>> lib.start_world().name_sheet('0')` or `>>> lib.start_world().lookup('1','name 0')`. The model's existing opt-in `universal_read` tool exposes the same shared name catalogue, with no extra write rights. Original command and history pagination retained (offset/limit or existing output pager as applicable).

Independent full engine: `py -3.13 -u EIE53_Name_Foundry_Core.py`. It uses a separate Stage 53 journal. Native command `lookup name 0` or `lookup names`; Python `engine.name_sheet(id)`. Standalone has native names, not the separate workshop specialist registry. Do not point Stage 53 at an older journal; use Build 37's compatible shared interface to migrate shared Stage 48 data. A full copy of old user data is recommended; live 725-Wabbit migration has not been tested here.

## Verified scope
See NAMES37_TEST_LOG.txt and test scripts. Tests used isolated archives, not the user's data. Ordinary integrated wave 1 named 214 native identities and verified 9 cohort SIP-linked birth records, plus 22 registered specialist workspaces; archive reopening preserved every native name. Simulated model tool access, human and native routes passed. Independent Stage 53 ordinary wave 1 named 217 identities and saved/reopened a verified journal (1,288 proofs). The 143 audited original Python members are byte-preserved. No live API call, broad multi-wave regression, real player migration, or art generation tested. Names are assigned by a supplied algorithm and vocabulary, not autonomous emergence.
