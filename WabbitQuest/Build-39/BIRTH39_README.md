# Wabbit Quest 39 — SIP Birth Signatures

Complete continuation of Build 38. Independent Stage 55 starts from Z0, uses its own journal, and preserves all prior source members. Shared Stage 48 proof semantics and format are unchanged. This is semantic character metadata, not a new mathematical primitive or autonomously learned vocabulary.

## Naming constitution
First name = supported birth characteristic; earned middle names = subsequent witnessed accomplishments/contributions; surname = recorded native ancestry or authored specialist affiliation; titles = verified achievements; stable native ID and character key remain permanent. All eleven canonical Master names remain fixed (including Via and Praxis). All 207 approved v2 vocabulary entries and earlier source pools remain intact. No decorative middle names or unrestricted name assignment for new descendants.

## How the selector works
1. Obtain the recorded birth state, parent, identity and proof boundary. Use only explicitly linked pre-birth witnesses, never a coincidentally nearby Hole or subsequent achievement. The implemented links cover cohort births, Z0 proof-dependent births, composed SIP branches, explicit origin-tangent/angular/nexus events, and recorded counter endpoint births. Other birth kinds may only have a state record. No source is invented.
2. Verify the native archive before deriving character sheets/awards. For movement birth sources replay the complete recorded SIP program and compare the full trace and endpoint. Record structural features, source relationship, source Hole and proof boundary, output and birth state. Pure construction witnesses are not called executed movement.
3. Intersect the feature vocabulary with the actual family pool. Apply the documented rule priority. Compute a structural SHA-256 fingerprint of the source operation, exact source start/end/output, recorded birth state, source relationship and observed features. The structural fingerprint and stable character key only break ties among already eligible meaningful names; no unrestricted hash-to-pool selection. The rule vocabulary is supplied, not autonomously learned. For example, Nexus is an authored metaphor for program connection/composition, not a mathematical classification.
4. If no rule has an eligible family name, given_name is null and the display uses the stable native or role identity in brackets. A full recorded origin state alone supports a zero/origin name, explicitly marked as state-only, not a verified birth SIP program. No spiral classification or arbitrary frame metaphor is supplied. Later achievements do not replace birth evidence.

Ten implemented classification rules (not all exercised by ordinary wave one): subdivision, angular sector, I-only nonzero rotation closure, P frame change, outward step, recurrence of adjacent identical nonzero actions, explicit program composition, heading change, nontrivial position change, full origin state. `birth-rules` exposes the exact authored rules and candidate names; `birth-signature ID` exposes selected rule, eligible names, structural fingerprint, selection digest, provenance and provisional reason. No need to infer significance from a name alone.

## Historical names / migration
On first shared upgrade, existing identities are marked in `birth39_history` in MasterLibrary.sqlite3, retaining the old v1/v2 given name, original birth full name, previous full name as alias, character key, visual seed, actual parent and all earned awards. The current displayed first name becomes semantic if supported, otherwise the stable ID placeholder. Historical names are explicitly non-semantic; they are not erased and not retroactively claimed as earned. Copy the complete existing data directory, including the earlier legacy38 table and new birth39 table. Digest checks are integrity checks, not authentication against deliberate deletion. New identities use v3 semantic selection. Unsupported specialist birth evidence remains provisional, except canonical authored Masters. No automatic new specialist births or genealogy. Existing independent Stage54 journal is not directly loadable by Stage55; keep it intact. This release retains old engines and saves separately.

## Run and inspect
Extract the complete ZIP into a separate writable directory. Stop earlier writers before copying data. Do not point the new standalone at an older journal.

    py -3.13 -u START.py portal
    py -3.13 -u START.py portal --data C:\path\to\copied\data
    py -3.13 -u EIE55_Birth_Signatures_Core.py

Shared read-only routes:

    > name-masters
    > birth-rules
    > birth-signature cohort.2.1
    > name counter.1.echo
    > birth-signature counter.1.echo
    > names limit=12
    > names offset=12 limit=12
    > earned counter.1.echo
    > genealogy counter.1.echo
    > legacy-verify
    >> lookup birth-signature 2

Independent Stage55 console: `lookup birth-rules`, `lookup birth-signature counter.1.echo`, `lookup name 2`. Native access: `engine.lookup('1','birth-signature 2')`; human/registered specialist/opt-in LLM universal_read use the same shared archive. No new write privileges or automatic external calls. Existing privacy boundaries remain in force. Run an ordinary wave first to inspect descendant examples.

## Verified scope
See BIRTH39_TEST_LOG.txt and runnable tests. Standalone isolated ordinary wave one: 217 native identities, 1,288 Holes, 3 canonical, 157 supported, 57 provisional. Of the supported names, 107 selected the exact origin-state rule, and 50 selected a linked source rule (composition 10, outward step 7, movement 14, subdivision 18, recurrence 1). Integrated ordinary wave one: 214 native identities, 1,280 Holes, 3 canonical, 156 supported, 55 provisional, 376 retained achievement records. Exact standalone and integrated save/reopen; native state unchanged by naming; tamper refusal; mocked LLM and all shared reader routes; simulated migration of all 214 prior names, keys, visual seeds, achievements and native state. Original source-family audit 143/143. No user's live 725-identity migration, live API, multi-wave regression, all classification-rule positive fixtures, full birth-provenance coverage or independently learned semantic vocabulary claimed. All Build38 entries retained byte-for-byte, including previous launcher/router copies under prior_v38.
