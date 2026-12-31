# EIE Foundation v0.6 — Stage 70 complete source inventory
Fix 18 | 11 December 2026 | Static source inspection and Python introspection, not a fresh exploration run.

Source: `eie_foundation_v0_6_stage70_four_plane_workspace.py`

SHA-256: `f3f1e46feb7543cc388e5bd48c5436d40c5dadce8d04503b14f0b5269eaafad6`

9,384 lines; 603,108 bytes; 616 named function/method declarations (including nested and historical); 46 class declarations; 8 lambda expressions; 207 resolved Engine method names; 168 module-level function bindings (including aliases); 97 archive families. Counts are not counts of distinct mathematical operations.

## Build and storage identity
- Build: `EIE-foundation-v0.6-stage70-four-plane-workspace`
- Startup: `EIE Foundation v0.6-stage70 (Fix 18: four-plane workspace composition)`
- Historical replay format: `EIE-foundation-v0.6-stage31-return`
- Default archive: `eie_foundation_v0_6_stage70_four_plane_workspace_archive.json`
- Standard library imports only: collections, hashlib, json, os, sqlite3, sys, time.

## Source-level function inventory
Every named definition is listed in source order, including private methods, nested helpers and older implementations. “Resolved” means the method is the current attribute on final Engine, not necessarily naturally invoked. Older declarations may still be called through super() or aliases; absence of a resolved mark is not evidence of dead code. Source ranges refer to the exact SHA-256 above.
- L60–70 `S(state)` — module binding: S. Lay one unit in the current orientation, or cancel its opposite.
- L73–76 `I(state)` — module binding: I. One turn; orientation is retained even at zero magnitude.
- L79–80 `unit_counts(state)` — module binding: unit_counts
- L83–88 `display(state)` — module binding: display
- L91–92 `canonical(data)` — module binding: canonical
- L95–96 `digest(data)` — module binding: digest
- L100–120 `Engine@99.__init__(self, replay=False, session=1)`
- L122–137 `Engine@99.emit(self, family, key, data)`. Z0: all records receive an ID, recipe/evidence and clock stamp here.
- L139–141 `Engine@99.role(self, name, evidence, rule)`
- L143–155 `Engine@99.primitive(self, action, state, purpose)` — resolved Engine method. Every actual kernel invocation has a unique Z0 record; cache reads do not.
- L157–182 `Engine@99.walk(self, recipe)` — resolved Engine method
- L184–196 `Engine@99.establish(self)` — resolved Engine method
- L200–220 `Engine@99.recognise_first_split(self, prefix, action, whole)` — resolved Engine method
- L222–228 `Engine@99.operator(self, symbol, role)` — resolved Engine method
- L236–240 `Engine@99.want(self, right_state, source=None, label='', relation=None)` — resolved Engine method
- L242–251 `Engine@99.resolve_wants(self)` — resolved Engine method
- L253–264 `Engine@99.queue_arrivals(self)` — resolved Engine method
- L266–295 `Engine@99.archive_feedback(self, gid)` — resolved Engine method
- L298–299 `Engine@99.event(self, command, args)`
- L301–308 `Engine@99.summary(self)` — resolved Engine method
- L311–322 `validate_event(command, args)` — module binding: legacy_validate
- L325–348 `replay(records)` — module binding: _strict_replay_base. Independent rebuild from root and recorded commands, plus clock/hash validation.
- L351–363 `load(path)` — module binding: load
- L366–368 `checkpoint(records)` — module binding: checkpoint
- L371–377 `verify_checkpoint(records, receipt)` — module binding: verify_checkpoint
- L380–383 `write_atomic(path, obj)` — module binding: write_atomic
- L386–387 `read_receipt(path)` — module binding: read_receipt
- L390–416 `_save_json_locked(e, path)` — module binding: _save_json_locked. Caller owns the archive-wide lock.
- L419–427 `save(e, path)` — module binding: stage3_save
- L436–456 `number_query(text)` — module binding: number_query. Host notation only: parse coordinates, not arithmetic expressions.
- L445–448 `number_query.integer(t)`
- L459–461 `coordinates(state)` — module binding: coordinates
- L464–469 `number_name(xy)` — module binding: number_name
- L472–473 `path_name(recipe)` — module binding: path_name
- L476–480 `stamp_name(record)` — module binding: stamp_name
- L483–622 `navigation(e, text, section='overview')` — module binding: legacy_navigation
- L488–488 `navigation.rec(g)`
- L489–489 `navigation.path(g)`
- L490–490 `navigation.matches(state)`
- L491–491 `navigation.matchpath(g)`
- L492–492 `navigation.units(u)`
- L493–493 `navigation.scalar(u)`
- L494–494 `navigation.value(g)`
- L495–495 `navigation.ids(gs)`
- L496–496 `navigation.lock_matches(g)`
- L497–498 `navigation.target_or_operand(target, locks)`
- L499–499 `navigation.tag(result, operand)`
- L501–501 `navigation.put(sec, r, line)`
- L519–526 `navigation.expression(r, op, blocks, target, locks)`
- L638–651 `references(record)` — module binding: references
- L639–650 `references.scan(obj)`
- L655–666 `ArchiveIndex@653.__init__(self, e)`
- L668–713 `ArchiveIndex@653.direct(self, text)`
- L670–671 `ArchiveIndex@653.direct.state_match(v)`
- L672–673 `ArchiveIndex@653.direct.unit_match(v)`
- L674–684 `ArchiveIndex@653.direct.scan(d)`
- L715–722 `ArchiveIndex@653.trace(self, gid)`
- L725–738 `archive_all(e, text)` — module binding: archive_all
- L741–771 `debug_lookup(e, parts)` — module binding: legacy_debug
- L773–799 `help_text()` — module binding: legacy_help
- L802–818 `want_recipe(text)` — module binding: want_recipe
- L821–824 `compact_status(e)`
- L843–869 `Engine@842.__init__(self, replay=False, session=1)`
- L871–879 `Engine@842.record_relation(self, kind, key, paths, result, **details)` — resolved Engine method
- L881–898 `Engine@842._compress_one(self, recipe)` — resolved Engine method
- L900–934 `Engine@842._observe_arrival(self, recipe)`
- L940–945 `Engine@842._drain_arrivals(self)` — resolved Engine method
- L949–986 `Engine@842._observe_rays(self)` — resolved Engine method
- L988–997 `Engine@842._one_path(self, recipe)` — resolved Engine method
- L999–1003 `Engine@842._init_ordered(self)` — resolved Engine method
- L1005–1026 `Engine@842._cycle_tick(self)`
- L1028–1033 `Engine@842._branch_tick(self)` — resolved Engine method
- L1038–1044 `Engine@842.ordered(self, budget)` — resolved Engine method
- L1046–1053 `Engine@842.event(self, command, args)`
- L1056–1060 `validate_event(command, args)` — module binding: stage1_validate
- L1063–1090 `navigation(e, text, section='overview')` — module binding: navigation
- L1069–1071 `navigation.matches(g)`
- L1072–1074 `navigation.val(g)`
- L1093–1099 `debug_lookup(e, parts)` — module binding: _fix2_debug_lookup
- L1102–1107 `help_text()` — module binding: help_text
- L1110–1119 `compact_status(e)` — module binding: compact_status
- L1126–1127 `structural_record(record)` — module binding: structural_record
- L1129–1145 `zero_out(e, gid)` — module binding: zero_out. Resolve a record's typed evidence graph into independently checked root paths.
- L1147–1175 `recover_preview(obj)` — module binding: recover_preview. Rebuild structural records from surviving complete event log, even if storage order changes.
- L1191–1201 `Engine@1190.__init__(self, replay=False, session=1)`
- L1203–1206 `Engine@1190._existing(self, gid)` — resolved Engine method
- L1208–1210 `Engine@1190._open_zero(self, key, **details)`
- L1212–1219 `Engine@1190._associate(self, slot, source, **details)`
- L1221–1225 `Engine@1190._release_zero(self, slot)` — resolved Engine method
- L1227–1242 `Engine@1190._manual_bind(self, slot, source)`
- L1244–1275 `Engine@1190._zero_relation(self, record)`
- L1279–1290 `Engine@1190.zero_work(self, budget)` — resolved Engine method
- L1292–1318 `Engine@1190.event(self, command, args)`
- L1321–1330 `validate_event(command, args)` — module binding: stage2_validate
- L1333–1338 `zero_status(e)` — module binding: zero_status
- L1351–1353 `Engine@1350.__init__(self, replay=False, session=1)`
- L1355–1356 `Engine@1350._plane_for_state(self, state)` — resolved Engine method
- L1358–1363 `Engine@1350._origin_plane(self, gid)` — resolved Engine method
- L1365–1375 `Engine@1350._open_zero(self, key, **details)`
- L1377–1382 `Engine@1350._slot_descriptor(self, slot)`
- L1384–1391 `Engine@1350._associate(self, slot, source, **details)`
- L1393–1396 `Engine@1350._validate_binding(self, slot, source)` — resolved Engine method
- L1398–1405 `Engine@1350._manual_bind(self, slot, source)`
- L1407–1431 `Engine@1350.event(self, command, args)`
- L1434–1440 `validate_event(command, args)` — module binding: stage4_validate
- L1443–1476 `zn_sheet(e, gid)` — module binding: stage4_sheet_base, zn_sheet. Read-only character sheet: no duplicated stored clock or coordinate fields.
- L1462–1462 `zn_sheet.last(rows)`
- L1479–1482 `zn_status(e)` — module binding: zn_status
- L1494–1495 `stamped_id(r)` — module binding: stamped_id
- L1497–1507 `witness_db(path, kind, create=False)` — module binding: witness_db
- L1509–1559 `witness_sync(e, path)` — module binding: _stage61_witness_sync
- L1561–1563 `save(e, path)`
- L1565–1594 `historical_sheet(e, path, gid, character=False)` — module binding: _stage11_historical_sheet
- L1596–1603 `first_discoveries(e)` — module binding: first_discoveries
- L1605–1607 `good_record(r, g)` — module binding: good_record
- L1609–1626 `repair_inputs(path)` — module binding: repair_inputs
- L1628–1641 `repair_scan(path)` — module binding: repair_scan
- L1643–1657 `witness_candidates(path, g)` — module binding: witness_candidates
- L1659–1674 `surviving_stamp(path, g)` — module binding: surviving_stamp
- L1676–1682 `repair_state(recipe)` — module binding: repair_state
- L1684–1695 `path_evidence(survivors, g)` — module binding: path_evidence
- L1697–1749 `repair_work(path, budget=64, retry=False)` — module binding: repair_work
- L1751–1768 `repair_export(path, destination)` — module binding: repair_export
- L1790–1802 `Engine@1789.__init__(self, replay=False, session=1)`
- L1804–1810 `Engine@1789._role_value(self, kind, value)` — resolved Engine method
- L1819–1836 `Engine@1789.event(self, command, args)`
- L1840–1847 `validate_event(command, args)` — module binding: stage5_validate
- L1850–1854 `role_status(e)` — module binding: stage5_role_status
- L1857–1868 `stage3_zn_sheet(e, gid)` — module binding: stage3_zn_sheet
- L1881–1895 `Engine@1880.__init__(self, replay=False, session=1)`
- L1897–1899 `Engine@1880._expression_add_path(self, gid)` — resolved Engine method
- L1901–1924 `Engine@1880._expression_seed(self)`
- L1926–1946 `Engine@1880.expression_work(self, budget)` — resolved Engine method
- L1952–1963 `Engine@1880.event(self, command, args)`
- L1965–1970 `validate_event(command, args)` — module binding: stage6_strict_validate
- L1973–1974 `role_status(e)` — module binding: stage6_strict_status
- L1980–1986 `replay(records)` — module binding: _stage8_base_replay
- L2002–2015 `Engine@2001.__init__(self, replay=False, session=1)`
- L2017–2036 `Engine@2001._shape_spec(self, g)`
- L2038–2058 `Engine@2001._shape_split(self, g)`
- L2060–2074 `Engine@2001._shape_merge(self, g)`
- L2078–2081 `Engine@2001._shape_enqueue(self, shape, config, parent=None, slot=None)` — resolved Engine method
- L2083–2085 `Engine@2001._shape_successor(self, shape, config, slot, successor, parent)` — resolved Engine method
- L2088–2105 `Engine@2001._shape_candidate(self, shape, sources, **progress)`
- L2107–2117 `Engine@2001._shape_queue_join(self, shape, sources)`
- L2119–2124 `Engine@2001._shape_observed_join(self, shape, sources, key, recipe)`
- L2126–2131 `Engine@2001._queue_literal_pair(self, left, right, whole)` — resolved Engine method
- L2133–2142 `Engine@2001._observe_arrival(self, recipe)` — resolved Engine method
- L2144–2145 `Engine@2001._next_pair(self)` — resolved Engine method
- L2147–2148 `Engine@2001.pending_pairs(self)` — resolved Engine method
- L2150–2160 `Engine@2001._pair_tick(self)` — resolved Engine method
- L2162–2165 `Engine@2001._queue_return_reuse(self, ret, witness)` — resolved Engine method
- L2167–2177 `Engine@2001._return_zero(self, slot, binding, source, paths, mode, **details)`
- L2179–2191 `Engine@2001._reuse_tick(self)` — resolved Engine method
- L2194–2198 `Engine@2001._shape_resolve(self, key)`
- L2200–2207 `Engine@2001._shape_return_witness(self, shape, trial, role, inputs, witness, outputs)` — resolved Engine method
- L2209–2239 `Engine@2001._shape_index_witness(self, r)`
- L2241–2258 `Engine@2001._shape_compose(self)`
- L2261–2265 `Engine@2001._zero_relation(self, record)` — resolved Engine method
- L2267–2276 `Engine@2001._shape_index_arrivals(self)`
- L2278–2287 `Engine@2001._strict_role_return(self, role, inputs, witness, outputs)` — resolved Engine method
- L2289–2290 `Engine@2001._role_recipe(self, name, inputs)` — resolved Engine method
- L2292–2302 `Engine@2001.role_work(self, budget)`
- L2304–2309 `Engine@2001._cycle_tick(self)`
- L2311–2313 `Engine@2001.shape_work(self, budget)` — resolved Engine method
- L2315–2322 `Engine@2001._shape_bound_apply(self, shape, role_slot, operand_slots)` — resolved Engine method
- L2324–2328 `Engine@2001._shape_invoke(self, shape, rs, ops, role, name, inputs)` — resolved Engine method
- L2330–2373 `Engine@2001.event(self, command, args)`
- L2375–2386 `validate_event(command, args)` — module binding: stage9_validate
- L2388–2389 `role_status(e)` — module binding: stage9_status
- L2393–2398 `replay(records)` — module binding: replay
- L2425–2433 `Engine@2424.__init__(self, replay=False, session=1)`
- L2435–2441 `Engine@2424._shape_source(self, g)`
- L2443–2445 `Engine@2424._address_visit(self, visit)` — resolved Engine method
- L2447–2462 `Engine@2424._shape_trial(self)`
- L2464–2467 `Engine@2424._nested_enqueue(self, shape, trial, seq, parent=None)` — resolved Engine method
- L2469–2471 `Engine@2424._shape_witness_trial(self, shape, sources, trial)`
- L2473–2488 `Engine@2424._nested_tick(self)`
- L2490–2503 `Engine@2424._nested_match(self, item, witness, outputs)`
- L2505–2510 `Engine@2424._shape_index_witness(self, r)`
- L2512–2520 `Engine@2424._workspace_pass(self, local_paths=False)`
- L2522–2531 `Engine@2424._shape_orientation(self, visit)` — resolved Engine method
- L2533–2540 `Engine@2424.catchup(self, budget)`
- L2542–2559 `Engine@2424.event(self, command, args)`
- L2561–2568 `validate_event(command, args)` — module binding: _stage31_validate_coverage
- L2570–2571 `backlog_status(e)` — module binding: _stage11_backlog
- L2573–2574 `role_status(e)` — module binding: _stage14_role_status
- L2586–2590 `Engine@2585.__init__(self, replay=False, session=1)`
- L2592–2624 `Engine@2585._traversal_observation(self, r)`
- L2626–2644 `Engine@2585._digest_traversals(self)`
- L2646–2648 `Engine@2585._workspace_pass(self, local_paths=False)`
- L2650–2652 `Engine@2585.event(self, command, args)`
- L2655–2676 `historical_sheet(e, path, gid, character=False)` — module binding: _stage12_historical_sheet
- L2679–2681 `backlog_status(e)` — module binding: _stage12_backlog
- L2694–2700 `Engine@2693.__init__(self, replay=False, session=1)`
- L2702–2716 `Engine@2693._cycle_tick(self)` — resolved Engine method
- L2718–2755 `Engine@2693._pattern_seed(self)` — resolved Engine method
- L2757–2759 `Engine@2693._expression_seed(self)`
- L2761–2766 `Engine@2693._workspace_pass(self, local_paths=False)`
- L2768–2773 `Engine@2693._shape_index_arrivals(self)`
- L2777–2796 `master_sheet(e)` — module binding: _stage21_master_fix7
- L2798–2804 `historical_sheet(e, path, gid, character=False)` — module binding: _stage14_historical_sheet
- L2808–2813 `backlog_status(e)` — module binding: _stage14_backlog
- L2829–2833 `Engine@2827.__init__(self, replay=False, session=1)`
- L2835–2857 `Engine@2827._shape_queue_join(self, shape, sources)`
- L2859–2872 `Engine@2827._shape_observed_join(self, shape, sources, key, recipe)`
- L2876–2882 `historical_sheet(e, path, gid, character=False)` — module binding: _stage15_sheet_fix1
- L2886–2892 `role_status(e)` — module binding: _stage15_role_status_fix1
- L2896–2899 `backlog_status(e)` — module binding: _stage15_backlog_fix1
- L2914–2919 `Engine@2913.__init__(self, replay=False, session=1)`
- L2921–2924 `Engine@2913._shape_source(self, g)` — resolved Engine method
- L2926–2934 `Engine@2913._walk_edge(self, a, b, witness)` — resolved Engine method
- L2936–2944 `Engine@2913._shape_index_witness(self, r)`
- L2946–2971 `Engine@2913._shape_index_arrivals(self)`
- L2973–2977 `Engine@2913._walk_enqueue(self, shape, config, parent=None, slot=None, edge=None, seed=None)` — resolved Engine method
- L2979–2982 `Engine@2913._walk_successor(self, shape, config, parent, slot, old, new, witness)`
- L2984–2997 `Engine@2913._walk_expand(self, shape)` — resolved Engine method
- L2999–3035 `Engine@2913._shape_trial(self)`
- L3038–3043 `backlog_status(e)` — module binding: _stage17_backlog_fix3
- L3046–3047 `role_status(e)` — module binding: _stage17_role_status_fix3
- L3050–3055 `historical_sheet(e, path, gid, character=False)` — module binding: _stage17_sheet_fix3
- L3072–3076 `Engine@3071.__init__(self, replay=False, session=1)`
- L3078–3122 `Engine@3071._seed_role_expression(self, g)`
- L3124–3137 `Engine@3071.role_work(self, budget)` — resolved Engine method
- L3140–3144 `backlog_status(e)` — module binding: _stage18_backlog_fix4
- L3147–3150 `role_status(e)` — module binding: _stage18_role_status_fix4
- L3153–3158 `historical_sheet(e, path, gid, character=False)` — module binding: _stage18_sheet_fix4
- L3172–3175 `Engine@3171.__init__(self, replay=False, session=1)`
- L3177–3188 `Engine@3171._eq_path(self, g)`
- L3190–3201 `Engine@3171._eq_key(self, role, inputs)` — resolved Engine method
- L3203–3219 `Engine@3171._eq_proof(self, role, actual, original)`
- L3221–3229 `Engine@3171._eq_match(self, role, inputs, witness)` — resolved Engine method
- L3231–3246 `Engine@3171._eq_return(self, shape, trial, role, inputs, witness, outputs)` — resolved Engine method
- L3248–3252 `Engine@3171._eq_options(self, role, inputs)` — resolved Engine method
- L3254–3265 `Engine@3171._shape_index_witness(self, r)`
- L3267–3274 `Engine@3171._shape_resolve(self, key)` — resolved Engine method
- L3276–3285 `Engine@3171._shape_index_arrivals(self)` — resolved Engine method
- L3287–3306 `Engine@3171._nested_tick(self)`
- L3308–3324 `Engine@3171._nested_match(self, item, witness, outputs)`
- L3326–3351 `Engine@3171._seed_role_expression(self, g)`
- L3354–3356 `backlog_status(e)` — module binding: _stage19_backlog_fix5
- L3359–3362 `role_status(e)` — module binding: _stage19_status_fix5
- L3365–3368 `historical_sheet(e, path, gid, character=False)` — module binding: _stage19_sheet_fix5
- L3383–3387 `Engine@3382.__init__(self, replay=False, session=1)`
- L3389–3392 `Engine@3382._recursive_enqueue(self, node, link)` — resolved Engine method
- L3394–3419 `Engine@3382._recursive_node(self, application, trial, reduction=None, children=(), link=None)` — resolved Engine method
- L3421–3433 `Engine@3382._eq_path(self, g)`
- L3435–3439 `Engine@3382._eq_proof(self, role, actual, original)`
- L3441–3461 `Engine@3382._shape_compose(self)`
- L3463–3485 `Engine@3382._recursive_seed(self, node, link)` — resolved Engine method
- L3487–3498 `Engine@3382._nested_match(self, item, witness, outputs)`
- L3501–3503 `backlog_status(e)` — module binding: _stage20_backlog
- L3506–3507 `role_status(e)` — module binding: _stage20_status
- L3510–3513 `historical_sheet(e, path, gid, character=False)` — module binding: _stage20_sheet
- L3528–3535 `Engine@3527.__init__(self, replay=False, session=1)`
- L3537–3538 `Engine@3527._hypothesis(self, g)` — resolved Engine method
- L3540–3541 `Engine@3527._literal_hypothesis(self, g)` — resolved Engine method
- L3543–3544 `Engine@3527._literal_recipe(self, g)` — resolved Engine method
- L3546–3548 `Engine@3527._provisional_register(self, g, deps)` — resolved Engine method
- L3550–3552 `Engine@3527._provisional_wake(self, g)` — resolved Engine method
- L3554–3555 `Engine@3527._provisional_notify(self, g)` — resolved Engine method
- L3557–3573 `Engine@3527._provisional_feed(self, shape, trial, g, sources)` — resolved Engine method
- L3575–3581 `Engine@3527._provisional_queue_continuation(self, shape, config, trial, slot, source, g)` — resolved Engine method
- L3583–3595 `Engine@3527._seed_role_expression(self, g)` — resolved Engine method
- L3597–3619 `Engine@3527._shape_queue_join(self, shape, sources)` — resolved Engine method
- L3621–3632 `Engine@3527._shape_observed_join(self, shape, sources, key, recipe)` — resolved Engine method
- L3634–3651 `Engine@3527._shape_witness_trial(self, shape, sources, trial)`
- L3653–3674 `Engine@3527._provisional_resume(self, g)` — resolved Engine method
- L3676–3714 `Engine@3527._shape_compose(self)`
- L3716–3720 `Engine@3527._manual_bind(self, slot, source)` — resolved Engine method
- L3723–3732 `Engine@3527._eq_path(self, g)` — resolved Engine method
- L3734–3736 `Engine@3527._eq_proof(self, role, actual, original)`
- L3739–3740 `backlog_status(e)` — module binding: _stage21_backlog_fix7
- L3742–3743 `role_status(e)` — module binding: _stage21_status_fix7
- L3745–3748 `historical_sheet(e, path, gid, character=False)` — module binding: _stage21_sheet_fix7
- L3763–3844 `Engine@3762._workspace_pass(self, local_paths=False)`
- L3847–3853 `backlog_status(e)` — module binding: _stage22_backlog_fix8
- L3856–3859 `role_status(e)` — module binding: _stage23_role_status
- L3862–3865 `historical_sheet(e, path, gid, character=False)` — module binding: _stage22_sheet_fix8
- L3868–3871 `master_sheet(e)` — module binding: _stage22_master_fix8
- L3889–3896 `Engine@3888.__init__(self, replay=False, session=1)`
- L3898–3911 `Engine@3888._route_actions(self, g)` — resolved Engine method
- L3913–3945 `Engine@3888._route_reuse(self, context, comparison)`
- L3947–3988 `Engine@3888._learn_routes(self)`
- L3990–3992 `Engine@3888._digest_traversals(self)`
- L3995–4001 `backlog_status(e)` — module binding: _stage23_backlog
- L4004–4007 `master_sheet(e)` — module binding: _stage23_master
- L4010–4015 `historical_sheet(e, path, gid, character=False)` — module binding: _stage23_sheet
- L4031–4035 `Engine@4030.__init__(self, replay=False, session=1)`
- L4037–4060 `Engine@4030._traversal_observation(self, r)`
- L4062–4112 `Engine@4030._learn_operations(self)` — resolved Engine method
- L4114–4116 `Engine@4030._digest_traversals(self)`
- L4118–4121 `Engine@4030._eq_proof(self, role, actual, original)` — resolved Engine method
- L4124–4128 `backlog_status(e)` — module binding: _stage24_backlog
- L4131–4135 `role_status(e)` — module binding: _stage24_roles
- L4138–4142 `master_sheet(e)` — module binding: _stage24_master
- L4145–4148 `historical_sheet(e, path, gid, character=False)` — module binding: _stage24_sheet
- L4165–4174 `Engine@4164.__init__(self, replay=False, session=1)`
- L4176–4178 `Engine@4164._associate(self, slot, source, **details)`
- L4180–4182 `Engine@4164._return_zero(self, slot, binding, source, paths, mode, **details)`
- L4184–4188 `Engine@4164._core_is_registration(self, r)` — resolved Engine method
- L4190–4212 `Engine@4164._core_trace(self, r)`
- L4214–4223 `Engine@4164._core_signature(self, kind, ctx, ins, outs, proof)` — resolved Engine method
- L4219–4222 `Engine@4164._core_signature.token(q)`
- L4225–4246 `Engine@4164._core_index_witness(self, pattern, role, occ, seed=False)`
- L4248–4252 `Engine@4164._core_publish_occurrence(self, pattern, role, occ, seed=False)` — resolved Engine method
- L4254–4308 `Engine@4164._learn_core(self)` — resolved Engine method
- L4310–4312 `Engine@4164._digest_traversals(self)`
- L4315–4320 `backlog_status(e)` — module binding: _stage25_backlog
- L4323–4324 `role_status(e)` — module binding: role_status
- L4327–4328 `master_sheet(e)` — module binding: _stage25_master
- L4331–4334 `historical_sheet(e, path, gid, character=False)` — module binding: _stage25_sheet
- L4349–4354 `Engine@4348.__init__(self, replay=False, session=1)`
- L4356–4360 `Engine@4348._core_trace(self, r)` — resolved Engine method
- L4362–4377 `Engine@4348._part_record(self, whole, event, kind, ctx, ins, proof=None, path=None)` — resolved Engine method
- L4379–4387 `Engine@4348._part_primitive(self, whole, path)` — resolved Engine method
- L4389–4430 `Engine@4348._part_extract(self, obs)` — resolved Engine method
- L4432–4442 `Engine@4348._part_index(self, g, role, ins, outs, seed)` — resolved Engine method
- L4444–4472 `Engine@4348._part_split_merge(self, whole, parts, capacity)`
- L4474–4496 `Engine@4348._learn_parts(self)` — resolved Engine method
- L4498–4500 `Engine@4348._digest_traversals(self)` — resolved Engine method
- L4503–4508 `backlog_status(e)` — module binding: _stage26_backlog
- L4511–4512 `master_sheet(e)` — module binding: _stage30_master_return
- L4515–4518 `historical_sheet(e, path, gid, character=False)` — module binding: _stage26_sheet
- L4533–4566 `Engine@4532.__init__(self, replay=False, session=1)`
- L4568–4573 `Engine@4532._discovery_owners(self, row)` — resolved Engine method
- L4575–4588 `Engine@4532._imprint_discovery(self, row)` — resolved Engine method
- L4590–4599 `Engine@4532.emit(self, family, key, data)`
- L4601–4610 `Engine@4532._character_parts(self, owner)` — resolved Engine method
- L4612–4629 `Engine@4532.recall_resource(self, owner, source)`
- L4631–4645 `Engine@4532.recall_character(self, owner)`
- L4647–4653 `Engine@4532._walk_successor(self, shape, config, parent, slot, old, new, witness)` — resolved Engine method
- L4655–4668 `Engine@4532._route_resource(self, comparison)` — resolved Engine method
- L4670–4679 `Engine@4532._learn_routes(self)` — resolved Engine method
- L4681–4719 `Engine@4532._route_reuse(self, context, comparison)` — resolved Engine method
- L4721–4739 `Engine@4532._expression_seed(self)` — resolved Engine method
- L4741–4747 `Engine@4532._associate(self, slot, source, **details)`
- L4749–4754 `Engine@4532._coverage_bookkeeping(self, r)` — resolved Engine method
- L4756–4768 `Engine@4532._traversal_observation(self, r)` — resolved Engine method
- L4770–4794 `Engine@4532._complete_returns(self)` — resolved Engine method
- L4796–4809 `Engine@4532._connect_returned_knowledge(self, ret)` — resolved Engine method
- L4811–4819 `Engine@4532._resource_owners(self, ret)` — resolved Engine method
- L4821–4839 `Engine@4532._resource_links(self, ret)`
- L4841–4846 `Engine@4532._shape_witness_trial(self, shape, sources, trial)` — resolved Engine method
- L4848–4862 `Engine@4532._connect_split_slots(self, shape)` — resolved Engine method
- L4864–4872 `Engine@4532._connect_core_split_slots(self, g)` — resolved Engine method
- L4874–4887 `Engine@4532._shape_spec(self, g)` — resolved Engine method
- L4889–4906 `Engine@4532._index_recipe_transition(self, row)` — resolved Engine method
- L4908–4941 `Engine@4532._shape_split(self, g, capacity=None, components=None)`
- L4943–4953 `Engine@4532._available_shape(self, width, witness, components=None)`
- L4955–4990 `Engine@4532._shape_merge(self, g, trial=None)` — resolved Engine method
- L4992–4997 `Engine@4532._part_split_merge(self, whole, parts, capacity)` — resolved Engine method
- L4999–5128 `Engine@4532.event(self, command, args)`
- L5130–5159 `Engine@4532._return_zero(self, slot, binding, source, paths, mode, **details)`
- L5161–5171 `Engine@4532._shape_trial(self)` — resolved Engine method
- L5173–5191 `Engine@4532._core_index_witness(self, pattern, role, occ, seed=False)` — resolved Engine method
- L5193–5199 `Engine@4532._closed_record(self, source)` — resolved Engine method
- L5201–5240 `Engine@4532._structural_workspace(self, shape, trial, role, inputs, p, route)` — resolved Engine method
- L5242–5263 `Engine@4532._workspace_offer(self, shape, trial, seq, parent, start, stop, role, inputs, route=None)`
- L5265–5278 `Engine@4532._workspace_slot_order(self, slots)` — resolved Engine method
- L5280–5346 `Engine@4532._workspace_live(self)`
- L5348–5372 `Engine@4532._index_closed_result(self, row)` — resolved Engine method
- L5374–5378 `Engine@4532._shape_index_witness(self, r)` — resolved Engine method
- L5380–5398 `Engine@4532._closed_operand_trial(self, shape, trial, seq, parent)` — resolved Engine method
- L5400–5426 `Engine@4532._nested_tick(self)` — resolved Engine method
- L5428–5443 `Engine@4532._workspace_resume(self, shape, trial, seq, parent)` — resolved Engine method
- L5445–5458 `Engine@4532._nested_match(self, item, witness, outputs)` — resolved Engine method
- L5460–5508 `Engine@4532._route_trial(self, role, path, capacity)`
- L5510–5517 `Engine@4532._route_return(self, g)` — resolved Engine method
- L5519–5559 `Engine@4532._route_open_slots(self, role, path, actions, roster)` — resolved Engine method
- L5561–5581 `Engine@4532._shape_compose(self)`
- L5584–5587 `backlog_status(e)` — module binding: backlog_status
- L5589–5609 `sheet_resources(e, owner)` — module binding: sheet_resources
- L5612–5624 `historical_sheet(e, path, gid, character=False)` — module binding: _stage66_historical_sheet
- L5627–5634 `master_sheet(e)` — module binding: master_sheet
- L5638–5641 `validate_event(command, args)` — module binding: _stage43_validate
- L5655–5667 `debug_lookup(e, parts)` — module binding: _stage51_debug
- L5685–5748 `search_characters(e, query)` — module binding: search_characters. Read-only attribute lookup through existing returned character resources.
- L5701–5701 `search_characters.norm(x)`
- L5702–5708 `search_characters.fields(obj)`
- L5709–5716 `search_characters.text_values(obj)`
- L5717–5724 `search_characters.matches(row)`
- L5751–6003 `main()` — module binding: _stage61_main
- L6024–6027 `validate_event(command, args)` — module binding: _stage44_validate
- L6030–6035 `Engine@6029.__init__(self, *args, **kwargs)`
- L6037–6044 `Engine@6029.event(self, command, args)`
- L6046–6051 `Engine@6029._slot_descriptor(self, slot)` — resolved Engine method
- L6053–6072 `Engine@6029._earned_capacity(self, width)` — resolved Engine method
- L6074–6106 `Engine@6029._shape_split(self, g, capacity=None, components=None)`
- L6108–6117 `Engine@6029._available_shape(self, width, witness, components=None)` — resolved Engine method
- L6119–6170 `Engine@6029._coordinate_pass(self)` — resolved Engine method
- L6172–6174 `Engine@6029._workspace_pass(self, local_paths=False)`
- L6176–6201 `Engine@6029._shape_candidate(self, shape, sources, **progress)`
- L6223–6226 `validate_event(command, args)` — module binding: _stage45_validate
- L6229–6237 `Engine@6228.__init__(self, *args, **kwargs)`
- L6239–6247 `Engine@6228.event(self, command, args)`
- L6249–6268 `Engine@6228._inherit_learning(self, shape)` — resolved Engine method
- L6270–6274 `Engine@6228._shape_split(self, g, capacity=None, components=None)` — resolved Engine method
- L6276–6288 `Engine@6228._associate(self, slot, source, **details)` — resolved Engine method
- L6290–6293 `Engine@6228._return_zero(self, slot, binding, source, paths, mode, **details)`
- L6295–6330 `Engine@6228._learning_capacity_pass(self)`
- L6332–6339 `Engine@6228._workspace_pass(self, local_paths=False)` — resolved Engine method
- L6360–6371 `validate_event(command, args)` — module binding: _stage46_validate
- L6374–6376 `Engine@6373.__init__(self, *args, **kwargs)`
- L6378–6412 `Engine@6373.event(self, command, args)`
- L6414–6440 `Engine@6373._learning_capacity_pass(self)`
- L6443–6478 `recovery_capacity(survivors)` — module binding: recovery_capacity. Recover capacity from actual surviving counter, S transitions, split slots
- L6481–6499 `_recovery_neighbours(g, limit, survivors, reverse, dbs)` — module binding: _recovery_neighbours
- L6485–6487 `_recovery_neighbours.add(peer, kind, witness)`
- L6502–6597 `repair_expand(path, rounds=1)` — module binding: repair_expand. One host-invoked round advances each earned recovery slot once.
- L6600–6611 `import_recovery_learning(e, source)` — module binding: import_recovery_learning
- L6634–6637 `validate_event(command, args)` — module binding: _stage47_validate
- L6640–6646 `Engine@6639.__init__(self, *args, **kwargs)`
- L6648–6653 `Engine@6639._birth_index(self, row)` — resolved Engine method
- L6655–6659 `Engine@6639.emit(self, family, key, data)`
- L6661–6668 `Engine@6639.event(self, command, args)`
- L6670–6681 `Engine@6639._open_zero(self, key, **details)`
- L6683–6685 `Engine@6639._birth_parent(self, slot)` — resolved Engine method
- L6687–6702 `Engine@6639.birth_view(self, slot)` — resolved Engine method
- L6704–6708 `Engine@6639.recall_character(self, owner)`
- L6710–6716 `Engine@6639._birth_scopes(self, slot)` — resolved Engine method
- L6718–6742 `Engine@6639._birth_next(self, slot)`
- L6744–6767 `Engine@6639._learning_capacity_pass(self)` — resolved Engine method
- L6783–6786 `validate_event(command, args)` — module binding: _stage48_validate
- L6789–6793 `Engine@6788.__init__(self, *args, **kwargs)`
- L6795–6804 `Engine@6788.event(self, command, args)`
- L6806–6808 `Engine@6788._open_zero(self, key, **details)` — resolved Engine method
- L6810–6816 `Engine@6788.constructor_view(self, owner)`
- L6818–6821 `Engine@6788.recall_character(self, owner)` — resolved Engine method
- L6823–6828 `Engine@6788.recall_resource(self, owner, source)` — resolved Engine method
- L6830–6859 `Engine@6788._constructor_local_step(self, slot, binding, source)`
- L6861–6866 `Engine@6788._return_zero(self, slot, binding, source, paths, mode, **details)`
- L6880–6883 `validate_event(command, args)` — module binding: _stage49_validate
- L6885–6889 `Engine@6884.__init__(self, *args, **kwargs)`
- L6890–6896 `Engine@6884.event(self, command, args)`
- L6897–6918 `Engine@6884._spring_local(self, slot, binding, source, local_step)`
- L6919–6938 `Engine@6884._spring_transitions(self, slot, binding, source, c, tokens, counter)` — resolved Engine method
- L6939–6946 `Engine@6884._return_zero(self, slot, binding, source, paths, mode, **details)`
- L6960–6963 `validate_event(command, args)` — module binding: _stage50_validate
- L6965–6970 `Engine@6964.__init__(self, *args, **kwargs)`
- L6971–6978 `Engine@6964.event(self, command, args)`
- L6979–6988 `Engine@6964._shared_transition(self, path)` — resolved Engine method
- L6989–6999 `Engine@6964._shared_index(self)` — resolved Engine method
- L7000–7046 `Engine@6964._shared_offer(self, slot, binding, source, path)` — resolved Engine method
- L7047–7064 `Engine@6964._return_zero(self, slot, binding, source, paths, mode, **details)`
- L7076–7079 `validate_event(command, args)` — module binding: _stage51_validate
- L7081–7085 `Engine@7080.__init__(self, *args, **kwargs)`
- L7086–7092 `Engine@7080.event(self, command, args)`
- L7093–7098 `Engine@7080._typed_path_index(self)` — resolved Engine method
- L7099–7129 `Engine@7080._typed_path(self, source)` — resolved Engine method
- L7130–7156 `Engine@7080._spring_local(self, slot, binding, source, local_step)`
- L7171–7174 `validate_event(command, args)` — module binding: _stage52_validate
- L7177–7181 `Engine@7176.__init__(self, *args, **kwargs)`
- L7183–7218 `Engine@7176._connect_definition_role(self, name)` — resolved Engine method
- L7220–7242 `Engine@7176._connect_core_record(self, g)` — resolved Engine method
- L7244–7247 `Engine@7176.role(self, name, evidence, rule)`
- L7249–7256 `Engine@7176.emit(self, family, key, data)`
- L7258–7269 `Engine@7176.event(self, command, args)`
- L7271–7283 `Engine@7176.core_definition_view(self)` — resolved Engine method
- L7285–7290 `Engine@7176.constructor_view(self, owner)` — resolved Engine method
- L7293–7297 `debug_lookup(e, parts)` — module binding: _stage52_debug
- L7315–7318 `validate_event(command, args)` — module binding: _stage53_validate
- L7321–7326 `Engine@7320.__init__(self, *args, **kwargs)`
- L7328–7336 `Engine@7320._operational_role(self, name)` — resolved Engine method
- L7338–7341 `Engine@7320.role(self, name, evidence, rule)` — resolved Engine method
- L7343–7366 `Engine@7320._operational_coordinate(self, g)` — resolved Engine method
- L7368–7373 `Engine@7320.emit(self, family, key, data)`
- L7375–7384 `Engine@7320.event(self, command, args)`
- L7386–7402 `Engine@7320._operational_action(self, role, source)` — resolved Engine method
- L7404–7415 `Engine@7320._workspace_offer(self, shape, trial, seq, parent, start, stop, role, inputs, route=None)`
- L7417–7422 `Engine@7320.catchup(self, budget)` — resolved Engine method
- L7424–7460 `Engine@7320._workspace_live(self)`
- L7462–7469 `Engine@7320.operational_reuse_view(self)` — resolved Engine method
- L7473–7477 `debug_lookup(e, parts)` — module binding: _stage53_debug
- L7496–7499 `validate_event(command, args)` — module binding: _stage54_validate
- L7502–7505 `Engine@7501.__init__(self, *args, **kwargs)`
- L7507–7519 `Engine@7501.event(self, command, args)`
- L7521–7528 `Engine@7501._split_path(self, source)` — resolved Engine method
- L7530–7537 `Engine@7501._split_options(self, path)` — resolved Engine method
- L7539–7551 `Engine@7501._workspace_offer(self, shape, trial, seq, parent, start, stop, role, inputs, route=None)`
- L7553–7570 `Engine@7501._workspace_live(self)`
- L7572–7610 `Engine@7501._execute_recursive_split(self, source, path, parts, capacity, trial, role, witness)`
- L7612–7616 `Engine@7501.recursive_splitter_view(self)` — resolved Engine method
- L7619–7623 `debug_lookup(e, parts)` — module binding: _stage54_debug
- L7640–7643 `validate_event(command, args)` — module binding: _stage55_validate
- L7646–7649 `Engine@7645.__init__(self, *args, **kwargs)`
- L7651–7668 `Engine@7645.event(self, command, args)`
- L7670–7678 `Engine@7645._merger_offer(self, shape, trial, role, inputs, route=None)` — resolved Engine method
- L7680–7683 `Engine@7645._workspace_offer(self, shape, trial, seq, parent, start, stop, role, inputs, route=None)` — resolved Engine method
- L7685–7689 `Engine@7645._shape_candidate(self, shape, sources, **progress)`
- L7691–7694 `Engine@7645._execute_recursive_split(self, source, path, parts, capacity, trial, role, witness)` — resolved Engine method
- L7696–7713 `Engine@7645._workspace_live(self)` — resolved Engine method
- L7715–7721 `Engine@7645._merge_chain(self, path)` — resolved Engine method
- L7723–7759 `Engine@7645._execute_recursive_merge(self, sources, paths, path, capacity, trial, role, witness)` — resolved Engine method
- L7761–7765 `Engine@7645.recursive_merger_view(self)` — resolved Engine method
- L7768–7772 `debug_lookup(e, parts)` — module binding: _stage55_debug
- L7796–7799 `validate_event(command, args)` — module binding: _stage56_validate
- L7802–7804 `Engine@7801.__init__(self, *args, **kwargs)`
- L7806–7812 `Engine@7801.event(self, command, args)`
- L7814–7833 `Engine@7801._local_result_capacity(self, slot, shape)` — resolved Engine method
- L7835–7885 `Engine@7801._continue_local_result(self, slot, binding, source, paths, mode, details)` — resolved Engine method
- L7887–7892 `Engine@7801._return_zero(self, slot, binding, source, paths, mode, **details)` — resolved Engine method
- L7894–7901 `Engine@7801.local_pre_return_view(self)` — resolved Engine method
- L7904–7908 `debug_lookup(e, parts)` — module binding: _stage56_debug
- L7924–7927 `validate_event(command, args)` — module binding: _stage57_validate
- L7930–7933 `Engine@7929.__init__(self, *args, **kwargs)`
- L7935–7942 `Engine@7929.event(self, command, args)`
- L7944–7972 `Engine@7929._master_update_bundle(self, d)`
- L7974–7978 `Engine@7929.emit(self, family, key, data)`
- L7980–7997 `Engine@7929._resource_links(self, ret)`
- L7999–8004 `Engine@7929.master_update_view(self)` — resolved Engine method
- L8007–8011 `debug_lookup(e, parts)` — module binding: _stage57_debug
- L8026–8029 `validate_event(command, args)` — module binding: _stage58_validate
- L8032–8036 `Engine@8031.__init__(self, *args, **kwargs)`
- L8038–8044 `Engine@8031.event(self, command, args)`
- L8046–8048 `Engine@8031._inherit_index(self, ret)` — resolved Engine method
- L8050–8053 `Engine@8031._resource_links(self, ret)` — resolved Engine method
- L8055–8090 `Engine@8031._birth_next(self, slot)`
- L8092–8115 `Engine@8031._spring_local(self, slot, binding, source, local_step)`
- L8117–8121 `Engine@8031.emit(self, family, key, data)`
- L8123–8125 `Engine@8031.zn_inheritance_view(self)` — resolved Engine method
- L8128–8132 `debug_lookup(e, parts)` — module binding: _stage58_debug
- L8148–8151 `validate_event(command, args)` — module binding: _stage63_validate
- L8154–8159 `Engine@8153.__init__(self, *args, **kwargs)`
- L8161–8167 `Engine@8153.event(self, command, args)`
- L8169–8172 `Engine@8153._remember_unresolved(self, g)` — resolved Engine method
- L8174–8178 `Engine@8153._constructor_local_step(self, slot, binding, source)` — resolved Engine method
- L8180–8204 `Engine@8153._recovery_witness(self, g)` — resolved Engine method
- L8206–8217 `Engine@8153._birth_next(self, slot)` — resolved Engine method
- L8219–8240 `Engine@8153._spring_local(self, slot, binding, source, local_step)` — resolved Engine method
- L8242–8246 `Engine@8153.emit(self, family, key, data)`
- L8248–8255 `Engine@8153._master_update_bundle(self, d)` — resolved Engine method
- L8257–8258 `Engine@8153.execution_recovery_view(self)` — resolved Engine method
- L8261–8265 `debug_lookup(e, parts)` — module binding: _stage60_debug
- L8275–8354 `emergence_audit(e, detail=False)` — module binding: emergence_audit
- L8277–8277 `emergence_audit.count(k)`
- L8278–8282 `emergence_audit.check(ok, g, kind, why)`
- L8283–8290 `emergence_audit.independent(recipe)`
- L8291–8294 `emergence_audit.decode(state)`
- L8295–8295 `emergence_audit.row(g)`
- L8357–8361 `debug_lookup(e, parts)` — module binding: _stage62_debug
- L8370–8380 `_archive_lock(path)` — module binding: _archive_lock
- L8382–8407 `_sidecar_prefix(e, path, kind, deep=False)` — module binding: _sidecar_prefix
- L8409–8419 `archive_integrity(path, deep=False)` — module binding: archive_integrity. Offline diagnostic; never clears a lock or modifies discovery records.
- L8421–8436 `save(e, path)` — module binding: save
- L8438–8447 `witness_sync(e, path)` — module binding: witness_sync
- L8450–8458 `main()` — module binding: main
- L8467–8523 `coordinate_readiness(e, detail=False)` — module binding: coordinate_readiness. Inspect the existing queues without advancing any of them.
- L8473–8478 `coordinate_readiness.shape_status(g)`
- L8479–8480 `coordinate_readiness.capacities(width)`
- L8526–8530 `debug_lookup(e, parts)` — module binding: _stage63_debug
- L8543–8546 `validate_event(command, args)` — module binding: _stage64_validate
- L8549–8551 `Engine@8548.__init__(self, *args, **kwargs)`
- L8553–8559 `Engine@8548.event(self, command, args)`
- L8561–8569 `Engine@8548._route_trial(self, role, path, capacity)` — resolved Engine method
- L8571–8606 `Engine@8548._admit_route_path(self, route)` — resolved Engine method
- L8608–8613 `Engine@8548.operand_admission_view(self)` — resolved Engine method
- L8617–8621 `debug_lookup(e, parts)` — module binding: _stage64_debug
- L8632–8635 `validate_event(command, args)` — module binding: _stage65_validate
- L8638–8640 `Engine@8637.__init__(self, *args, **kwargs)`
- L8642–8648 `Engine@8637.event(self, command, args)`
- L8650–8655 `Engine@8637._earned_holder(self, slot)` — resolved Engine method
- L8657–8662 `Engine@8637._holder_source(self, source)`
- L8664–8667 `Engine@8637._shape_candidate(self, shape, sources, **progress)` — resolved Engine method
- L8669–8688 `Engine@8637.emit(self, family, key, data)`
- L8690–8709 `Engine@8637.holder_state(self, slot, history=False)`
- L8711–8723 `Engine@8637.holder_view(self, shape=None)`
- L8726–8732 `debug_lookup(e, parts)` — module binding: _stage65_debug
- L8745–8748 `validate_event(command, args)` — module binding: _stage66_validate
- L8751–8753 `Engine@8750.__init__(self, *args, **kwargs)`
- L8755–8761 `Engine@8750.event(self, command, args)`
- L8763–8765 `Engine@8750._holder_source(self, source)` — resolved Engine method
- L8767–8771 `Engine@8750._zero_holder_origin(self, slot)` — resolved Engine method
- L8773–8790 `Engine@8750._zero_holder_metadata(self, family, data)` — resolved Engine method
- L8792–8812 `Engine@8750.holder_state(self, slot, history=False)` — resolved Engine method
- L8814–8819 `Engine@8750.holder_view(self, shape=None)` — resolved Engine method
- L8822–8826 `debug_lookup(e, parts)` — module binding: _stage66_debug
- L8839–8842 `validate_event(command, args)` — module binding: _stage67_validate
- L8845–8847 `Engine@8844.__init__(self, *args, **kwargs)`
- L8849–8855 `Engine@8844.event(self, command, args)`
- L8857–8863 `Engine@8844._symbolic_label(self, slot, shape)` — resolved Engine method
- L8865–8890 `Engine@8844.emit(self, family, key, data)`
- L8892–8926 `Engine@8844.symbolic_sheet(self, owner)`. Read the actual Wabbit's own birth and direct character imprints.
- L8928–8936 `Engine@8844.symbolic_view(self)`
- L8939–8943 `historical_sheet(e, path, gid, character=False)` — module binding: historical_sheet
- L8946–8950 `debug_lookup(e, parts)` — module binding: _stage67_debug
- L8964–8967 `validate_event(command, args)` — module binding: _stage68_validate
- L8970–8972 `Engine@8969.__init__(self, *args, **kwargs)`
- L8974–8980 `Engine@8969.event(self, command, args)`
- L8982–8995 `Engine@8969._expression_components(self, witness)` — resolved Engine method
- L8997–9008 `Engine@8969._expression_compatible_shapes(self, components)` — resolved Engine method
- L9010–9042 `Engine@8969._expression_import(self, witness, components)`
- L9044–9053 `Engine@8969._shape_compose(self)`
- L9055–9062 `Engine@8969.expression_view(self, owner=None)` — resolved Engine method
- L9064–9085 `Engine@8969.expression_readout(self, receipt)` — resolved Engine method
- L9087–9092 `Engine@8969.symbolic_view(self)` — resolved Engine method
- L9094–9101 `Engine@8969.symbolic_sheet(self, owner)` — resolved Engine method
- L9104–9110 `debug_lookup(e, parts)` — module binding: _stage68_debug
- L9126–9129 `validate_event(command, args)` — module binding: _stage69_validate
- L9132–9134 `Engine@9131.__init__(self, *args, **kwargs)`
- L9136–9142 `Engine@9131.event(self, command, args)`
- L9144–9165 `Engine@9131.emit(self, family, key, data)` — resolved Engine method
- L9167–9177 `Engine@9131._expression_import(self, witness, components)` — resolved Engine method
- L9179–9231 `Engine@9131._recursive_symbolic_offer(self)` — resolved Engine method
- L9233–9266 `Engine@9131._recursive_symbolic_expand(self)` — resolved Engine method
- L9268–9271 `Engine@9131._shape_compose(self)`
- L9273–9280 `Engine@9131.recursive_workspace_view(self, owner=None)` — resolved Engine method
- L9277–9277 `Engine@9131.recursive_workspace_view.view(rows, field)`
- L9283–9287 `debug_lookup(e, parts)` — module binding: _stage69_debug
- L9299–9302 `validate_event(command, args)` — module binding: validate_event
- L9305–9307 `Engine@9304.__init__(self, *args, **kwargs)` — resolved Engine method
- L9309–9315 `Engine@9304.event(self, command, args)` — resolved Engine method
- L9317–9354 `Engine@9304._four_plane_offer(self)` — resolved Engine method
- L9356–9358 `Engine@9304._shape_compose(self)` — resolved Engine method
- L9360–9372 `Engine@9304.four_plane_view(self)` — resolved Engine method
- L9375–9379 `debug_lookup(e, parts)` — module binding: debug_lookup

