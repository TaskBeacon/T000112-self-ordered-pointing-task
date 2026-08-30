# Task Logic Audit

Written before task implementation, from the user-provided classic reference and independently retrieved methods.

## 1. Paradigm Intent

Self-Ordered Pointing Task (SOPT): self-generated response monitoring with nonspatial item memory. Vary set size 6, 8, 10, 12. Measure repeated item selections, first repeat serial position, unique choices, RT, immediate repeats and spatial-choice histories. Primary: Petrides & Milner (1982), doi:10.1016/0028-3932(82)90100-2. Supporting methods: Geurts et al. (2005), section 2.5.4, doi:10.1016/j.acn.2004.11.001; Daigneault & Braun (1993), Method/Procedure, doi:10.1080/01688639308402605. These are sources for a documented adaptation, not licensed original test materials or norms.

## 2. Block/Trial Workflow

Instructions → set announcement → N shuffled-array choice pages → next set announcement (memory reset) → completion. Each set size appears three successive times, ascending size order: 12 sets, 108 choices. Each set contains exactly N choices even after an error. Same N item identities remain available on every page; memory resets between sets. No accuracy feedback or marking of previously selected items.

Each logical data trial is ONE choice page (not the whole series): `choice` shows all N abstract figures until a click; `page_gap` is a 250 ms blank separating pages. The page gap is an inferred computerized page-turn equivalent. Mouse clicks outside targets do nothing. A 86400 s software safety ceiling is an explicit engineering adaptation of unlimited response time; an extraordinarily long omission is recorded separately and the next page follows. No response-speed instruction or visible deadline.

Custom preplanned conditions are required because each series must maintain an item pool across N pages, preserve exact serial positions and replay shuffled positions. `BlockUnit.generate_conditions(func=...)` produces a deterministic list of frozen, hashable PagePlan records; to_dict exposes `{condition_id,set_size,set_index,repetition,choice_index,item_order,layout_seed}`. Seed = configured overall_seed + set_index; shared 32-bit LCG and Fisher–Yates. Identical consecutive whole-array permutations are rejected. Individual figures may by chance remain in a position. `condition_weights` is null: exact set counts replace weighted label sampling. No condition randomness in run_trial.

## 3. Condition Semantics

`size_6`, `size_8`, `size_10`, `size_12`: respectively 6/8/10/12 distinct black abstract geometric silhouettes, in a centered four-column grid on white. Same neutral look for every figure; no digits, names, memorized-state color, correct-choice hint, or internal condition tokens on screens. Images are generated from explicit polygon coordinates, original to this adaptation. Config stores instructions, templates, position anchors, sizes and image paths. Chinese participant wording uses SimHei.

## 4. Response and Scoring Rules

Pointer targets are image bounding boxes. Runtime target names identify stable item identity regardless of spatial position; their names are not drawn. An item not previously clicked in the CURRENT set is novel; any previously clicked item is a repeat error, including nonconsecutive repeats. Update history only after a valid click. Save chosen item, slot, prior history, repeat_error, immediate_repeat, unique_count, first_error_position (null until repeat), response time, and set-completion summary. Omissions are not repetition errors and remain separately coded. No reward, punishment or automatic stopping on error. Continue key is config-defined `space` on instructions/set announcements/completion only.

## 5. Stimulus Layout Plan

Choice grid: four columns x = -330,-110,110,330 px; active rows centered with y = +190,0,-190 for 9–12 items or +95,-95 for 6–8 items. Partial final row is centered. Images/targets 120×120 px. Minimum separation 190 px leaves 70 px blank vertical gap and 100 px horizontal gap. Overall extent at 12 items is 780×500 px, safely inside 1280×800. No concurrent trial text. Announcement/instruction screens are centered text, height 28 px, wrapWidth 1000 px. Geometry does not assert physical degrees or device calibration. Visual QA must check actual 12-item screen.

## 6. Trigger Plan

Experiment start 1; instruction 2; set start 10; choice onset 20; valid click 30; choice completion 31; omission safety timeout 32; blank page gap 40; set end 90; experiment end 99. StimUnit owns phase/response/timeouts; main owns lifecycle. Behavioral mock loop driver only, no EEG or hardware synchronization claim.

## 7. Architecture Decisions (Auditability)

One explicit mode-aware main flow initializes config/runtime/SubInfo/StimBank, schedules complete sets, invokes BlockUnit, shows boundaries and writes reduced CSV plus a summary JSON. Thin run_trial only realizes preplanned item positions, sequences PsyFlow units, and updates a small set-history object. utils contains deterministic page plans and pure scoring/summary; it does not own timing, response capture, IDs or persistence. PsyFlow next_trial_id owns identity. A set-memory object is necessary because later choices depend on earlier responses; no adaptive difficulty/controller. No fallback branches or legacy shapes. Pointer capture is the existing shared framework primitive.

## 8. Inference Log

- Primary 1982 full text was not retrieved; primary bibliographic record plus user methods and supporting author/repository-indexed Method text were audited. Do not describe this as exact original-material replication.
- Geurts section 2.5.4 explicitly supports 6/8/10/12 abstract designs and three repetitions; Daigneault/Braun Procedure supports freely chosen order, no time limit, no error information and blank series boundaries.
- Original program-generated silhouettes replace original copyrighted test figures; their distinguishability and verbalizability need participant pilot testing. Nested pools reuse first N of twelve figures across set sizes, an adaptation not established as original.
- Digital mouse input, 250 ms page gap, 120 px figures, 1280×800 white window, seed algorithm, Chinese translation, and 86400 s safety ceiling are inferred engineering parameters. No enforcement of spatial strategy restrictions; retain slot histories for inspection.
- No practice trials are added. Instructions fully state memory reset and self-chosen order. A researcher should verify comprehension before research deployment.
- QA/simulation may use fewer complete repetitions and time scaling, but never incomplete sets or different scoring rules.
