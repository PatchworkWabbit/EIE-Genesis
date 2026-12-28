# WEDE 09 implemented architecture — Priority 9

Author's design: PatchworkWabbit / Wabbit Quest. Purpose: expandable observation and expression archive alongside EIE, with shared discoveries, separate dialogue identities and optional LLM interpretation.

## Language feed and growth
Raw observation -> UTF-8 text -> normalized Unicode-aware token stream -> recurring 2..6 token chunks -> pair comparison frontier -> common prefix/suffix + variable contiguous span (1..5 tokens) -> exact example expansion check -> learned template, support and provenance -> held-out pattern matching -> speculative cross-template substitution -> candidate archive. No semantic or grammatical truth is inferred merely from the matching pattern. The tokenizer, finite slot width, matching algorithm, ranking preference and codec are authored primitives. Sentence frames are derived from observations, not supplied as a grammar table. A normalized compressed recipe references shared observed chunks and can expand back to the token sequence, not necessarily the exact original whitespace. The original UTF-8 is retained separately. Pairs are scheduled incrementally; extending the feed appends new comparisons without discarding prior ones. Unsupported recombinations remain hypotheses, never automatically become facts or observations. Physical resource constraints and quadratic growth make this a research foundation, not unlimited compute.

## Separate evidence lanes
- Shared observations: original language examples with source IDs. Private inputs: character-local memory, excluded from shared pattern induction.
- Explicit relationship teaching: user-supplied subject/relation/object labelled reported, not verified. Conflicting teachings can coexist. No logical contradiction solver yet.
- Structural patterns: exact match/reconstruction receipts, not semantic validation.
- Native function replay: original EIE44 binary action encode/decode/motion, text bytes and full path receipt, not a scheduled EIE proof.
- Native snapshots: actual verified ordinary native run from original adapter; separate from language-derived hypotheses.
- Game events: allowlisted Nexus event summaries, source and event IDs. Simulation evidence is not real-world proof.
- LLM interpretation: optional network output with bounded selected context; never automatically treated as evidence or allowed to execute actions.

## Runtime and integrity
SQLite append-only event store with hash chain and sequence guard; deterministic re-projection of observations, pair trials, patterns and composition candidates on startup/verify. Deep verification re-executes native binary/motion functions. Text knowledge remains accessible to all dialogue identities in the same archive; private memories are selected by identity. Role-conditioned offline recall is a minimal personality layer, not a learned personality model. The Atelier ID is bound on explicit import; no cosmetic DNA mutation. Dialogue response expression selects the existing inspect or idle atlas with the current quality setting. Studio 0.10 subclasses Studio 0.9 and adds a same-origin local workshop route; original code untouched. Independent WEDE local UI and CLI are also available. Local Nexus expression events carry only identity, turn ID, mode and animation, not raw dialogue. This single-player local contract is not a secure multiplayer architecture.

## Next work
Evidence-weighted meaning induction grounded in controlled world actions and contradictions; variable-role and multi-slot structures; hierarchical compression/recall of grammatical patterns; scalable indexed comparison; feedback and explicit candidate review; native scheduled symbol/sequence publication rather than only native function replay; math routing to EIE journal proof queries; richer personality dynamics and cooperative SIP reasoning; multiplayer authentication and per-player memory permissions; native character behavior with validated game actions. Do not claim these as implemented in this release.