## Class declarations (including historical layers)
- L99–308: `Engine()`
- L653–722: `ArchiveIndex()`
- L842–1053: `Engine(LegacyEngine)`
- L1190–1318: `Engine(Stage1Engine)`
- L1350–1431: `Engine(Stage2Engine)`
- L1789–1836: `Engine(Stage4Engine)`
- L1880–1963: `Engine(Stage5Engine)`
- L2001–2373: `Engine(Stage6StrictEngine)`
- L2424–2559: `Engine(Stage9Engine)`
- L2585–2652: `Engine(Stage11Engine)`
- L2693–2773: `Engine(Stage12Engine)`
- L2827–2872: `Engine(Stage14Engine)`
- L2913–3035: `Engine(Stage15Engine)`
- L3071–3137: `Engine(Stage17Engine)`
- L3171–3351: `Engine(Stage18Engine)`
- L3382–3498: `Engine(Stage19Engine)`
- L3527–3736: `Engine(Stage20Engine)`
- L3762–3844: `Engine(Stage21Engine)`
- L3888–3992: `Engine(Stage22Engine)`
- L4030–4121: `Engine(Stage23Engine)`
- L4164–4312: `Engine(Stage24Engine)`
- L4348–4500: `Engine(Stage25Engine)`
- L4532–5581: `Engine(Stage26Engine)`
- L6029–6201: `Engine(Stage43Engine)`
- L6228–6339: `Engine(Stage44Engine)`
- L6373–6440: `Engine(Stage45Engine)`
- L6639–6767: `Engine(Stage46Engine)`
- L6788–6866: `Engine(Stage47Engine)`
- L6884–6946: `Engine(Stage48Engine)`
- L6964–7064: `Engine(Stage49Engine)`
- L7080–7156: `Engine(Stage50Engine)`
- L7176–7290: `Engine(Stage51Engine)`
- L7320–7469: `Engine(Stage52Engine)`
- L7501–7616: `Engine(Stage53Engine)`
- L7645–7765: `Engine(Stage54Engine)`
- L7801–7901: `Engine(Stage55Engine)`
- L7929–8004: `Engine(Stage56Engine)`
- L8031–8125: `Engine(Stage57Engine)`
- L8153–8258: `Engine(Stage58Engine)`
- L8548–8613: `Engine(Stage63Engine)`
- L8637–8723: `Engine(Stage64Engine)`
- L8750–8819: `Engine(Stage65Engine)`
- L8844–8936: `Engine(Stage66Engine)`
- L8969–9101: `Engine(Stage67Engine)`
- L9131–9280: `Engine(Stage68Engine)`
- L9304–9372: `Engine(Stage69Engine)`

