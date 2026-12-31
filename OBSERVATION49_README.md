# EIE Genesis Stage 49 — P Observation / Wabbit Quest v0.29

New complete standalone engine `EIE49_Observation_Core.py` and a complete Wabbit Quest release. The inherited 48.5 Chronicler, original Stage 48 kernel, five historic cores, PRIME Battle and Babel command loom remain available. This is an additive **observation algebra** implemented using the inherited exact formal-ray SIP kernel. It is not a new spatial dimension, and the observation graph is not counted as native Holes.

## What P means

- Inside a SIP program, P still rotates a local frame exactly as Stage 48 did. S walks along the effective heading; I turns independently. Fractional P and I retain exact formal rays, not an assumed Euclidean length.
- `observe split ID [frame]` opens an immutable P-linked child observation with a frame rotation; `split ID 0` creates a distinct same-state observation operation. The parent remains available. Further S/I/P instructions can be applied to a child, then split again. A repeated identical construction is content-addressed and deduplicated, not a new discovery.
- A branch retains its parent ID, actor, exact start/end, ordered movement program, full trace, and a K pack when native compression succeeds. Nothing overwrites the previous branch. Native K expansion must equal the original ordered program.
- `compare A B AND S I P` tests all selected equality predicates. `OR` tests at least one. Available fields: S (formal-ray position), I (heading), P (local frame), effective (combined effective heading), state (complete SIP state). These are host-supplied comparison and logical selection rules, not emergent logic or independently derived arithmetic. A false judgment is valid recorded evidence, not a failed mathematical proof. Two different full states can have equal position. Full-state equality is not equality of complete histories. The branches retain the histories separately.
- W0's observation branch cannot step outward; ordinary native W0 and descendant scheduling stay unchanged.

## Standalone native engine (Python, no API key for explicit commands)

Copy only `EIE49_Observation_Core.py` into an empty writable directory and run:

    python -u EIE49_Observation_Core.py

All existing Stage 48.5 controls remain. Use explicit `>>` to bypass the optional LLM. Try:

    >> status
    >> observe help
    >> observe root 1
    >> observe split ROOT_ID 1
    >> observe walk SPLIT_ID SIS
    >> observe walk ROOT_ID IS
    >> observe compare FIRST_ID SECOND_ID AND S I P
    >> observe judge FIRST_ID SECOND_ID OR S I P
    >> observe list
    >> observe verify
    >> run 1
    >> save
    /quit

Substitute actual returned IDs (full hashes or unique prefixes of at least eight characters). `root 1` means native Wabbit 1; `root native:1` also works. `hole HNUMBER` opens an observation at the recorded starting state of a native movement Hole. `walk` accepts native SIP syntax including exact amounts: `S[1/2] I P[1/2] S`. `adopt PARENT_ID RECIPE_ID` reuses another branch's program from the selected parent state. Use the adopting observer's own root. `tick 3` schedules up to three unprocessed source-backed observation trials; budget 1–16. Native proof IDs are never reused as observation IDs.

The standalone command `run N` runs inherited native waves and then schedules up to three comparison trials from actual recorded non-W0 movement Holes. This post-run policy can work through earlier backlog, not just the last wave. It is an authored scheduler, not a new native primitive in the inherited work/offer dispatcher. Native proofs are unchanged. A direct Python call to `GameGenesis.run()` alone is the preserved native scheduler. Standalone and shared-world native journal formats are retained; do not overwrite old saves. Default standalone save files: `eie_genesis_core_v0_49_observation.journal` and its `.observations.json` sidecar; Chronicler and other existing optional sidecars also remain. Back up both together. `--archive PATH` is inherited for an explicit journal path. Use a single writer; do not run two sessions against the same journal or shared data folder.

## Complete Wabbit Quest v0.29

Extract the whole ZIP into a new folder. From the folder containing START.py:

    python -u START.py portal

or:

    python -u START.py

Open http://127.0.0.1:8774/observations in your local browser. Existing /babel, /world, /engine, /families, /masters, /terminals and other pages remain. The P Observatory has root/split/S/I/P/walk/compare/judge/reuse buttons and exact textual state records. It is a local dashboard, not a fully rendered 3D realm. Browser requests use existing Council token and origin checks. No public service or remote synchronization is added.

Shared archive commands:

    >> observe root role:animator
    >> observe root native:1
    >> observe status
    >> observe identity role:animator
    >> observe study role:babel BRANCH_ID
    >> observe council BRANCH_ID
    >> observe council BRANCH_ID role:architect role:engineer
    >> world observe role:architect SIS
    >> world identity role:architect
    > M[>> observe status; >>> observations.status(); >> world status]
    >>>> learn observatory M[>> observe status; >> world status]
    >>>> observatory

Every registered specialist can open an independent observation at its actual workspace state, then replay a shared branch program, compare and retain attribution. The default `council` study invokes six existing roles (Babel, Architect, Anima, Librarian, Tech Writer and Da Vinci). Each uses its own root and replay, not a fabricated consensus. Other registered roles can be passed explicitly. `world observe` is a paired navigation challenge from the chosen Wabbit's anchor; compare both branches after a P split. It records observations and judgments, not the older PRIME quest XP or arena physics. `world identity` adds observation stats to the existing identity view. `observe identity` distinguishes attributed records and shared archive size; no ownership gating. Shared observations are local; they are not automatically published to existing peer exchange or inserted into a native journal. No automatic source code rewrite or family marriage logic is added. Existing source capsules remain exact.

The shared-world `>> run 1` (and other Council calls to its advance method) schedules up to three native source-backed P observation trials after the native wave is committed; if observation scheduling fails, the completed native wave is retained and the failure reported. `>> observe tick 3` can resume pending observation work. Direct standalone old core or old gateway CLI does not automatically run these new shared observations. Shared archive: `Librarium/data/observations49.json` (or the chosen --data path). This new archive checks content hashes, parent order, native source Hole references, workspace witness anchors, exact SIP replay, compression and judgments. Atomic replacement protects each record write; these checks are not cryptographic authentication or protection against a fully rewritten archive. No private Chronicle content is copied.

The previous save can be continued by first backing up the entire old `Librarium/data` folder, then using `python -u START.py portal --data /absolute/path/to/copied/data`. The bundled seed is a new world. Do not overwrite the previous live save. The shared engine still runs preserved Stage 48 for native proofs, with a versioned Stage 49 observation layer. The complete standalone 49 engine is also included, independently executable. The old 20-wave prototype shared-world guard is unchanged; no population cap is introduced.

## Evidence and limitations

See OBSERVATION49_TEST_RESULTS.txt. Controlled IS versus PS test: S equal, I unequal, P unequal, effective heading equal, full state unequal. AND(S,I,P) false, OR(S,I,P) true. Nested fractional P, S/I retention, native K exact expansion, shared specialist replay, native W0 stepping rejection, read-only Babel composition, local HTTP, a full shared native wave with 1,280 Holes/214 Wabbits plus three scheduled observation trials, archive reload, tamper rejection, standalone fresh-folder wave and reopen passed. Shared test had 11 roots, 24 branches and 11 judgments (46 records total); these are additional records, **not** 46 native Holes. Android device, full visual browser rendering, live LLM, autonomous adoption inside the native offer dispatcher and external scientific validation remain untested. This release implements the supplied P-observation interpretation, and is not proof that equality, AND/OR or P splits emerged autonomously.
