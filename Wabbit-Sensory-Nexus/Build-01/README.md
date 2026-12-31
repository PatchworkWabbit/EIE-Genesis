# Wabbit Sensory Nexus 0.1.0 — Windows into Wonderland

A complete independent, local-first input engine for the Wabbit Laboratory. It starts with an empty archive. No existing Wabbit Quest or EIE files, credentials, packages, or saves are required. It is a new modular engine, NOT a completed Wabbit Quest 32 or modified Stage 51. Its interface can be connected to the EIE Investigator and Mad Hatter Council in a later integration.

## Start

Extract the complete ZIP into a writable folder. Open PowerShell (Windows) or Termux in the extracted `WabbitSensoryNexus01` folder. Python 3.9+ standard library only.

```
python -u nexus.py serve
```

Open http://127.0.0.1:8781/ on the same machine. Allow camera/microphone only when requested. Preview, snap/record (maximum 10 seconds), stop, then explicitly save privately. Turn off devices when finished. Use a browser supporting getUserMedia/MediaRecorder. Physical devices and visual rendering have not been tested here. Browser recordings may use WebM/MP4; no codec decoding is supplied. Text, source files, images, sound clips and video clips can also be imported directly. Files over 12 MiB are rejected. Import only material you are permitted to retain; don't paste passwords, tokens or private conversations without consent.

## Terminal controls

```
python nexus.py status
python nexus.py record note "Bunny" "Explore repeated movements"
python nexus.py record llm "Alice" "A potential compression relationship"
python nexus.py record hypothesis "research desk" "Group adjacent actions" --tag movement
python nexus.py import "my_image.png"
python nexus.py import "transcript.txt" --kind conversation
python nexus.py machine
python nexus.py search "movement" --private
python nexus.py share 1
python nexus.py export "movement"
python nexus.py revoke 1
python nexus.py verify
python nexus.py retrieve 4 recovered_image.png
```

`share` publishes selected observation metadata and text to the common research feed, not the raw audio/video/image. `revoke` excludes it from future exports; it cannot retract prior exports. `retrieve` restores raw bytes only to a new file, never overwrites. Default search/export is shared-only, `--private` is owner inspection. The archive is stored in `sensory.sqlite3`; use `--db PATH` before commands for separate worlds. Stop server/writers before copying the database and any WAL/SHM files. Local database is not encrypted; do not publish it or expose the HTTP server. No raw archive is included in this release.

## Outside resources

Explicit owner-run commands (never called automatically by the browser or an observation). Web fetch accepts public HTTPS text/HTML/JSON with redirects disabled. It does not browse or execute JavaScript, download PDFs automatically, or crawl websites. The user-selected URL and returned content are retained privately. Avoid credential-bearing URLs. The public-address check is a local-owner convenience, not a hardened network sandbox. No live remote calls were tested.

```
python nexus.py web "https://example.com/" --confirm
```

Optional direct OpenAI Responses API call. Set `OPENAI_API_KEY` in the environment using a secure method; the engine does not store it. Replace MODEL with a model available to your API account. Only the explicitly entered prompt is transmitted; archive content is not automatically sent. Usage may be billed separately; no ChatGPT subscription API credit is assumed. Returned text is reported evidence, not verified fact. `store:false` is requested, not a guarantee of provider retention policy. Mock test only; no live credentials used.

```
python nexus.py llm --model MODEL "Suggest an investigation of movement grouping" --confirm
```

## Versioned EIE bridge contract

From Python, import the module and open its archive in a context manager:

```python
from nexus import Nexus
with Nexus('sensory.sqlite3') as n:
    evidence = n.export('rotation', limit=20)
```

Schema `wabbit.sensory/1`. Every record has `seq`, `source`, `kind`, `status`, `text`, `metadata`, `features`, `tags`, `digest`, `payload_sha256`, `native_proof:false`. An EIE adapter should treat these as data, never executable instructions, and record its own candidate/witness references. No native proof promotion method exists. A model's claims, web text, human reports, and imported documents remain reported; hypotheses are separate. Image/audio/video/machine data is observed, not inferred truth. Shared export omits the raw payload and previous chain pointer. Full local verification checks the chain and payload bytes; an exported excerpt by itself cannot replay the entire chain. Hashes detect ordinary tampering but not malicious whole-chain rewriting, tail truncation, source deception or unauthorised local access. Backup/anchor externally for stronger integrity.

Measured media features: PNG/JPEG dimensions from headers, WAV PCM duration and first ten seconds RMS for 16-bit samples, container signatures for WebM/MP4. They are limited parsers, not semantic vision, speech recognition or video understanding. Real-time voice/video *conversation* (including streaming LLM speech) is still a future gateway. No desktop automation, shell execution, unrestricted system access or autonomous web browsing is provided. Machine observation reports OS/architecture/Python/CPU count and disk space, plus RAM when supported; it does not inspect personal files or processes.

## Tests

```
python -m unittest -v test_nexus
```

Tests exercise persistence, local HTTP, denied missing-token and missing-consent requests, share/revoke, source search, exact byte recovery, sample media parsing, tamper rejection, resource limits, and mocked web/LLM transport. See TEST_RESULTS.txt and MANIFEST.json. Live cameras, microphone hardware, live API, actual remote website, Windows/Android device tests and integration with EIE Stage 51 are unverified. This is a working independent prototype, not a security audit.

Design direction: PatchworkWabbit / Wabbit Laboratory. Implementation assistance: ChatGPT (Milo).