## Final Engine method resolution
Method → exact currently resolved definition.
- `__init__(self, *args, **kwargs)` — L9305
- `_address_visit(self, visit)` — L2443
- `_admit_route_path(self, route)` — L8571
- `_associate(self, slot, source, **details)` — L6276
- `_available_shape(self, width, witness, components=None)` — L6108
- `_birth_index(self, row)` — L6648
- `_birth_next(self, slot)` — L8206
- `_birth_parent(self, slot)` — L6683
- `_birth_scopes(self, slot)` — L6710
- `_branch_tick(self)` — L1028
- `_character_parts(self, owner)` — L4601
- `_closed_operand_trial(self, shape, trial, seq, parent)` — L5380
- `_closed_record(self, source)` — L5193
- `_complete_returns(self)` — L4770
- `_compress_one(self, recipe)` — L881
- `_connect_core_record(self, g)` — L7220
- `_connect_core_split_slots(self, g)` — L4864
- `_connect_definition_role(self, name)` — L7183
- `_connect_returned_knowledge(self, ret)` — L4796
- `_connect_split_slots(self, shape)` — L4848
- `_constructor_local_step(self, slot, binding, source)` — L8174
- `_continue_local_result(self, slot, binding, source, paths, mode, details)` — L7835
- `_coordinate_pass(self)` — L6119
- `_core_index_witness(self, pattern, role, occ, seed=False)` — L5173
- `_core_is_registration(self, r)` — L4184
- `_core_publish_occurrence(self, pattern, role, occ, seed=False)` — L4248
- `_core_signature(self, kind, ctx, ins, outs, proof)` — L4214
- `_core_trace(self, r)` — L4356
- `_coverage_bookkeeping(self, r)` — L4749
- `_cycle_tick(self)` — L2702
- `_digest_traversals(self)` — L4498
- `_discovery_owners(self, row)` — L4568
- `_drain_arrivals(self)` — L940
- `_earned_capacity(self, width)` — L6053
- `_earned_holder(self, slot)` — L8650
- `_eq_key(self, role, inputs)` — L3190
- `_eq_match(self, role, inputs, witness)` — L3221
- `_eq_options(self, role, inputs)` — L3248
- `_eq_path(self, g)` — L3723
- `_eq_proof(self, role, actual, original)` — L4118
- `_eq_return(self, shape, trial, role, inputs, witness, outputs)` — L3231
- `_execute_recursive_merge(self, sources, paths, path, capacity, trial, role, witness)` — L7723
- `_execute_recursive_split(self, source, path, parts, capacity, trial, role, witness)` — L7691
- `_existing(self, gid)` — L1203
- `_expression_add_path(self, gid)` — L1897
- `_expression_compatible_shapes(self, components)` — L8997
- `_expression_components(self, witness)` — L8982
- `_expression_import(self, witness, components)` — L9167
- `_expression_seed(self)` — L4721
- `_four_plane_offer(self)` — L9317
- `_holder_source(self, source)` — L8763
- `_hypothesis(self, g)` — L3537
- `_imprint_discovery(self, row)` — L4575
- `_index_closed_result(self, row)` — L5348
- `_index_recipe_transition(self, row)` — L4889
- `_inherit_index(self, ret)` — L8046
- `_inherit_learning(self, shape)` — L6249
- `_init_ordered(self)` — L999
- `_learn_core(self)` — L4254
- `_learn_operations(self)` — L4062
- `_learn_parts(self)` — L4474
- `_learn_routes(self)` — L4670
- `_learning_capacity_pass(self)` — L6744
- `_literal_hypothesis(self, g)` — L3540
- `_literal_recipe(self, g)` — L3543
- `_local_result_capacity(self, slot, shape)` — L7814
- `_manual_bind(self, slot, source)` — L3716
- `_master_update_bundle(self, d)` — L8248
- `_merge_chain(self, path)` — L7715
- `_merger_offer(self, shape, trial, role, inputs, route=None)` — L7670
- `_nested_enqueue(self, shape, trial, seq, parent=None)` — L2464
- `_nested_match(self, item, witness, outputs)` — L5445
- `_nested_tick(self)` — L5400
- `_next_pair(self)` — L2144
- `_observe_arrival(self, recipe)` — L2133
- `_observe_rays(self)` — L949
- `_one_path(self, recipe)` — L988
- `_open_zero(self, key, **details)` — L6806
- `_operational_action(self, role, source)` — L7386
- `_operational_coordinate(self, g)` — L7343
- `_operational_role(self, name)` — L7328
- `_origin_plane(self, gid)` — L1358
- `_pair_tick(self)` — L2150
- `_part_extract(self, obs)` — L4389
- `_part_index(self, g, role, ins, outs, seed)` — L4432
- `_part_primitive(self, whole, path)` — L4379
- `_part_record(self, whole, event, kind, ctx, ins, proof=None, path=None)` — L4362
- `_part_split_merge(self, whole, parts, capacity)` — L4992
- `_pattern_seed(self)` — L2718
- `_plane_for_state(self, state)` — L1355
- `_provisional_feed(self, shape, trial, g, sources)` — L3557
- `_provisional_notify(self, g)` — L3554
- `_provisional_queue_continuation(self, shape, config, trial, slot, source, g)` — L3575
- `_provisional_register(self, g, deps)` — L3546
- `_provisional_resume(self, g)` — L3653
- `_provisional_wake(self, g)` — L3550
- `_queue_literal_pair(self, left, right, whole)` — L2126
- `_queue_return_reuse(self, ret, witness)` — L2162
- `_recovery_witness(self, g)` — L8180
- `_recursive_enqueue(self, node, link)` — L3389
- `_recursive_node(self, application, trial, reduction=None, children=(), link=None)` — L3394
- `_recursive_seed(self, node, link)` — L3463
- `_recursive_symbolic_expand(self)` — L9233
- `_recursive_symbolic_offer(self)` — L9179
- `_release_zero(self, slot)` — L1221
- `_remember_unresolved(self, g)` — L8169
- `_resource_links(self, ret)` — L8050
- `_resource_owners(self, ret)` — L4811
- `_return_zero(self, slot, binding, source, paths, mode, **details)` — L7887
- `_reuse_tick(self)` — L2179
- `_role_recipe(self, name, inputs)` — L2289
- `_role_value(self, kind, value)` — L1804
- `_route_actions(self, g)` — L3898
- `_route_open_slots(self, role, path, actions, roster)` — L5519
- `_route_resource(self, comparison)` — L4655
- `_route_return(self, g)` — L5510
- `_route_reuse(self, context, comparison)` — L4681
- `_route_trial(self, role, path, capacity)` — L8561
- `_seed_role_expression(self, g)` — L3583
- `_shape_bound_apply(self, shape, role_slot, operand_slots)` — L2315
- `_shape_candidate(self, shape, sources, **progress)` — L8664
- `_shape_compose(self)` — L9356
- `_shape_enqueue(self, shape, config, parent=None, slot=None)` — L2078
- `_shape_index_arrivals(self)` — L3276
- `_shape_index_witness(self, r)` — L5374
- `_shape_invoke(self, shape, rs, ops, role, name, inputs)` — L2324
- `_shape_merge(self, g, trial=None)` — L4955
- `_shape_observed_join(self, shape, sources, key, recipe)` — L3621
- `_shape_orientation(self, visit)` — L2522
- `_shape_queue_join(self, shape, sources)` — L3597
- `_shape_resolve(self, key)` — L3267
- `_shape_return_witness(self, shape, trial, role, inputs, witness, outputs)` — L2200
- `_shape_source(self, g)` — L2921
- `_shape_spec(self, g)` — L4874
- `_shape_split(self, g, capacity=None, components=None)` — L6270
- `_shape_successor(self, shape, config, slot, successor, parent)` — L2083
- `_shape_trial(self)` — L5161
- `_shape_witness_trial(self, shape, sources, trial)` — L4841
- `_shared_index(self)` — L6989
- `_shared_offer(self, slot, binding, source, path)` — L7000
- `_shared_transition(self, path)` — L6979
- `_slot_descriptor(self, slot)` — L6046
- `_split_options(self, path)` — L7530
- `_split_path(self, source)` — L7521
- `_spring_local(self, slot, binding, source, local_step)` — L8219
- `_spring_transitions(self, slot, binding, source, c, tokens, counter)` — L6919
- `_strict_role_return(self, role, inputs, witness, outputs)` — L2278
- `_structural_workspace(self, shape, trial, role, inputs, p, route)` — L5201
- `_symbolic_label(self, slot, shape)` — L8857
- `_traversal_observation(self, r)` — L4756
- `_typed_path(self, source)` — L7099
- `_typed_path_index(self)` — L7093
- `_validate_binding(self, slot, source)` — L1393
- `_walk_edge(self, a, b, witness)` — L2926
- `_walk_enqueue(self, shape, config, parent=None, slot=None, edge=None, seed=None)` — L2973
- `_walk_expand(self, shape)` — L2984
- `_walk_successor(self, shape, config, parent, slot, old, new, witness)` — L4647
- `_workspace_live(self)` — L7696
- `_workspace_offer(self, shape, trial, seq, parent, start, stop, role, inputs, route=None)` — L7680
- `_workspace_pass(self, local_paths=False)` — L6332
- `_workspace_resume(self, shape, trial, seq, parent)` — L5428
- `_workspace_slot_order(self, slots)` — L5265
- `_zero_holder_metadata(self, family, data)` — L8773
- `_zero_holder_origin(self, slot)` — L8767
- `_zero_relation(self, record)` — L2261
- `archive_feedback(self, gid)` — L266
- `birth_view(self, slot)` — L6687
- `catchup(self, budget)` — L7417
- `constructor_view(self, owner)` — L7285
- `core_definition_view(self)` — L7271
- `emit(self, family, key, data)` — L9144
- `establish(self)` — L184
- `event(self, command, args)` — L9309
- `execution_recovery_view(self)` — L8257
- `expression_readout(self, receipt)` — L9064
- `expression_view(self, owner=None)` — L9055
- `expression_work(self, budget)` — L1926
- `four_plane_view(self)` — L9360
- `holder_state(self, slot, history=False)` — L8792
- `holder_view(self, shape=None)` — L8814
- `local_pre_return_view(self)` — L7894
- `master_update_view(self)` — L7999
- `operand_admission_view(self)` — L8608
- `operational_reuse_view(self)` — L7462
- `operator(self, symbol, role)` — L222
- `ordered(self, budget)` — L1038
- `pending_pairs(self)` — L2147
- `primitive(self, action, state, purpose)` — L143
- `queue_arrivals(self)` — L253
- `recall_character(self, owner)` — L6818
- `recall_resource(self, owner, source)` — L6823
- `recognise_first_split(self, prefix, action, whole)` — L200
- `record_relation(self, kind, key, paths, result, **details)` — L871
- `recursive_merger_view(self)` — L7761
- `recursive_splitter_view(self)` — L7612
- `recursive_workspace_view(self, owner=None)` — L9273
- `resolve_wants(self)` — L242
- `role(self, name, evidence, rule)` — L7338
- `role_work(self, budget)` — L3124
- `shape_work(self, budget)` — L2311
- `summary(self)` — L301
- `symbolic_sheet(self, owner)` — L9094
- `symbolic_view(self)` — L9087
- `walk(self, recipe)` — L157
- `want(self, right_state, source=None, label='', relation=None)` — L236
- `zero_work(self, budget)` — L1279
- `zn_inheritance_view(self)` — L8123

