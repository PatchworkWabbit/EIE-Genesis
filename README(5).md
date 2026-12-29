# EIE48.5 — The Chronicler / Scribe Wabbit

Standalone EIE48.4 extension, with Babel, Shared Spellbook and native interpreter preserved. Scribe is a supplied host-side research role, not a new native birth or mathematical proof. All native kernel logic is inherited unchanged. No population cap added.

## Run

    python -u EIE48_5_Chronicler_Core.py

Scribe records top-level terminal commands and questions before execution, console output at completed checkpoints (roughly once per second when output is emitted, and at turn end), and actual dispatched tool arguments/results. Existing console output still appears live. Hidden credential controls are excluded, known environment credentials and recognized token formats redacted. Never paste passwords, keys or sensitive text into the conversation. Redaction is best effort, not a guarantee; nested prompts, stderr, and private model reasoning are not captured. A crash can lose the latest unflushed output; completed records persist.

Default journal: `eie_genesis_core_v0_48_5_chronicler.journal`. Starts at Z0, no earlier build or journal required. Scribe sidecar: `<journal>.scribe/chats/<session-id>/` containing `events.jsonl`, `history.txt`, `transcript.txt`. New process = new session; prior sessions retained. No additional service or API key required for local capture. Do not run multiple engines against the same journal or vault simultaneously. Transcript display output is deliberately not recaptured. Source SHA-256 recorded at first turn; this is provenance of the loaded file, not proof of authorship or trusted timestamp. Hash chains detect accidental edits, not malicious rewriting of the entire chain or deletion of a tail. Keep independent backups.

## Console commands (all offline except sync)

    >> scribe help
    >> scribe status
    >> scribe sessions
    >> scribe transcript
    >> scribe history
    >> scribe export
    >> scribe verify
    >> scribe build
    >> scribe transcript SESSION_ID

The `export` command regenerates the TXT and prints its path. `eie_scribe` gives the LLM status/verification only; it cannot upload or retrieve the new full transcript via this tool. Existing local dialogue mechanisms remain unchanged.

## Optional GitHub synchronization

Use a dedicated **empty private repository**. Do not use the public EIE-Genesis repository. If using the browser recorder with its own vault, use a distinct repository (independent Git histories otherwise conflict). Install Git and GitHub CLI (`gh`), authenticate locally, configure Git identity, and run `gh auth setup-git` if needed. Example:

    gh repo create PatchworkWabbit/Wabbit-EIE-Provenance --private

Then inside EIE:

    >> scribe sync PatchworkWabbit/Wabbit-EIE-Provenance
    >> scribe autosync PatchworkWabbit/Wabbit-EIE-Provenance
    >> scribe status
    >> scribe autosync off

Autosync is opt-in per process, attempts every 60 seconds while EIE is running, checks exact PRIVATE visibility before pushing, and never force-pushes. Stop autosync and run a final manual sync before exiting if desired. A failed push preserves local data and can be retried. GitHub storage is unencrypted plaintext within private-repository access controls; review before enabling. Do not use a repo that might become public. The local vault, not GitHub, is the primary record. No real GitHub upload was performed in the build tests. The original Wabbit Scribe browser recorder remains a separate tool for browser chats; this core cannot access ChatGPT's native Android app.

## Test status

See SCRIBE_TEST_RESULTS.txt and BABEL_REGRESSION_RESULTS.txt. Tests exercised native bridge dispatch, actual offline CLI, redaction, independent session recovery, corruption detection, public-repo rejection, real local Git push with simulated GitHub privacy check, and simulated periodic scheduling. Native wave 1: 1,280 Holes, 1,886 terms, 214 Wabbits, 20 slots, native verification and journal reload passed. Live LLM API interaction, remote GitHub authentication and Android device tests not performed. Browser recorder's separate live browser test remains unverified.
