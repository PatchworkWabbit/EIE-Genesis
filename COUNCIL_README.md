# Wabbit Quest — Mad Hatter's Council v0.18

Additive release based on Librarium v0.17. All previous files and native cores are retained. Standard-library Python 3.11+; no API key is required for local invitations and offline conversation. Run from `Librarium`. Extract to a new writable folder, back up existing data, and stop other writers before using your old save (`--data PATH` before the command). Use one process per save. This is a trusted local owner interface, not an authenticated multiplayer service.

```
python -u mad_hatter_council.py serve
```

Open http://127.0.0.1:8774/ in Chrome on the same machine. Register a human participant in **Register a human or LLM**. Open **Start a research experiment**, use `role:architect` and `SSSII`, and choose **Execute in mini workspace & investigate**. The existing Curiosity/Desk scheduler observes the witnessed action. When no compatible candidate is already found, it creates an actual invitation. Existing saves may already have a matching candidate; this is not a forced scripted invitation. Alternatively use `chronicle_intelligence.py request` and `invite` with the server stopped. Reopen the Council. **Send Wabbits forth** runs a real Desk tick. Optional 30-second browser polling runs only while the page is open and visible. No automatic native waves or releases.

Each invitation is deterministically identified by the task and recipient. It includes the requesting Wabbit's stable identity, game alias (where known), task program, explicit objective, evidence status and contribution reward. Accepting records participation in the underlying Desk. Declining records a refusal. Type a message and optional SIP candidate (`S[3] I[2]` for the supplied example). Native comparison feedback is displayed, and the Wabbit responds with state-driven authored dialogue. The Council is not unrestricted natural-language problem discovery. Existing Desk tasks remain available after release; a full quest completion/XP economy is not implemented.

**Talk & recall (local)** uses the actual original WEDE09 engine, with a private actor alias derived from the invitation and recipient. The structured goal is its initial local observation. It recalls matching local observations and records questions/replies. This is bounded text recall, not a live generative model or native proof. The underlying Wabbit ID remains distinct from the dialogue alias. Other participant observations are not in its private recall scope. **Babel role translation** uses actual Babel11 taught labels; if no lesson exists it may return unknown. It does not claim full invitation translation. Council questions/replies are retained in `council_dialogue/dialogue.sqlite3`, and submissions in the v0.17 research desk; automatic Scribe import of this new dialogue archive is not implemented. These trusted-local archives are not encrypted.

The animated courier is an authored SVG, with arrival duration taken from an independently verified original Motion recipe (anticipate, step, glyph; 1550 ms). The artwork header uses a resized copy of the existing PatchworkWabbit Underland illustration. **Visit Studio location** uses the actual original Studio 0.7 Python module, separate `council_studio` save and the same local Nexus. This is a world-location connection; it is not the recovered full Studio 0.10 UI, and the courier is not yet an in-world character in that original renderer. Missing visual assets remain missing.

## LLM participant

Register an LLM participant, select its inbox, and optionally use the consent button. For real calls, explicitly set `OPENAI_API_KEY` and `WEDE_MODEL` in your local environment (do not paste keys into chat, code, or command arguments), then start:

```
python -u mad_hatter_council.py --enable-llm serve
```

The button makes one optional paid OpenAI Responses API call, sending exactly the structured task `kind` and `program` (plus fixed system instructions). No transcript, previous reply, requester identity, invitation ID, or Chronicle text is sent. The program itself is data you are agreeing to disclose. `store: false` is requested, not a promise of zero provider retention. A bounded JSON proposal is accepted only as a suggestion and tested locally. No tools or generated code execution. No automatic API calls or publishing. Model compatibility, account access and billing depend on your own account. The actual external API was not exercised; the test used an injected simulated response. Registering Milo does not connect this ChatGPT conversation.

## Owner review

Open the owner candidate review, inspect the exact proposed program, and approve explicitly if appropriate. The existing Desk checks the candidate against the current requester state and consent. Only a verified ordinary SIP witness enters the shared library; private conversation, player identity and transcript text are excluded. A shared witness may later be eligible for existing peer exchange. This is not a new native Hole. Use existing exchange refresh/advance commands with Council stopped when needed.

## Verification

`python mad_hatter_council.py verify` checks the existing Desk and, when present, the new private dialogue archive. `python TEST_COUNCIL.py` uses a fresh temporary archive and tests invitations from observed work, recipient isolation, participation, rejected proposals, simulated LLM consent and exact outbound field scope, eight native comparisons, explicit idempotent release, Babel taught recall, private WEDE09 recall, original Motion and Studio 0.7, actual loopback HTTP and authorization, and persistence. No actual private user history or credentials are included. Chromium's local navigation was blocked by the execution environment; JS syntax and real HTTP tests passed, but an actual browser click-through remains unverified. Local-only, no public deployment or remote invitation service. No new population cap.
