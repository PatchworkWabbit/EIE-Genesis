# Wabbit Scribe — Live Build Provenance v0.1

A local-first Chrome/Chromium desktop extension and Python recorder for WabbitLab. Saves visible text from individually selected ChatGPT web conversations, preserving revisions as well as latest text. Optional private GitHub sync. No EIE source changes. No OpenAI API key needed. No access to hidden reasoning, deleted/unloaded turns, native Android app, audio, or file attachment bytes. Browser DOM changes can break capture; verify with a test chat. Not an official ChatGPT plugin.

## 1. Start the recorder on your Windows laptop
Extract the ZIP in your WabbitLab folder. Open PowerShell in the extracted `Wabbit_Provenance_v01` directory.

```powershell
python recorder.py --import-recovery
```

It prints a pairing token (new on every restart). Leave this terminal open. The default data location is `$HOME\WabbitLab\ProvenanceVault`. Keep this directory private; it contains raw chat text. The supplied recovery text and notebook are imported into `recovered/` (not claimed to be complete transcripts).

## 2. Install the browser extension
In desktop Chrome open `chrome://extensions`. Enable Developer mode, click Load unpacked, choose the extracted `extension` folder. Open ChatGPT in Chrome and navigate to the saved project thread. Pin and click Wabbit Provenance. Paste the local pairing token in the extension popup and click Pair recorder, then Enable recording for this chat. Repeat only for threads you want archived. Scroll through older messages and expand visible sections if needed to let the page render them. Confirm that Queue becomes zero and local transcript files appear. Do not paste API keys into chat: raw visible content is stored as seen. Stop recording via the popup when desired. Existing queued data still flushes. To discard queued data before delivery, stop the recorder and remove the extension (this deletes extension storage, not the independent vault).

## 3. Automatic GitHub backup (private)
Install GitHub CLI if needed in PowerShell: `winget install --id GitHub.cli -e` (reopen PowerShell). Authenticate locally, not in chat:

```powershell
gh auth login
gh auth setup-git
gh repo create PatchworkWabbit/Wabbit-Provenance --private
```

If that repository already exists, do NOT change its visibility or overwrite it; verify it is an empty dedicated private repo. Check `gh repo view PatchworkWabbit/Wabbit-Provenance --json visibility,isPrivate`. Configure your preferred Git name/email locally if Git reports missing identity (GitHub's no-reply email can preserve email privacy).

Stop the recorder with Ctrl+C, then run from the extracted folder:

```powershell
python recorder.py --import-recovery --github PatchworkWabbit/Wabbit-Provenance
```

Pair the extension again with the new token. Every 60 seconds (while the recorder runs), it verifies hashes and remote privacy, commits captured records and pushes the dedicated vault's main branch. No force push. If GitHub/network/authentication fails, local archives remain intact. Fix the remote and retry; do not force push. Use only a new dedicated private repository; do not reuse an EIE source checkout. A private repo can later be made public by an owner; don't do that unless you've reviewed the transcript and its Git history for sensitive material. GitHub access and privacy checks can change between checks; the private repo is not an absolute guarantee of confidentiality.

Manual backup or verification:
```powershell
python recorder.py --verify
python recorder.py --github PatchworkWabbit/Wabbit-Provenance --sync-once
```
Stop the running recorder before manual verification or sync. Only one recorder per vault. No token or browser settings are staged by the built-in Git sync. For an additional independent backup, copy the vault to a private external drive. Keep the pairing token and GitHub credentials out of source control.

## 4. Files and evidence
```
ProvenanceVault/
  chats/<conversation-id>/
    transcript.txt    # latest observed text of each turn
    history.txt       # every changed observed version in capture order
    events.jsonl      # timestamps, stable event IDs and chained SHA-256 hashes
  recovered/         # separately labeled historical reconstructions
```

The recorder does not delete records when turns disappear. It captures selected rendered text approximately every second and on DOM mutations (200 ms debounce); very brief content may still be missed, and collapsed status/tool messages are only captured if rendered within recognized turn containers. ChatGPT's page structure is not a stable API. Text may include visible UI labels, and rich formatting is flattened. Unsent edits in recognized editable turns are skipped. The extension queue is local, bounded to 40 million serialized characters, and warns when full; each turn is limited to 500,000 characters. A failed delivery is retried and an event ID prevents duplicated storage on replay. Local records use atomic replacement and hash-linked events; `--verify` regenerates text views. A hash chain detects modifications against recorded links, but cannot prevent a person with write access from rewriting the whole chain. Git commit history provides independent checkpoints, not a proof of authorship or protection against every possible loss. Use multiple backups.

Native Android ChatGPT cannot load this desktop extension. For phone conversations, use the desktop web version on the laptop and open the same synced thread; only content rendered there can be captured. For full account export, use the ChatGPT account's data export feature separately. Existing downloadable artifacts are not downloaded by the extension; retain release ZIPs separately.

## 5. Tests and status
`python TEST_RECORDER.py` runs standard-library tests covering event revisions, duplicate retries, altered hash rejection, HTTP pairing authentication and a local bare Git remote with a simulated private GitHub privacy response. No actual GitHub push or real account capture has been performed here. `TEST_BROWSER.py` is an optional browser fixture test requiring Playwright and desktop Chromium; its run in the build environment did not complete. Actual Chrome installation and live ChatGPT page capture still need verification. No auto-start service has been installed on your computer.

Reference documentation: https://developer.chrome.com/docs/extensions/reference/manifest/content-scripts ; https://cli.github.com/manual/gh_repo_create ; https://cli.github.com/manual/gh_repo_view