## Module function bindings and aliases
- `I(state)` — L73
- `S(state)` — L60
- `_archive_lock(path)` — L8370
- `_fix2_debug_lookup(e, parts)` — L1093
- `_recovery_neighbours(g, limit, survivors, reverse, dbs)` — L6481
- `_save_json_locked(e, path)` — L390
- `_sidecar_prefix(e, path, kind, deep=False)` — L8382
- `_stage11_backlog(e)` — L2570
- `_stage11_historical_sheet(e, path, gid, character=False)` — L1565
- `_stage12_backlog(e)` — L2679
- `_stage12_historical_sheet(e, path, gid, character=False)` — L2655
- `_stage14_backlog(e)` — L2808
- `_stage14_historical_sheet(e, path, gid, character=False)` — L2798
- `_stage14_role_status(e)` — L2573
- `_stage15_backlog_fix1(e)` — L2896
- `_stage15_role_status_fix1(e)` — L2886
- `_stage15_sheet_fix1(e, path, gid, character=False)` — L2876
- `_stage17_backlog_fix3(e)` — L3038
- `_stage17_role_status_fix3(e)` — L3046
- `_stage17_sheet_fix3(e, path, gid, character=False)` — L3050
- `_stage18_backlog_fix4(e)` — L3140
- `_stage18_role_status_fix4(e)` — L3147
- `_stage18_sheet_fix4(e, path, gid, character=False)` — L3153
- `_stage19_backlog_fix5(e)` — L3354
- `_stage19_sheet_fix5(e, path, gid, character=False)` — L3365
- `_stage19_status_fix5(e)` — L3359
- `_stage20_backlog(e)` — L3501
- `_stage20_sheet(e, path, gid, character=False)` — L3510
- `_stage20_status(e)` — L3506
- `_stage21_backlog_fix7(e)` — L3739
- `_stage21_master_fix7(e)` — L2777
- `_stage21_sheet_fix7(e, path, gid, character=False)` — L3745
- `_stage21_status_fix7(e)` — L3742
- `_stage22_backlog_fix8(e)` — L3847
- `_stage22_master_fix8(e)` — L3868
- `_stage22_sheet_fix8(e, path, gid, character=False)` — L3862
- `_stage23_backlog(e)` — L3995
- `_stage23_master(e)` — L4004
- `_stage23_role_status(e)` — L3856
- `_stage23_sheet(e, path, gid, character=False)` — L4010
- `_stage24_backlog(e)` — L4124
- `_stage24_master(e)` — L4138
- `_stage24_roles(e)` — L4131
- `_stage24_sheet(e, path, gid, character=False)` — L4145
- `_stage25_backlog(e)` — L4315
- `_stage25_master(e)` — L4327
- `_stage25_sheet(e, path, gid, character=False)` — L4331
- `_stage26_backlog(e)` — L4503
- `_stage26_sheet(e, path, gid, character=False)` — L4515
- `_stage30_master_return(e)` — L4511
- `_stage31_validate_coverage(command, args)` — L2561
- `_stage43_validate(command, args)` — L5638
- `_stage44_validate(command, args)` — L6024
- `_stage45_validate(command, args)` — L6223
- `_stage46_validate(command, args)` — L6360
- `_stage47_validate(command, args)` — L6634
- `_stage48_validate(command, args)` — L6783
- `_stage49_validate(command, args)` — L6880
- `_stage50_validate(command, args)` — L6960
- `_stage51_debug(e, parts)` — L5655
- `_stage51_validate(command, args)` — L7076
- `_stage52_debug(e, parts)` — L7293
- `_stage52_validate(command, args)` — L7171
- `_stage53_debug(e, parts)` — L7473
- `_stage53_validate(command, args)` — L7315
- `_stage54_debug(e, parts)` — L7619
- `_stage54_validate(command, args)` — L7496
- `_stage55_debug(e, parts)` — L7768
- `_stage55_validate(command, args)` — L7640
- `_stage56_debug(e, parts)` — L7904
- `_stage56_validate(command, args)` — L7796
- `_stage57_debug(e, parts)` — L8007
- `_stage57_validate(command, args)` — L7924
- `_stage58_debug(e, parts)` — L8128
- `_stage58_validate(command, args)` — L8026
- `_stage60_debug(e, parts)` — L8261
- `_stage61_main()` — L5751
- `_stage61_witness_sync(e, path)` — L1509
- `_stage62_debug(e, parts)` — L8357
- `_stage63_debug(e, parts)` — L8526
- `_stage63_validate(command, args)` — L8148
- `_stage64_debug(e, parts)` — L8617
- `_stage64_validate(command, args)` — L8543
- `_stage65_debug(e, parts)` — L8726
- `_stage65_validate(command, args)` — L8632
- `_stage66_debug(e, parts)` — L8822
- `_stage66_historical_sheet(e, path, gid, character=False)` — L5612
- `_stage66_validate(command, args)` — L8745
- `_stage67_debug(e, parts)` — L8946
- `_stage67_validate(command, args)` — L8839
- `_stage68_debug(e, parts)` — L9104
- `_stage68_validate(command, args)` — L8964
- `_stage69_debug(e, parts)` — L9283
- `_stage69_validate(command, args)` — L9126
- `_stage8_base_replay(records)` — L1980
- `_strict_replay_base(records)` — L325
- `archive_all(e, text)` — L725
- `archive_integrity(path, deep=False)` — L8409
- `backlog_status(e)` — L5584
- `canonical(data)` — L91
- `checkpoint(records)` — L366
- `compact_status(e)` — L1110
- `coordinate_readiness(e, detail=False)` — L8467
- `coordinates(state)` — L459
- `debug_lookup(e, parts)` — L9375
- `digest(data)` — L95
- `display(state)` — L83
- `emergence_audit(e, detail=False)` — L8275
- `first_discoveries(e)` — L1596
- `good_record(r, g)` — L1605
- `help_text()` — L1102
- `historical_sheet(e, path, gid, character=False)` — L8939
- `import_recovery_learning(e, source)` — L6600
- `legacy_debug(e, parts)` — L741
- `legacy_help()` — L773
- `legacy_navigation(e, text, section='overview')` — L483
- `legacy_validate(command, args)` — L311
- `load(path)` — L351
- `main()` — L8450
- `master_sheet(e)` — L5627
- `navigation(e, text, section='overview')` — L1063
- `number_name(xy)` — L464
- `number_query(text)` — L436
- `path_evidence(survivors, g)` — L1684
- `path_name(recipe)` — L472
- `read_receipt(path)` — L386
- `recover_preview(obj)` — L1147
- `recovery_capacity(survivors)` — L6443
- `references(record)` — L638
- `repair_expand(path, rounds=1)` — L6502
- `repair_export(path, destination)` — L1751
- `repair_inputs(path)` — L1609
- `repair_scan(path)` — L1628
- `repair_state(recipe)` — L1676
- `repair_work(path, budget=64, retry=False)` — L1697
- `replay(records)` — L2393
- `role_status(e)` — L4323
- `save(e, path)` — L8421
- `search_characters(e, query)` — L5685
- `sheet_resources(e, owner)` — L5589
- `stage1_validate(command, args)` — L1056
- `stage2_validate(command, args)` — L1321
- `stage3_save(e, path)` — L419
- `stage3_zn_sheet(e, gid)` — L1857
- `stage4_sheet_base(e, gid)` — L1443
- `stage4_validate(command, args)` — L1434
- `stage5_role_status(e)` — L1850
- `stage5_validate(command, args)` — L1840
- `stage6_strict_status(e)` — L1973
- `stage6_strict_validate(command, args)` — L1965
- `stage9_status(e)` — L2388
- `stage9_validate(command, args)` — L2375
- `stamp_name(record)` — L476
- `stamped_id(r)` — L1494
- `structural_record(record)` — L1126
- `surviving_stamp(path, g)` — L1659
- `unit_counts(state)` — L79
- `validate_event(command, args)` — L9299
- `verify_checkpoint(records, receipt)` — L371
- `want_recipe(text)` — L802
- `witness_candidates(path, g)` — L1643
- `witness_db(path, kind, create=False)` — L1497
- `witness_sync(e, path)` — L8438
- `write_atomic(path, obj)` — L380
- `zero_out(e, gid)` — L1129
- `zero_status(e)` — L1333
- `zn_sheet(e, gid)` — L1443
- `zn_status(e)` — L1479

