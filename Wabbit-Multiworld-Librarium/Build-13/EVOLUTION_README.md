# Wabbit Multiworld Librarium v0.13 — Evolution Exchange

Created for PatchworkWabbit. Additive release from v0.12. All original files (including standalone EIE48.5, Studio and legacy modules) are preserved. The new entry point coordinates Stage 48's native journal, the Adaptive Exchange and bounded specialist capability revisions. This is not a replacement standalone EIE48.6 core. The previously documented Studio 0.10 visual asset gap remains.

## First run (Termux or Windows)
Extract into a fresh writable folder, enter `Librarium`, use Python 3.9+ (standard library). Prefer Termux internal storage for SQLite. Do not overwrite existing data: back it up and stop other writers before migrating. The bundled database is the original reference seed, not your phone journal. No LLM API key is required.

```
python evolution_exchange.py sync
python evolution_exchange.py advance
python evolution_exchange.py tick --budget 12
python evolution_exchange.py advance
python evolution_exchange.py verify
```

`advance` advances one native wave. It queues up to two already-known compatible shared programs through the original journaled `@r42 build W T P:$` interface, excluding W0/W1, and reports whether the scheduled work completed or blocked. The original native scheduler still runs; assisted requests are labeled, not classified as independent emergence. Following the verified checkpoint, up to 32 movement Holes are exported into the shared witness library (each independently replayed), with separate snapshot/Hole linkage. `publish` continues the bounded export. A peer program not yet present as a native term remains a shared candidate; no fake native term is injected. Native world journal replay uses the unmodified Stage 48 core. The inherited 20-wave prototype allowance is unchanged; no new birth cap is imposed. The original standalone cores still run independently.

```
python -u evolution_exchange.py serve --interval 30 --budget 12
```
Open http://127.0.0.1:8768/ and use the private invite token shown in the terminal. The existing web app now advances via the journaled bridge; no new visual dashboard. `watch` runs exchange and capability trials continuously without the web app. Stop with Ctrl+C. `--data PATH` goes before the subcommand. Do not run a second native writer on the same data directory.

## Specialist capability evolution
`sync` registers 22 specialist mini workspaces; all original native identities retain their workspace. Each specialist can independently test and activate a versioned endpoint-only capability. Candidates combine adjacent same-operation SIP instructions using the native unary `join` primitive. The original and candidate are compared from eight starts (including local state, orientation, local frame and a fractional state). Activate only if tested complete endpoints agree and instruction count decreases. Every optimized cast checks the endpoint again for its actual start, preserves original witness and stores a separate revision and cast receipt. If a request requires its intermediate trace, always use original instructions. No timing speedup, arbitrary-algorithm invention, or proof of equivalence for every possible state is claimed. The 22 specialists share the capability mechanism, not 22 rewritten original specialist programs.

```
python wabbit_network.py explore role:architect SSII
python evolution_exchange.py goal role:architect WITNESS_ID_FROM_OUTPUT
python evolution_exchange.py cast role:architect WITNESS_ID_FROM_OUTPUT --trace-required
python evolution_exchange.py rollback role:architect ORIGINAL_HASH_FROM_GOAL
```

`goal` learns/activates if useful and executes the verified endpoint goal. `evolve` tests/activates without moving, `cast` uses an active matching policy or falls back to the original. `tick` automatically tests candidates for specialist workspaces, recording no-improvement and deferred outcomes too. `rollback` disables the active mapping while retaining revision history. It does not reverse movements already executed. A subsequent explicit `evolve` can activate another revision. Automated trials are not independent goal invention; no Python source is rewritten or generated code executed. Original Studio and other internal specialist programs still need per-module invocation adapters to use the new policies for all their real tasks. This is capability-level self-modification only.

## Private cross-device SIP synchronization
The peer exchange is an opt-in, separate hub for portable, bounded SIP programs only. It never transmits transcripts, positions, private data, raw journals, API keys, player names, source files or arbitrary payloads. Only reviewed/approved witness programs are uploaded. Input is limited to 32 S/I/P steps with bounded canonical unary quantities (denominators 1,2,4,8,16); compatible core hash required. Recipients replay from local origin before inserting an independently verified witness; received programs enter the ordinary local Universal/Adaptive Exchange. A shared bearer secret authenticates group access, not each individual author. Hashes detect corruption, not malicious rewriting by an authorized server. The hub is a bounded research prototype (10,000 programs), not a public multiplayer hosting platform. Do not expose the original local browser server publicly.

On a trusted host, set `WABBIT_PEER_TOKEN` securely in the environment to a random secret of at least 32 characters. Never paste the actual secret in chat or commit it. For local testing:

```
python peer_exchange.py hub --port 8771
```

For a remote private server, obtain a valid TLS certificate/key for your hostname, configure firewall access, and use:

```
python peer_exchange.py hub --host 0.0.0.0 --port 8771 --cert /path/to/cert.pem --key /path/to/key.pem --db peer_hub.sqlite3
```

Remote clients require HTTPS and normal certificate verification; plain HTTP is accepted only for loopback. Configure the same secret independently on each client. To approve a local witnessed program and synchronize:

```
python peer_exchange.py list
python peer_exchange.py approve WITNESS_ID
python peer_exchange.py sync https://your-hostname:8771
python peer_exchange.py verify
```

Or run the combined foreground cycle:

```
python -u evolution_exchange.py --peer https://your-hostname:8771 serve --interval 30 --budget 12
```

A connection failure leaves the local archive available; next cycle retries. Only approved outbound programs sync; no automatic forwarding of imported data. Use a new hub URL/data root if replacing a hub's database (cursor identity assumes a persistent hub). No hosted service is provisioned. Remote TLS deployment, cross-device non-SIP libraries, per-user accounts, robust peer identity signatures and broader public network threat testing remain future work.

## Regression evidence
`TEST_EVOLUTION.py` and `TEST_PEER_EXCHANGE.py` create isolated temporary data folders. Actual results in EVOLUTION_TEST_RESULTS.json. Native wave one: 1,280 Holes, 214 Wabbits. Wave two with two assisted jobs: 2,908 Holes, 463 Wabbits; both jobs completed (H2819 and H2820). Standard prior wave-two baseline was 2,906; this is assisted work, not a spontaneous-discovery or equal-budget throughput improvement. Native journal replay matched its exact state. 64 native movement sources exported. Architect and Babel tested a 4-to-2-step endpoint capability, with trace-preserving bypass and rollback verified. Independent population test activated 22 specialist revisions from one suitable shared program; repeated trial did not duplicate. Peer regression: two distinct data folders, authenticated real loopback HTTP, verified recipient adoption (12), combined-cycle import, duplicate prevention, unauthorized and malformed input rejection, remote cleartext refusal, tamper rejection. Public hosting and remote TLS were not exercised. Native core files preserved unchanged.
