# WVF 07 blueprint — implemented Scene Composer

## Architecture
WVF 01 style snapshot → WVF 03 prop recipe snapshot → WVF 04 identities/rigs → WVF 06 motion recipe snapshot → WVF 07 scene construction → structural replay → candidate SVG/PNG layers, atlas and scene manifest → human review and dependency approval → future Nexus exchange.

## Construction specification
960 × 540 scene coordinates; eight scene families × six deterministic studies. Seeded layout variations change authored palette roles, detail density, arches, prop recipes and lighting. Eight conceptual layers: background, far, mid, walk, actors, foreground, effects and UI anchors. Exports include a static composite, a back composite (background/far/mid/walk), a front composite (foreground/UI), and a separate effects image. The viewer composites these with atlas animation actors. The underlying scene recipe preserves all layer assignments. A scene-specific workshop motif (e.g. table) may be authored rather than reused from grammar.

## Scene data contract
`wabbit.visual.scene/1` is the saved archive schema. Each recipe records family, variation, seed, canvas, layer order, palette, ordered walkline, prop IDs and attachment pivots, stable character identities, motion recipe IDs, actor pivots, lighting regions, entry/exit/interaction points, optional encounter zone and source archive hashes. The actor pivot uses a neutral-pose envelope, not physically exact foot planting. `wabbit.visual.scene-export/1` maps those recipes to checksummed SVG/PNG resources, animation atlas frame rectangles, frame times, loop flags and review states. Replaying the recipe regenerates the exact SVG. PNG bytes are checked against the export manifest; different rasterizer versions may produce different bytes.

## Scheduling and verification
The bounded frontier visits every family for a variation before moving to the next variation; 48 trials in total. Repeated requests are logged without duplicating recipes. Archive checksum, chained event records, deterministic reconstruction, source recipe replay, route/anchor checks, prop envelopes and identity checks enforce integrity. A scene can be structurally accepted while still being an unapproved visual candidate. Keep rejected/previous records. Publication additionally requires published source dependencies. Checksum/replay detects tested corruption, not a malicious rewrite of every source and checksum.

## Future interfaces
The seven workshop role labels reserve provenance categories (surveyor, gardener, bridge builder, lightkeeper, stage builder, archivist, dreamwalker); real cooperative workers are a future implementation. Priority 6 adds stronger visual quality measurements and human review tools. Priority 7 connects independent visual archives through versioned Nexus interfaces, with native EIE evidence kept distinct from game-side authored geometry. Actual parallax, GPU renderer, non-render capacity exchange, live PRIME encounter events and autonomous recipe evolution remain future work; do not silently replace the original art or game assets.