## Anonymous callable inventory (lambda expressions)
- L1160: `lambda r: r['gid']`
- L1463: `lambda x: x['gid']`
- L1582: `lambda row: (row['interaction_id'], row['peer_id'])`
- L1603: `lambda x: x['gid']`
- L1640: `lambda x: (-x['dependents'], x['gid'])`
- L6100: `lambda item: self._existing(item[1])['data']['evidence']`
- L6570: `lambda x: (not (x[0] > g if forward else x[0] < g), x[1] == 'chronological', x[0] if forward else -x[0], x[1])`
- L9008: `lambda item: (0 if item[1] == width else 1 if item[1] > width else 2, abs(item[1] - width), item[0])`

## All archive families (in source order)
1. `events`
2. `paths`
3. `orientations`
4. `counter`
5. `plane`
6. `roles`
7. `slots`
8. `splitters`
9. `mergers`
10. `products`
11. `divisions`
12. `tangents`
13. `deadlocks`
14. `approaches`
15. `differences`
16. `groups`
17. `wanted`
18. `primitives`
19. `path_index`
20. `compressions`
21. `addition_routes`
22. `repeat_observations`
23. `operators`
24. `expression_slots`
25. `visits`
26. `feedback`
27. `operands_all`
28. `relations`
29. `cycles`
30. `work`
31. `zero_slots`
32. `zero_bindings`
33. `zero_releases`
34. `zero_returns`
35. `zero_applications`
36. `zn`
37. `role_values`
38. `role_applications`
39. `role_attempts`
40. `expression_visits`
41. `expression_cycles`
42. `expression_links`
43. `shape_splits`
44. `shape_merges`
45. `shape_trials`
46. `shape_composites`
47. `shape_applications`
48. `shape_composite_reuses`
49. `association_addresses`
50. `nested_reuses`
51. `nested_candidates`
52. `traversals`
53. `traversal_patterns`
54. `master_visits`
55. `pattern_contexts`
56. `pattern_candidates`
57. `pattern_confirmations`
58. `equivalence_reuses`
59. `recursive_expressions`
60. `provisional_expressions`
61. `provisional_resolutions`
62. `work_allowances`
63. `route_comparisons`
64. `route_reuses`
65. `operational_patterns`
66. `core_functions`
67. `core_observations`
68. `core_patterns`
69. `core_witnesses`
70. `core_fragments`
71. `core_splits`
72. `core_merges`
73. `archive_workspaces`
74. `workspace_mirrors`
75. `workspace_executions`
76. `workspace_continuations`
77. `workspace_routes`
78. `coordinate_learning`
79. `coordinate_executions`
80. `universal_learning`
81. `learning_lineages`
82. `recovery_learning`
83. `constructor_roots`
84. `constructor_local_steps`
85. `constructor_springs`
86. `constructor_transitions`
87. `shared_locations`
88. `shared_location_uses`
89. `constructor_witness_links`
90. `operational_primitive_uses`
91. `recursive_splitter_uses`
92. `recursive_merger_uses`
93. `local_pre_return_uses`
94. `zn_inheritance_uses`
95. `execution_recovery_uses`
96. `witnessed_operand_admissions`
97. `expression_imports`

