# Wabbit Quest 32 — Windows into Wonderland
Release 0.32.0; independent EIE Genesis Stage 51 and shared Stage 48 preserved. Sensory Nexus 0.1 standalone remains intact. This is a complete release, not a patch. Extract to a new writable directory. Python 3.11+; standard library for integrated sensory features. No API key needed for local use.

## Start
- `python -u START.py` then open http://127.0.0.1:8774/sensory (same machine). Council, Hunch Lab, native readout, research terminals and prior browser pages remain available.
- `python -u START.py portal` opens the unified prompt. Type commands below without the displayed `Wabbit >` prompt.
- `python -u START.py run --waves 1 --compact --color never` runs the integrated shared wave; existing native and research readouts remain. `readout` remains the prior read-only launcher.
- `python -u EIE51_Adaptive_Core.py` runs the independent native engine, with its own archive. It does not automatically ingest external sensory observations.
- `python -u WabbitSensoryNexus01/nexus.py serve` runs the independent sensory engine with its own database and local browser on port 8781.

## Integrated commands
```
>> sensory help
>> sensory record hypothesis Alice "group adjacent movement actions"
>> sensory share 1
>> sensory search movement
>> run 1
>> sensory receipts
>> sensory verify
>>> sensory.refs()
> Alice
> M[>> sensory status; >>> sensory.refs()]
>> sensory machine
```
IDs depend on the archive: share the returned observation ID, not blindly 1. Recording is private by default. Search and research receipts show only currently shared observations. `>> sensory tick 4` manually processes up to four pending shared observations; shared world advancement and research cycles also dispatch bounded batches. Live terminal search `sensory` is available to any registered reader, not restricted to one family. `all` includes reference-only sensory search. The trusted Python terminal can access `sensory.context('role:architect','movement')` for cross-engine context. Explicit source descriptions and tags inform dispatch; no external text is executed as code.

## External inputs
Browser: capture an image, record audio/video up to ten seconds, import selected files, enter notes, transcripts and hypotheses; review and share deliberately. Only shared metadata, text, and derived media features are visible to other workspaces, not raw media. Raw files remain in the owner archive and can be recovered with the standalone CLI. Camera/microphone hardware has not been tested. Audio/video semantic decoding, live calls, and automatic transcription are not implemented; recordings are inputs for future research. The current media parser handles limited image headers, WAV metadata/RMS and container signatures.

Explicit owner commands:
```
>> sensory web https://example.com/
>> sensory llm MODEL Explain grouping adjacent actions
```
The web command retrieves supported public HTTPS resources, not a crawler. The LLM command requires `--enable-llm` at launcher startup and an environment API key; replace MODEL with an available model. Only the entered prompt is sent, no archive text automatically. API costs may apply. Returned evidence is saved privately. Remote calls were tested only with mocks in the standalone module. No remote access is performed automatically on a wave. For standalone CLI import or retrieval against the integrated archive, stop all writers first and pass `--db /absolute/path/to/copied/data/sensory.sqlite3` before the command. Do not share credential-bearing content.

## Evidence and research boundaries
Shared hypothesis containing a recognised grouping hint may trigger a controlled native candidate comparison sourced from the existing Hunch Research pool; the selection heuristic is authored, not independently learned. Accepted relation may be executed by a specialist in its actual workspace after replay checks. Receipt retains observation digest, source Hole, relation and execution references. This does not insert new native Holes or prove the external claim. Other inputs are indexed and routed to specialists; supported media features are replayed against retained bytes. These are host-side research dispatches, not autonomous human-like perception. Existing creative engines can consult the evidence through the common local interfaces; they do not all automatically turn observations into learned drawing/animation/dialogue behaviour. Ten independent P histories and general adaptive specialist recruitment are still future work.

Private observations are excluded from shared searches. Read-only compositions and saved investigator query evidence receive references only, not raw text; the local Investigator can display shared text separately. External LLM tool responses expose references, not full sensory text. Revocation removes future live shared results and visible receipts; historical hashes and verified relation/workspace results remain, and already exported copies cannot be recalled. Local owner server and archives are not hardened multi-user security; do not expose them to the internet. Integrity hashes are not proof of external truth or protection from an administrator rewriting all records. Cross-store commits are not atomic: interruption can leave a relation/action without a sensory receipt; inspect verified archive history before retry. No remote unattended agents or unrestricted machine execution.

## Save and restore
The shared save directory contains native and existing research files plus `sensory.sqlite3` and `sensory32.sqlite3` (and any SQLite sidecars). Stop all writers and back up the entire directory before moving it. Start with `python START.py portal --data /absolute/path/to/copied/data` for migration; never use the independent Stage 51 journal as a shared Stage 48 save. New ZIP contains the original reference seed, no newly recorded observations. Four modified v31 entrypoint/docs files retained byte-for-byte in `prior_v31/`. Historical source-family integrity is verified by `python START.py audit`. See SENSORY32_REGRESSION_LOG.txt and SENSORY32_MANIFEST.json for exact test status and preserved files.
