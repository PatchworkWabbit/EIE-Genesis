# v0.17 — Chronicle Intelligence / Cooperative Research Desk

Additive extension to v0.16. All earlier files and native cores are preserved. Python standard library; no API key required. Run from Librarium. Back up your existing data directory before migrating. To use existing saves, pass `--data /path/to/your/existing/data` before the command. Only one writer/process per data directory is supported; stop watch before issuing CLI commands against the same folder. Use trusted local files/processes only.

## A Wabbit invites a player

```
python chronicle_intelligence.py player Bunny human
python chronicle_intelligence.py player LocalModel llm
python wabbit_network.py explore role:architect SSSII
python chronicle_intelligence.py tick
python chronicle_intelligence.py inbox player:Bunny
```

A tick observes the existing Curiosity action journal, opens bounded compression or exact-execution goals, checks up to 100 matched approved Chronicle turns and 64 recent shared action witnesses, and invites opted-in players if no candidate passes. `--budget` controls tasks processed per tick (1–16). The scheduler uses a persisted rotating cursor. To explicitly request a task:

```
python chronicle_intelligence.py request role:animator compress SSII
python chronicle_intelligence.py invite TASK_ID player:Bunny
python chronicle_intelligence.py answer TASK_ID player:Bunny "Group adjacent steps and turns" --program "S[2] I[2]"
python chronicle_intelligence.py inspect TASK_ID
```

Use the full returned task ID. A human or locally connected LLM can answer through the same CLI or Python `Desk` API. `inbox` returns JSON with goal, requester, program and own messages/verification feedback; it does not expose Chronicle excerpts or other players' messages. `answer` accepts a short discussion and optionally a structured SIP candidate. Discussion is inert. A Wabbit/owner inspecting the task locally sees dialogue and comparison results. `--decline` declines a task. `player Bunny human --off` disables future invitations and access via that player label. Player labels are not authenticated accounts. The LLM test uses a simulated external reply; no live model/API call, notification service, browser interface or network endpoint is included. An external local LLM integration can read inbox JSON and submit a reply under a user-approved player label; never execute model-generated commands.

## Chronicle consultation

Use v0.16 `living_chronicle.py` preview/approve workflow to grant `wabbits` scope to exact turns. Structured candidate suggestions may be recorded on a separate line:

```
SIP proposal: SSSII => S[3] I[2]
```

The source must match the task's exact original program. Arbitrary text is not interpreted as commands or learned facts. Search is bounded; a missing candidate is not proof none exists. Owner-only turns are not searched. Chronicle candidates are looked up live, not copied into the research desk. Revocation blocks subsequent consultation/release of that candidate. No private history is passed to an LLM or player automatically. A player may voluntarily submit sensitive text; dialogue is stored in the local desk and accessible to trusted local Wabbits/operators. This prototype has no encryption or per-user authentication.

## Verify and share a candidate

`inspect TASK_ID` performs bounded kernel comparisons without changing a workspace. Compression requires fewer instructions and matching endpoints across eight starts, including the actual requester state; it does not claim universal equivalence or preserve intermediate animation motion. Exact execution requires the same program. The result shows a release ID for each accepted candidate. To deliberately share a program (including one derived from a private transcript), review the candidate and run:

```
python chronicle_intelligence.py release TASK_ID --consent RELEASE_ID
python universal_exchange.py refresh
```

This separately authorizes an actual requester mini-workspace execution and ordinary witness publication. Source consent and actual start state are checked again, and duplicate release is prevented in the same workspace transaction. Only the SIP program and kernel witness enter the normal shared witness system; no transcript or player dialogue is copied. The resulting program can later be eligible for existing peer sharing, and revocation of the original transcript cannot undo an already released program. Do not release a program if it encodes information you wish to keep private. A successful replay is not a newly discovered native Hole.

`python chronicle_intelligence.py verify` checks the local event chain, Chronicle consent catalogue, task origins and native workspace witness audit. `watch --interval 30 --budget 4` repeatedly consults and invites while running; stop it before other commands. `watch` deliberately does not auto-release or advance the native world. Use `evolution_exchange.py` and `curiosity.py` separately as before. The desk is not an unrestricted autonomous dialogue agent: supported goals, search and compatibility are authored policies. No new population cap.

## Tests

`python TEST_CHRONICLE_INTELLIGENCE.py` runs a fresh temporary native wave, synthetic consented history, human and simulated LLM proposals, provider matching, revocation, release, restart, integrity rejection and native-world preservation. `CHRONICLE_INTELLIGENCE_TEST_RESULTS.json` contains the actual output. The old v0.16 regression is unchanged. No private user data was included in the release.