## Command strings and diagnostic dispatch
The following are literal values used by comparisons against `cmd`, `command`, `parts[0]` or `parts` in main/event/debug/validation functions, including older layers. This is an exhaustive static candidate index for those comparison forms, not a claim that every historical command is still reachable. The function inventory and source provide exact argument checks.
- L311 `validate_event`: `explore`, `run`, `slot`, `want`
- L741 `debug_lookup`: `check`, `family`, `feedback`, `frontier`, `help`, `links`, `number`, `record`, `stats`, `trace`, `visits`
- L1046 `event`: `ordered`
- L1056 `validate_event`: `ordered`
- L1093 `debug_lookup`: `help`, `ordered`, `queue`
- L1292 `event`: `ordered`, `zero-bind`, `zero-enable`, `zero-open`, `zero-release`, `zero-reuse`, `zero-work`
- L1321 `validate_event`: `zero-bind`, `zero-enable`, `zero-open`, `zero-release`, `zero-reuse`, `zero-work`
- L1407 `event`: `zero-bind`, `zero-open`, `zero-reuse`, `zn-enable`, `zn-open`
- L1434 `validate_event`: `zn-enable`, `zn-open`
- L1819 `event`: `ordered`, `role-apply`, `role-enable`, `role-work`
- L1840 `validate_event`: `role-apply`, `role-enable`, `role-work`
- L1952 `event`: `expression-enable`, `expression-work`, `ordered`
- L1965 `validate_event`: `expression-enable`, `expression-work`
- L2330 `event`: `role-apply`, `shape-apply`, `shape-enable`, `shape-join`, `shape-merge`, `shape-split`, `shape-work`
- L2375 `validate_event`: `explore`, `role-apply`, `run`, `shape-apply`, `shape-enable`, `shape-join`, `shape-merge`, `shape-split`, `shape-work`, `slot`, `want`
- L2542 `event`: `catchup`, `ordered`, `shape-evaluate`, `shape-work`
- L2561 `validate_event`: `catchup`, `explore`, `run`, `shape-evaluate`, `slot`, `want`
- L4999 `event`: `archive-capacity-enable`, `character-links`, `closed-expression-enable`, `closed-result-reuse-enable`, `immediate-sheet-expansion`, `knowledge-connect`, `knowledge-reuse`, `recipe-roles-enable`, `resource-availability`, `return-coverage`, `slot-availability`, `structural-execution-enable`
- L5638 `validate_event`: `archive-capacity-enable`, `character-links`, `closed-expression-enable`, `closed-result-reuse-enable`, `immediate-sheet-expansion`, `knowledge-connect`, `knowledge-reuse`, `recipe-roles-enable`, `resource-availability`, `return-coverage`, `slot-availability`, `structural-execution-enable`
- L5655 `debug_lookup`: `links`, `recall`
- L5751 `main`: `?`, `backlog`, `catchup`, `debug`, `discovery`, `exit`, `explore`, `expression-work`, `first-discoveries`, `help`, `master`, `patterns`, `quit`, `recall`, `receipt`, `recover-preview`, `replay`, `role-apply`, `role-status`, `role-work`, `routes`, `rules`, `run`, `save`, `search`, `shape-apply`, `shape-evaluate`, `shape-join`, `shape-merge`, `shape-split`, `shape-work`, `show`, `slot`, `status`, `traversals`, `verify-receipt`, `version`, `want`, `who`, `zero`, `zero-bind`, `zero-open`, `zero-release`, `zero-reuse`, `zero-status`, `zero-work`, `zn`, `zn-open`
- L6024 `validate_event`: `coordinate-first-enable`
- L6037 `event`: `coordinate-first-enable`
- L6223 `validate_event`: `universal-learning-enable`
- L6239 `event`: `universal-learning-enable`
- L6360 `validate_event`: `reciprocal-learning-enable`, `recovery-learning-import`
- L6378 `event`: `reciprocal-learning-enable`, `recovery-learning-import`
- L6634 `validate_event`: `birth-inheritance-enable`
- L6661 `event`: `birth-inheritance-enable`
- L6783 `validate_event`: `constructor-enable`
- L6795 `event`: `constructor-enable`
- L6880 `validate_event`: `directional-spring-enable`
- L6890 `event`: `directional-spring-enable`
- L6960 `validate_event`: `shared-location-enable`
- L6971 `event`: `shared-location-enable`
- L7076 `validate_event`: `typed-execution-enable`
- L7086 `event`: `typed-execution-enable`
- L7171 `validate_event`: `core-definitions-enable`
- L7258 `event`: `core-definitions-enable`
- L7293 `debug_lookup`: `core-definitions`, `help`
- L7315 `validate_event`: `operational-reuse-enable`
- L7375 `event`: `operational-reuse-enable`
- L7473 `debug_lookup`: `help`, `operational-reuse`
- L7496 `validate_event`: `recursive-splitter-enable`
- L7507 `event`: `recursive-splitter-enable`
- L7619 `debug_lookup`: `help`, `recursive-splitter`
- L7640 `validate_event`: `recursive-merger-enable`
- L7651 `event`: `recursive-merger-enable`
- L7768 `debug_lookup`: `help`, `recursive-merger`
- L7796 `validate_event`: `local-pre-return-enable`
- L7806 `event`: `local-pre-return-enable`
- L7904 `debug_lookup`: `help`, `local-pre-return`
- L7924 `validate_event`: `master-update-enable`
- L7935 `event`: `master-update-enable`
- L8007 `debug_lookup`: `help`, `master-update`
- L8026 `validate_event`: `zn-inheritance-enable`
- L8038 `event`: `zn-inheritance-enable`
- L8128 `debug_lookup`: `help`, `zn-inheritance`
- L8148 `validate_event`: `execution-recovery-enable`
- L8161 `event`: `execution-recovery-enable`
- L8261 `debug_lookup`: `execution-recovery`, `help`
- L8357 `debug_lookup`: `all`, `emergence-audit`, `help`
- L8526 `debug_lookup`: `all`, `coordinate-readiness`, `help`
- L8543 `validate_event`: `witnessed-operand-enable`
- L8553 `event`: `witnessed-operand-enable`
- L8617 `debug_lookup`: `help`, `operand-admission`
- L8632 `validate_event`: `unassigned-slots-enable`
- L8642 `event`: `unassigned-slots-enable`
- L8726 `debug_lookup`: `help`, `holder`, `holders`
- L8745 `validate_event`: `zero-holder-enable`
- L8755 `event`: `zero-holder-enable`
- L8822 `debug_lookup`: `help`, `zero-holder`
- L8839 `validate_event`: `symbolic-wabbits-enable`
- L8849 `event`: `symbolic-wabbits-enable`
- L8946 `debug_lookup`: `help`, `symbolic-wabbits`
- L8964 `validate_event`: `expression-import-enable`
- L8974 `event`: `expression-import-enable`
- L9104 `debug_lookup`: `expression-import`, `expression-imports`, `help`
- L9126 `validate_event`: `recursive-workspace-enable`
- L9136 `event`: `recursive-workspace-enable`
- L9283 `debug_lookup`: `help`, `recursive-workspace`
- L9299 `validate_event`: `four-plane-workspace-enable`
- L9309 `event`: `four-plane-workspace-enable`
- L9375 `debug_lookup`: `four-plane-workspace`, `help`

