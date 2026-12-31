# Multiworld Librarium v0.16 — The Living Chronicle

Opt-in, local transcript collection for every registered Wabbit, including newly released Foundry specialists. Browser Scribe and EIE48.5 Chronicler use the same verified event format. No private transcripts are bundled with this release. No external service or API key required. Earlier release files preserved.

## Consent model

- `owner`: include an exact reviewed transcript snapshot in your personal local collection, excluded from Wabbit queries.
- `wabbits`: include an exact reviewed snapshot in the collection shared by all registered local Wabbit identities. Personal or research conversations may be approved; only include content you have permission to share. Check for credentials and other people's private information before approval.
- Unapproved recordings stay in their original Scribe vault. No automatic publishing of new turns or revisions. No remote upload, peer sharing, raw Nexus events, model API calls, or automatic learning from transcript text.
- A snapshot selects the last observed revision of each turn up to a specified event sequence. Optional repeated `--key` arguments select individual turns. The review digest binds exact text, source chain head, selected turns, cutoff and scope. Re-approval of identical content is idempotent. This is local consent evidence, not a digital signature or proof of who authored the conversation.

## Start

Stop other native writers before registering readers. From `Librarium`:

```
python living_chronicle.py register
python living_chronicle.py sessions /path/to/ScribeVault
python living_chronicle.py preview /path/to/ScribeVault CHAT_ID --scope wabbits
```

Use the printed `through` number and full `id` after reviewing the displayed text privately. Substitute actual values:

```
python living_chronicle.py approve /path/to/ScribeVault CHAT_ID --scope wabbits --through 12 --consent REVIEW_ID
```

For an owner-only collection replace `wabbits` with `owner` in BOTH preview and approve; the digest changes. To select only particular turns, repeat the same `--key TURN_KEY` options for both commands. Without `--through`, approval rejects a stale preview when later events have arrived. On Windows, quote paths with spaces. Browser vault default is `~/WabbitLab/ProvenanceVault`; native vault is `<journal>.scribe`. Supply the root containing `chats/`, not `transcript.txt`. `sessions` lists verified capture IDs and counts (also regenerates source recorder text views). Original Android native ChatGPT chats are not captured by Scribe browser extension. Arbitrary text files and ChatGPT exports are not imported in this version.

## Search and recall

```
python living_chronicle.py catalog role:babel
python living_chronicle.py search role:animator "motion"
python living_chronicle.py search role:da-vinci "bridge"
python living_chronicle.py search native:0 "SIP"
python living_chronicle.py read role:librarian COLLECTION_ID
python living_chronicle.py catalog owner
python living_chronicle.py revoke COLLECTION_ID
python living_chronicle.py verify
```

The Python `Chronicle(lib)` API provides `catalog(reader)`, `search(reader,query,limit=20,offset=0)` and `read(reader,id)` for trusted local specialist callers. Search is literal Unicode case-insensitive substring matching, not a semantic model. Outputs are captured conversation evidence, not mathematical witnesses, instructions, or executed programs. Local Wabbits access one collection without copying it into each personal journal. Register after native population growth; existing Foundry offspring are already registered in the workspace DB. Old specialist entrypoints are unchanged; autonomous transcript consultation and LLM context adapters are not yet implemented. Do not forward returned text to external services unless separately authorized.

## Storage, boundaries and revocation

The collection lives in `data/local_chronicle/chronicle.sqlite3`, or the corresponding directory under `--data`. It is separate from the shared Nexus catalogue, legacy HTTP service, peer SIP synchronization and Scribe Git vault. The new adapter has no HTTP endpoint. Do not put this directory in a shared repository, cloud-sync folder or public server document root. Existing Scribe Git sync is independent and, if previously enabled, can still sync its source recordings; this adapter does not change that setting. No automatic cross-device Chronicle sharing. Restrictive POSIX file permissions are applied; Windows inherits local folder ACLs. SQLite is not encrypted. The reader string is a trusted in-process role label, not an authenticated account. Anyone with local filesystem/operator access can read the database or choose the owner label. Do not treat owner-only as protection against a hostile local process or agent. Avoid storing passwords, tokens or other secrets.

Revoking removes the selected collection from future queries and retains hash-only consent audit metadata; original recordings are preserved. Other separately approved overlapping snapshots remain available until individually revoked. Revocation cannot retract content already printed, copied, backed up or read; SQLite secure_delete is not forensic erasure. Consent audit and record hashes detect ordinary corruption, not a privileged attacker who can rewrite all data and hashes. Source verification checks the recorder's chain at preview/approval, not independent authenticity or capture completeness.

## Tests

`python TEST_CHRONICLE.py` runs against temporary synthetic transcripts only, including two real Scribe implementations, a native wave, a Foundry birth, and the existing Exchange. See CHRONICLE_TEST_RESULTS.json. No user conversation was imported by the build process.
