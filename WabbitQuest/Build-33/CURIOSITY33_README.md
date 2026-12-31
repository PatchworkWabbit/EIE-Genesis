# Wabbit Quest 33 — Curious Wonderland
Release 0.33.0. Complete additive package based on Wabbit Quest 32. Shared native Stage 48 and independent Stage 51 unchanged. Standalone Sensory Nexus preserved. Python 3.11+ recommended; no additional packages for this integration.

## Launch
Extract into a new writable directory. `python -u START.py` opens the local browser service; visit http://127.0.0.1:8774/curiosity. `python -u START.py portal` opens the unified terminal. The prompt itself is not part of a command.

```
>> curiosity help
>> run 1
>> curiosity status
>> curiosity list
>> curiosity verify
>>> curiosity.status()
> M[>> curiosity status; >>> curiosity.refs()]
```

The first shared wave recalls rejected adaptive Hunch trials, keyed by source Hole and strategy, and creates source-specific research requests under the recorded native Wabbit identity. It searches shared sensory references before requesting external information. Those references are leads, not solutions. Shared media receipts with no semantic interpretation can also automatically trigger a human annotation request. The ordinary wave, manual curiosity tick, terminal tick, and research commands run bounded local follow-ups. No automatic external calls. The current host policy is not autonomously learned; it does not cover all unresolved native paths or all independent engines.

## Requests and responses
Every registered workspace can submit a player-directed or programmatic request through `curiosity.ask(reader, resource, question)` in the trusted Python portal. This lane is labelled player-directed. Example:
```
>> curiosity ask role:animator video "Request a clip of a bouncing ball"
>> curiosity list
>> sensory record note Alice "Here is an observation to investigate"
>> sensory share OBSERVATION_ID
>> curiosity link REQUEST_ID OBSERVATION_ID
>> curiosity tick 4
```
Use the actual numeric observation ID and full request hash, not the placeholders. Resource types: llm, web, image, audio, video, document, conversation, machine, human. Camera/microphone/file capture is still owner-mediated via the Sensory Nexus. For one explicit owner-approved machine snapshot use `>> curiosity fulfill REQUEST_ID`. For an LLM request restart with `--enable-llm`, configure OPENAI_API_KEY in the environment, then `>> curiosity fulfill REQUEST_ID MODEL`. For web requests use `>> curiosity fulfill REQUEST_ID HTTPS_URL`. Responses are private until reviewed, shared and linked. No archive text is silently added to the outgoing prompt. External calls are synchronous and can cost money; failed calls are not automatically retried. Use no credentials or private content in public questions. No autonomous hardware activation, unrestricted shell/code execution or web crawling.

A linked response triggers the next unused native Hunch candidate for the same recalled Hole, if one exists in the bounded pool. The response is a trigger, not a semantic parser for an arbitrary mathematical proposal. Both outcomes are retained; `investigated` means a comparison ran, not that the original problem is resolved. Media and player-directed tasks can retain shared evidence without a native experiment. Exhausted candidate pools remain unresolved. Request visibility is universal for registered readers; revoked observations are removed from live references, and revoked media requests are hidden. Already exported material or separately retained historical native/kernel witnesses cannot be recalled. Shared request question text is public within the local world. Integrity checks do not authenticate external claims.

## Tea Party
The current supplied solo allowance is two SIP instruction slots, a deliberately low research setting to exercise recruitment. A recalled native program larger than this can recruit 2–6 existing supported specialists to the existing Network.tea interface. Ordered chunks execute both in the helper workspaces and on a dependency-preserving assembly trace from the local origin. A complete program replay verifies the assembly endpoint. This does not solve a previously rejected shortcut or insert native Holes. The original failure remains. Pending interrupted invitations are retained, not retried automatically. Recursive recruitment, general resource estimates, adaptive choice of helpers and long arbitrary programs remain future work. This is an additive shared-world feature, not a new Stage 52 native engine.

## Save and verification
Stop all writers and copy the entire save directory, including SQLite sidecars and curiosity33.sqlite3. Existing v32 save migration can use `python START.py portal --data /absolute/path/to/copied/data`. Do not use the independent Stage 51 journal as shared-world data. No new test observations or live credentials included. Local localhost server only; do not expose to internet. Cross-store events are not atomic; inspect pending invitations/attempts after interruption. Event integrity and source-specific replay are verified; not a defense against an administrator rewriting every archive. Test fixtures use simulated human responses, synthetic media metadata and mocked model transport, not a live call. The actual machine snapshot and local HTTP are tested. See CURIOSITY33_REGRESSION_LOG.txt for exact evidence and limitations. Original changed entrypoints preserved in prior_v32. Previous code and ZIP baseline hashes recorded in CURIOSITY33_MANIFEST.json.