## Command-line flags (literal strings in source)
`--archive`, `--archive-check`, `--archive-resync`, `--deep`, `--import-archive`, `--once`, `--recover-preview`, `--recovery-import`, `--repair-expand`, `--repair-export`, `--repair-scan`, `--repair-work`, `--retry`, `--rules`, `--version`

## Complete source emergence contract
This is the program’s declared contract, not independent certification that all rules have been achieved.

```text
EIE emergence contract (user-approved design)
1. Z0 is genesis; every ZN inherits association, return, release, recovery and I/S exploration.
2. S and I are the only mathematical primitives. Complete I cycles before advancing the S counter.
3. All four oriented counters are valid. Identity, orientation and numerical value are distinct.
4. Reuse existing witnessed capabilities before proposing any new mathematical rule.
5. No parallel mathematical counters, automatic resets, forced orientation framing or result generators.
6. Earn expression capacity from actual splitter/counter witnesses. Preserve all original pathways.
7. All compatible associations are potential exploration material; unresolved expressions remain unresolved.
8. Ordinary exploration is target-free; repair requests are explicitly separated and identified.
9. Return every discovery to Z0, including provisional discoveries and reciprocal identity/time imprints; no compression of originals.
10. Any new mathematical interpretation, scheduler policy or shortcut requires prior user approval.
11. Distinguish supplied infrastructure, inherited observers, witnessed reuse and independently established laws.
12. Do not claim mathematical emergence from matching a result alone. Preserve uncertainty and evidence.
13. Traversal and repeated-route witnesses return to Z0; no original path is discarded and no pattern automatically gains optimisation authority.
15. Literal splitting and merging may be recognised as soon as both parts and the executed whole exist; repeated blocks and other literal splits may be explored through their independent earned slots; a pending literal merger is provisional until its path emerges independently.
14. Master Z0 remains the original identity; witnessed patterns may inherit existing I/S exploration. No pattern is discarded or assumed to prove an infinite result.
16. Provisional associations retain their original evidence and never enter verified path or role indexes until independently witnessed. Numerical notation in compression records references earned counters rather than host length.
17. Fix 1: explore witnessed split components and their recorded reciprocal relationships; archive adjacency is not mathematical evidence. Preserve original routes and unfinished traversal. This user-authorised traversal is not an independently learned optimiser.
18. Fix 2: no role-specific block substitution. Explore the existing independent split slots, then use their literal merger. Pending joins are associations, not verified paths or mathematical products. Keep the master I/S traversal unchanged. Alternative traversals remain evidence until earned for reuse.
19. Fix 3: existing autonomous exact role work may return its witnessed role and ordered inputs to existing earned expression capacity, then use the same nested and witnessed relationship explorers. Preserve the independent witness and bindings. No new result formula or traversal optimiser.
20. Fix 4: reuse explicit equivalent-state feedback and witnessed path representations in compatible rooted operands. Preserve original IDs, orientation, action history and equivalence evidence. Literal action contexts require the same expanded recipe. Do not infer equivalence of unresolved expressions or distinct transformations.
21. Fix 5: witnessed producer-consumer links may associate a complete child expression into an existing earned parent slot. Preserve child identity, original input/output witnesses and independent local I/S context. Only established rooted outputs may be reused; do not treat unresolved expressions as values or infer general laws.
22. Fix 6: provisional literal and role expressions may be associated and explored through earned slots. Keep every dependency; do not index hypotheses as paths or independent role witnesses. Literal confirmation requires an independently explored path and confirmed dependencies; role expression resolutions require actual existing witnesses. Preserve the original hypothesis and all alternatives.
23. Fix 7: at each witnessed master orientation visit, grant one existing workspace pass per witnessed I action at zero, and per witnessed directional S action after successor emergence. Genesis has no unearned allowance. Do not change the master I/S order or rank mathematical relationships. Manual catchup keeps its explicit base-pass budget. This is a user-authorised allowance policy, not a learned optimiser.
24. Fix 8: compare actual equivalent rooted paths using their witnessed primitive execution sequences. Return strictly shorter witnessed alternatives through Z0 into existing pattern exploration, retaining original routes and unfinished work. No inferred equivalence across different orientations, general cost formula, automatic wall-clock ranking or master traversal replacement. Counter allowances are earned resources used by the user-authorised architecture.
25. Fix 9: expose recorded operational activities to existing traversal recognition; return exact repeated patterns to the Z0 character sheet and roles. Exact path associations may reuse the existing role evaluator. No autonomous host-code rewriting or authority to replace supported functions. Registration bookkeeping is not independent evidence.
26. Fix 9 extension: expose typed recurring operational structures and actual association-return-release cycles through Z0 and roles. Preserve alias structure across distinct identities. Existing typed witnesses may recall exact records using earned slots; no general unseen-input result, Python rewrite authority, or observer replacement.
27. Fix 9 core parts: expose actual recorded operational components via earned splitter and merger roles and existing typed core recognition. Shared primitive transition structure retains I/S distinctions. Only recorded event recall, not arbitrary code splitting, host effect execution or mathematical equivalence.
28. Archive workspaces: use witnessed lifecycle patterns for live foundational association, return and release; roles can be operands; ordered multiple outputs reopen earned slots. No arbitrary Python execution. The inherited scheduler and mathematical observers remain as fallback; general operational replacement not yet established.
29. Alternative workspace addressing: witnessed I selects a registered role, witnessed S selects an earned slot; actual archive paths supply alternative routes. Keep inherited walker, master cycles and all original records. Host addressing connection is user-authorised, not a discovered mathematical law. Live dispatch remains lifecycle-only.
30. Restore all Stage 28 recognition and exploration code. Index every returned association through the existing walker, distinguish its blank marker from the archived master identity, and imprint all post-genesis records on the master through the existing reciprocal witness stores. No new mathematical interpretation. Restoration is not independent-emergence certification.
31. Return connection: explicit actual master and existing role links on each original return; retain its source, binding, participating slot and provisional status. No new role inferred merely from return.
32. Preserve the Stage 31 archive version. Append explicit return-coverage activation and use the original Z0 bind/return/release protocol for each previously unreturned discovery. Maintain original records, identities and timestamps. Coverage bookkeeping is not independent discovery evidence.
33. Reconnect actual typed references of returned discoveries and returns using the original reciprocal walker. Preserve all archived events and master progression. Activation is recorded for same-archive replay; no new role, mathematical law, or scheduling policy.
34. Retain the witnessed original split seed and make the existing unassigned slot configuration accessible to the same walker, using existing return edges. Direct split-seed traversal includes the source record’s actual references. No new slot allocation, mathematical rule or scheduler.
35. Availability precedes verification: every existing return is a resource of Z0 and inherited by ZN, including provisional records. Connect actual participating identities to returned resources through the existing walker. Admit original provisional slot configurations to existing nested exploration without waiting for resolution. Keep evidence status distinct from availability. No new mathematical law or exploration order.
36. Every witnessed splitter opens its existing independent slots to inherited resources via the existing master and blank-marker map. Preserve the original and unassigned configurations. Feed each actual ordered core split configuration into the same frontier, irrespective of its evidence status or role type. No new selector, counter, slot allocator, execution rule or scheduler.
37. Character-sheet expansion: the existing reciprocal return links update a shared master view and direct ZN views automatically. Existing association calls recall original records from those views, with inherited access and actual return provenance. Views are rebuildable from the original archive; no new event, scheduler, mathematical rule or confirmation gate.
38. All explicitly imprinted archive participants are addressable character resources. Recall resolves the original record and its current witnessed links; the existing return map and walker expand automatically. Archive activation preserves earlier replay. Returned route comparisons are selectable roles at ordinary explorer starts, in either witnessed direction. Original branches and the inherited queue remain. No new mathematical rule or ranking.
39. Immediate character-sheet expansion: each original discovery is available at append time through the same master and participant views and reciprocal walker. The original ID is its discovery witness. Explicit return IDs remain distinct; no new mathematical rule, role, selector, or exploration order. Historic records remain unchanged.
40. Character recall exposes every existing reciprocal component alongside original returns. Attribute lookup and splitter traversal recall the same original addresses. No new relationship, return, selection rule or archive event.
38. Existing merger closes a complete ordered slot trial of any resource type. The first actual closure witnesses the boundary role (); output is a ZN with the original components, not an asserted mathematical result. Preserve original literal mergers, open trials, and all historical records.
39. Existing live workspace also invokes the established structural splitter and merger for actual closed structures and ordered operands, using earned capacity and the existing nested witness index. Unsupported combinations remain unresolved; no arithmetic result generator.
41. A closed expression may offer its own witnessed complete nested reduction as an additional operand branch through the existing boundary role and nested index. Preserve the original enclosure and unresolved alternatives; no new mathematical law, selector, slot count or schedule.
43. Existing I and S actions become available as roles using actual path transitions. Mixed literal recipes can be split into independently witnessed primitive path operands using the existing splitter. No arithmetic equivalence or novel execution result is supplied.
44. Z0 is universal association and transformation capability. Every actual path is an available Z0-derived transformation address; original identities and discoveries survive.
45. Earned counts are reusable search and splitter parameters. Witnessed duality permits independent I and S exploration. No separate mathematical counter or archive-size-derived count.
46. Splitter precedence: open independent blank slots to an actual earned count. New coordinate workspaces do not receive candidate components before their own plane exploration.
47. Association, learn and execute precede explicit return of the local attempt. Preserve unresolved associations, evidence, identity and time imprints. Existing return and release mechanisms remain.
48. Stage 44 experimental connection: coordinate-first batches use the existing master orientation hook and actual primitive transitions. Legacy witnesses and scheduler are preserved, not certified independently emergent. The supplied connection is not a discovered law.
49. The master Z0 grows through every actual discovery. Every descendant inherits the same expanding master resource view; local identity and history survive.
50. Every earned count expands learning as well as coordinate exploration. Existing splitter slots inherit the counter-unit lineage and use the same reciprocal resource walk. No independent mathematical learning counter.
51. Every genuine association participates in the common learning record before explicit return. Association is an actual attempted operation, not proof of a mathematical relationship. Archive coverage and registration are not independent learning evidence.
52. Earned resources are available in primitive ZN slots regardless of family or provisional status. A seed is a choice, never a compulsory coordinate candidate. Coordinate-first shape formation remains intact; learned choices enter the existing frontier and nested explorer.
53. Stage 45 is an experimental supplied connection of existing infrastructure. The master orientation order, previous records, earlier cohorts and pending alternatives survive. Universal availability is not universal executable-role certification.
54. All previously earned learning cohorts retain ongoing access to the expanding master; their own associations return through the common learning hook.
55. Recovery capacity is witnessed by surviving counter, splitter, primitive transition and learning lineage records; do not invent capacity if they are missing.
56. Earned duality supports forward and backward recovery work; subsequent earned slots may explore alternative tangents. Preserve each frontier and observed route.
57. Recovery traverses actual typed references and reciprocal character/discovery imprints; chronological neighbours are labelled as such, not mathematical proof.
58. Recovery observations are retained even when unresolved. On an independently verified original prefix, import them as new maintenance knowledge through ordinary Z0 return and inheritance.
59. Exact recovery still requires original record hashes, trusted checkpoint and deterministic replay. Structural or unresolved evidence never replaces original identity or time.
60. Stage 46 recovery is an offline host adapter using earned capacity witnesses, not yet execution of a live ZN inside a damaged archive. Host rounds are resumable resource controls, not mathematical limits. Legacy repair remains separately available.
61. Every new ZN inherits master, actual parent, anchor and surviving recovery witness addresses at birth. Birth metadata records the available historical boundary; master knowledge continues to grow. No copied archive or compulsory association.
62. Parent, predecessor, local character, tangent and recovery witnesses remain independently recallable through existing resources. Unresolved tangents are available without being treated as verified outcomes.
63. Earned learning slots may recall these witness routes using the existing association/return and expression frontier. Preserve original coordinate-first exploration and alternative witness links. Repeated recall of an identical address in one slot is not required as new association work.
64. Stage 47's witness scope rotation and indexes are supplied host connections, not independently learned search optimisation or live recovery execution. Historical archives replay under their original activation states.
65. All original and emerged resources can recall a shared Z0/I/S constructor address; new ZN birth records preserve that address and their actual lineage. Existing historical records remain unchanged.
66. In earned learning slots, an active association may recall a reciprocal witness through the same constructor before its explicit return. Exact existing I/S path witnesses may be rechecked locally; other typed witnesses remain unresolved as executable laws.
67. Stage 48 is a supplied shared recall and bounded local witness adapter. Per-source cursors and alternative archive edges persist; this is not proof of unrestricted local recursion, independently earned scheduling or universal execution.
68. Active earned learning slots may continue from a witnessed path before explicit return; each existing counter token permits a local transition attempt.
69. Local I direction completes its witnessed orientation cycle before S placement. Each resulting path becomes available to the same active character for its next transition. Preserve local continuation addresses across releases.
70. Non-path resources without a witnessed path remain unresolved; no invented graph-to-coordinate mapping. Stage 49 is a supplied local continuation adapter, not universal recursive execution or independently earned scheduling.
71. Stage 50 connects witnessed I and S endpoints sharing identical structural unit banks. Orientation, arrival/departure, original path IDs and execution IDs remain distinct.
72. Shared placement is an association, not path equivalence, multiplication, or an arithmetic result. Local active learning owners recall both witnessed resources before explicit return; existing earned splitter frontiers explore alternatives without supplied product formulas.
73. Endpoint indexing and reciprocal hookup are supplied host infrastructure; original paths remain. Unknown non-path execution, independently emerged scheduling, and mixed-coordinate products remain unproven. Historical replay is gated by explicit activation.
74. Stage 51 reconnects explicit typed path references to existing local directional continuation. No new arithmetic or scheduling rule. A missing or ambiguous execution remains unresolved.
75. The original binding and witness survive; the typed link records the verified path, execution and reference chain. Existing springs, historical activation and explicit return order are preserved.
76. Stage 52 explicitly connects the existing shared constructor to earned I, S, full-turn, split and merge roles and their original evidence, including definitions earned after constructor birth. The historical root snapshot stays immutable.
77. Observed core functions, observations and provisional patterns retain their actual typed dependencies and become directly reachable from the same constructor. Connections use the existing reciprocal walker, not an additional discovery scheduler or mathematical operation. This is supplied connectivity, not autonomous execution or a proof of new laws.
78. Stage 53 connects every earned role to the existing Z0 constructor and its evidence; availability alone does not establish executable generality.
79. An earned splitter and its own slots have reciprocal access to actual coordinate executions and shared I/S location witnesses, retaining distinct orientations and source records. Unfinished coordinate-first workspaces stay unfilled.
80. The existing nested workspace may invoke the already-earned I/S action on an actual path or explicit coordinate witness. Execute/reuse the original primitive transition in an earned slot, record it before explicit return, and offer the witnessed output through the existing role index. No multiplication formula, additional discovery lane or changed master orientation order. Other roles retain their existing exact/structural execution requirements.
81. Stage 54 allows the earned splitter to execute on actual witnessed I/S paths and validated coordinate path references. Only independently arrived literal parts qualify; missing parts remain pending. Original orientation, identity and primitive ancestry are retained.
82. The existing live queue and earned capacity handle each witnessed cut. Local bindings and split evidence precede explicit component returns. Each shorter nonprimitive component is offered back to the same splitter frontier, and actual outputs enter the existing nested witness index. No new mathematical operation, supplied product, automatic reset, or independent scheduler.
83. Stage 55 offers witnessed splitter outputs, existing path trials and typed nested merger inputs to the existing live workspace. Structural closure remains distinct from an executed path result.
84. A literal ordered join is usable only after the whole independently arrives through I/S; retain original primitive ancestry, orientation, ordered parts and existing join witness. Unvisited joins remain pending. No new gap generator, reset, arithmetic rule or scheduler.
85. The witnessed merger output is indexed as a path for subsequent nested evaluation and splitter frontier reuse. Local binding and merger evidence precede explicit result return; inherited immediate master imprints remain unchanged.
86. Stage 56 connects actual live I/S, recursive splitter and recursive merger path outputs to the existing directional spring while the originating slot is still bound. Original operation result and inherited-learning continuation remain unchanged.
87. Counter-born slots use their existing earned spring tokens. Legacy witnessed literal splitter slots may use their own actual path component for one local continuation; no independent mathematical count is created. Unfinished capacity is not filled.
88. Local transitions, shared-location associations and continuation evidence precede the original explicit result return. The resulting paths enter the existing splitter frontier. Immediate shared discovery imprints remain active; isolation and master-update semantics are not certified by Fix 6.
89. Stage 57 connects actual same-binding local continuation steps and shared-location uses to the original explicit Z0 return; the master and originating slot receive the same original stamped addresses. Original source and returned_paths are retained.
90. Local path handovers enter the existing witnessed first-return reuse queue. Only recorded primitive transitions and explicit shared-location evidence are admitted; unresolved executions do not become results.
91. Immediate master and character imprints remain active. Explicit handover is an additional lifecycle connection, not a transaction, isolation boundary, new mathematical law or replacement scheduler.
92. Stage 58 offers explicit handover paths available at a later learning slot's birth via one additional scope in the existing learning rotation; all original scopes remain. Preserve origin, return, birth boundary and lineage.
93. Accepted inherited paths anchor an independent local spring using earned capacity; record transitions before explicit return, preserve prior spring, offer outputs through existing learning frontier.
94. Handover scope skips backlog-only catchup; arbitrary role execution, direct predecessor execution and publication isolation are not certified. Historical replay remains activation-gated.
95. Stage 59 retains unresolved constructor step identities as pending work. The same earned learning slot can revisit one pending request per existing ordinary pass; unresolved requests rotate without manufacturing results. Backlog-only mode does not execute the new retry route.
96. Only an exact typed peer path or a direct witnessed tangent result with matching original operand, recipe and state can anchor recovery. The original unresolved record survives. The existing directional spring uses earned capacity and returns original recovery provenance and actual outputs through master Z0.
97. This is execution-witness reconnection, not missing-record reconstruction, arbitrary role execution or an independently emerged scheduling law. Historical replay remains activation-gated.
98. Stage 61 read-only verification counts finite path and typed relation proof witnesses. Independent host arithmetic is confined to verification and never used as a discovery resource. No exploration rules changed.
99. Stage 62 holds the archive lock across JSON, receipt and both SQLite sidecars; verifies surviving witness prefixes; lagging verified sidecars can be resynchronized. No discovery rule changed.
100. Stage 63 exposes the existing coordinate context and expression admission states without modifying their discovery rules, priorities or archive records.
101. Stage 64 retains role-only workspace routes and offers reciprocal witnessed path/role alternatives through existing earned capacity and typed execution. No new mathematical rule, target or replacement I/S schedule.
102. Stage 65 records u as the unassigned state of each existing earned splitter slot; its original identity, compatible resource, binding, return, release and partial trial remain separate. All positions use the same lifecycle; no extra resource, slot allocator or mathematical rule.
103. Stage 66: each earned ZN holder retains its original zero origin and own identity. 0u denotes that zero in unassigned context, displayed as u. Binding to the same identity or root zero uses the existing association cycle. No new zero resource, counter or scheduler; original records and their versioned annotations remain unchanged.
104. Stage 67: earned ZN births retain zero origin; first actual unassigned use and scoped symbolic occurrences are witnessed by existing interactions. Character sheets own those witness references. Earned capacity does not establish expression demand; unknown demand stays unknown until witnessed. Host notation labels do not assert an operation or mathematical law. No separate concept registry, mathematical counter or scheduler.
105. Stage 68: existing witnessed binary relations supply five occurrence demands independently of earned capacity. Existing free compatible splitter holders import original path, role and relation resources from master Z0. Partial imports retain missing positions and previous receipts; unused excess slots stay blank. Equality notation is not a new mathematical role. No new answer, counter or scheduler.
106. Stage 69: successive earned counter splitter workspaces retain the original counter prefix and owner reference. Existing closed-expression boundary witnesses can enter compatible outer slots; use original structural split/merge and nested evaluation. Partial imports retain the original owner reference and use its association cycle. No independent counter, slot allocator or mathematical result.
107. Stage 70: completed witnessed expression imports expose actual path occurrences to existing I/S and literal splitter definitions across all orientations, via compatible earned workspace and original search-owner association. Exact indexed reductions and live requests retain original witnesses. One additional offer on the existing composition pass; no supplied complex formula or new scheduler.
```

