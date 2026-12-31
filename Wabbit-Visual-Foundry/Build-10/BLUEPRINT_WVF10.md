# WVF 10 implemented blueprint

Verified earlier recipe archive + matching export manifest + image digest → read-only source import → per-frame alpha/boundary checks → sampled pixel measurements → category reference profile → descriptive similarity score → candidate archive → human review → comparison gallery.

Reference snapshots: 10 world illustrations for scenes, 7 character illustrations for sprites/animations; remaining 8 reference observations retained in the profiles but not used in current scoring. The existing WVF 01 observer samples quantized RGB, luminance, contrast, dark/light pixel share and adjacent-pixel edge proxy. For clips, every frame rectangle and alpha boundary is checked, and first/middle/last frames are sampled for style. Score is 100 × (1 − 0.45 × bounded palette distance / 0.30 − 0.55 × mean of five normalized metric gaps), with each gap capped at 1 and authored scale floors. This is an uncalibrated comparison objective, not a learned aesthetic classifier. Full concept art and runtime graphics have different detail/scale requirements.

Refinement branch: first scene variant per family → contrast factor 1.16, darkness-modulated diagonal hatching, deterministic paper-grain noise → preserve alpha → remeasure → retain parent reference, method and new raster hash. All alternatives remain candidates. Reuse content-addressed blobs; record trial/recall/review in hash-linked ledger. Prior source code and archive files are not mutated. Human review does not publish assets. Publication remains controlled by earlier source modules.

Next (Priority 7 / WVF 11): versioned read-only Nexus events for candidate summaries, verified source provenance and review decisions, with independent saves and explicit asset promotion. No claim of live integration in WVF 10.
