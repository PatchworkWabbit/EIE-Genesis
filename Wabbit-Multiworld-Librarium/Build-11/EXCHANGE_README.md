# Wabbit Multiworld Librarium v0.11 — Universal Exchange

**Local experimental integration release.** EIE48.5 and the original Studio engines remain independent. All 161 files of the v0.10 Reunion ZIP are retained unchanged. The new exchange is an additive host-side coordination layer, not a newly discovered native primitive.

## Start on Termux or Windows

Python 3 standard library; optional original visual dependencies are unchanged. Extract the whole ZIP, including both sibling directories. Enter the `Librarium` directory. Use a writable, preferably device-local directory for SQLite databases and journals. Keep a backup of any existing `data` before migration. The packaged data is a reference seed, not your phone's live archive.

With all other Librarium/native writers stopped:

```
python universal_exchange.py refresh
python universal_exchange.py status
python universal_exchange.py search spell
python universal_exchange.py read native:0
python universal_exchange.py read role:babel
python universal_exchange.py verify
```

For periodic updates without the browser server:

```
python -u universal_exchange.py watch --interval 30
```

For the original local shared-world browser service with periodic exchange updates **in the same process**:

```
python -u universal_exchange.py serve --interval 30
```

Open `http://127.0.0.1:8768/`, `/network`, or `/workshop`; use the invite token printed in the terminal. The existing browser pages do not yet provide dedicated exchange controls. Stop with Ctrl+C. Do not run the original master server, another watch process, or independent writers against the same Librarium data folder simultaneously; they can have stale in-memory saves. The original standalone Studio and other legacy producers can use separate save folders and publish to the local Nexus bus at `data/reunion/nexus.sqlite3` once initialized. Do not use the exchange-owned adapter save folders as another process's write destination. Use `--data PATH` before the subcommand for another local archive. Example: `python universal_exchange.py --data my_world refresh`.

The refresh cycle verifies/replays local evidence and may be costly at later waves; the interval is a delay after each completed refresh, not a real-time deadline. No Android background service or public online hosting is installed.

## The universal contract

Nexus is the authoritative event stream. One shared catalog indexes eligible event IDs and their versioned source; it does not copy the entire archive for every Wabbit. A reader identity is registered for every native Wabbit present at refresh and the specialist roles. Existing specialist and native IDs are not replaced. Each reader has an independent durable read cursor. New roles receive logical SIP mini workspaces. The original six network roles have full personal EIE support through their existing commands; this release does not create a full EIE process for every native identity.

States must remain distinct:
- **Available**: event can be retrieved and its content hash checked; source may be an unverified legacy reference.
- **Acknowledged**: consumer explicitly confirms the exact ordered event IDs. Does not mean understood or applied.
- **Imported**: actual compatible consumer recorded the lesson, construction or context in its independent save.
- **Used**: explicit adapter performs replay/test/cast/translation and records a content-addressed receipt.
- **Reference only**: there is no verified use adapter. No fabricated adoption or proof.

Read and acknowledge examples (substitute exact IDs and cursor from `read` output):

```
python universal_exchange.py read role:architect --limit 3
python universal_exchange.py ack role:architect 0 EVENT_ID_1 EVENT_ID_2 EVENT_ID_3
```

Acknowledge only events actually consumed. Read alone never advances the cursor. A reader can always find an older record using `search`. All registered identities have the same shared discovery catalog, regardless of original author.

## Use a discovery

Stop the watch/server before using these writing CLI commands. `search` lists full events including `id` (the event ID is distinct from a native Hole ID or the payload witness ID).

```
python universal_exchange.py search sip.witness
python universal_exchange.py use native:0 EVENT_ID
python universal_exchange.py search spell.revision
python universal_exchange.py use role:architect EVENT_ID --target personal
python universal_exchange.py search vision.shape
python universal_exchange.py use role:studio EVENT_ID
python universal_exchange.py search game.release
python universal_exchange.py use role:physicist EVENT_ID
python universal_exchange.py search animation.recipe
python universal_exchange.py use role:animator EVENT_ID
```

Replace `EVENT_ID` with the full ID for the corresponding record. SIP replay deliberately advances the selected *mini* workspace using its own state. It does not advance an ordinary native exploration wave. Repeated casts/replays are separate actions; the action and receipt databases are not one cross-database atomic transaction, so if interrupted check the workspace action log before retrying a stateful replay. Spell casting executes reviewed read-only native queries and retains the exact revision. A shape is reconstructed from the original completed scan evidence. Game releases are retested using the original constrained simulator; no generated Python is run. Animation recipes are checked against the original Motion engine timeline. Historical native snapshot references and unsupported legacy payloads stay reference-only. Use native research tools to investigate/reprove them. No new proofs are asserted by the exchange itself.

## Actual automatic consumers

The periodic refresh automatically imports compatible Da Vinci construction records into independent Da Vinci and Studio 0.7 consumer saves and imports supported context into an original WEDE09 consumer. These are real original-module adapters, not hypothetical role labels. The separate save locations are in `data/exchange/`. The Studio 0.10 visual catalogue/character asset gap remains unchanged. Other specialists can query the same catalog or use supported adapters; they do not yet automatically internalize all shared records into their original private saves.

To enable automatic import of explicitly taught Babel lessons into the shared Babel consumer, review source lessons first:

```
python universal_exchange.py --include-language refresh
python universal_exchange.py translate role:librarian en nl "lantern"
```

`--include-language` is a persistent opt-in for this local data folder; it cannot unpublish previous copies. The translation command returns unknown/ambiguous if appropriate. Only taught lessons actually present in the source are imported. Recognition labels and approved game programs are also authored shared content: do not publish secrets in them. `--no-legacy` disables the original-module automatic consumers when starting a refresh/watch/server.

## Integrity and privacy

`data/exchange/catalog.sqlite3` stores reader cursors and hashed receipts; `data/reunion/nexus.sqlite3` contains original versioned envelopes. `verify` checks content hashes, references and receipt hashes. This is local corruption detection, not cryptographic authentication, an immutable external ledger or full remote replication. Catalog filters exclude raw dialogue, Scribe transcript events and unrecognized event kinds. This is not an authorization boundary for other users of the local database. Do not expose the bus/server directly to the internet. No GitHub upload, external network calls, public replication, arbitrary code execution or autonomous native self-rewriting is added. Private Scribe logs remain in their own archives.

## Tests

Run `python TEST_EXCHANGE.py` and `python TEST_EXCHANGE_HTTP.py` from this directory. They create temporary archives, not the user's data. See `EXCHANGE_TEST_RESULTS.json`. Regression covers periodic publication, registered readers, independent acknowledgment, actual compatible imports, SIP replay, spell use, vision reconstruction, game retest, animation replay, taught translation, corruption rejection and unchanged native master state. The 27 shared records in the regression are exchange events, not a count of new mathematical discoveries.