## Historical build history
- Stage 49: directional spring / pre-return continuation
- Stage 50: shared I/S location witnesses
- Stage 51: typed execution witness links
- Stage 52: Fix 2: Z0 core definition connectivity; permanent Fix 1 headers
- Stage 53: Fix 3: earned role reuse and live I/S workspace execution
- Stage 54: Fix 4: recursive witnessed path splitter execution
- Stage 55: Fix 5: recursive witnessed merger execution and cumulative limitations log
- Stage 56: Fix 6: operation result continuation before explicit local return
- Stage 57: Fix 7: explicit master handover of same-binding local discoveries
- Stage 58: Fix 8: operational inheritance of explicit handover paths
- Stage 59: Fix 9: unresolved execution recovery through existing learning slots
- Stage 60: Fix 10: repeated ordinary exploration verification; no discovery rule changes
- Stage 61: Fix 11: read-only mathematical path, relation and execution frontier audit
- Stage 62: Fix 12: full save lock, sidecar prefix checks and interrupted-save testing
- Stage 63: Fix 13: read-only coordinate readiness and execution admission trace
- Stage 64: Fix 13B: witnessed role/path alternatives in existing workspace routes
- Stage 65: Fix 14: explicit unassigned state on existing earned slot lifecycle
- Stage 66: Fix 14 correction: 0u rooted in original ZN zero origin; u display only
- Stage 67: Fix 15: first-use symbolic imprints on existing earned Wabbit sheets
- Stage 68: Fix 16: witnessed expression demand and existing master resource import
- Stage 69: Fix 17: recursive symbolic workspace, counter expansion and continued character participation
- Stage 70: Fix 18: four-plane expression operand admission and existing execution reuse

## Evidence and limits
See the separate specification, cumulative limitations register, and Stage 70 ordinary/mixed test outputs. No engine changes or new tests were made for this inventory.
