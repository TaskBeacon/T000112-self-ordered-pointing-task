# Task plot review

## Round 1 — reject

Built-in imagegen generated raw 1536×1024 timeline from actual stimulus screenshot. All four conditions and counts, page-turn timing, free choice, no feedback and reset note are present. Branding applied with the unchanged skill script. Actual final task_flow.png visually inspected: generated phase labels started near y100, leaving less header room than requested; fixed subtitle overlaps these phase labels. Must regenerate with a strictly empty first 190 px and phase headers below 200 px. Preserve array counts, angular black silhouettes, short labels and notes. No programmatic final figure reconstruction.

## Round 2 — reject
Header overlap is repaired in the branded final. Actual image count audit found 6-item arrays arranged 3+3 instead of canonical 4+2; shuffled 10-item array has 11 figures and shuffled 12-item array has 15. Reject for stimulus-count fidelity. Next attempt is a targeted image edit preserving all layout/text/header and replacing only incorrect arrays with exact counts and 4-column arrangement.

## Round 3 — accepted

Targeted imagegen edit corrected counts: both 6 arrays have 4+2, both 8 arrays 4+4, both 10 arrays 4+4+2, both 12 arrays 4+4+4. The actual branded task_flow.png was reopened and visually reviewed: centered title/construct and top-right borderless logo have clearance above phase labels; no overlaps or clipping; 250 ms blank and until-click timing labels readable. All arrays show the black angular aperture-bearing stimulus family, with no colored selected-state cue. Raster silhouettes are illustrative rather than pixel-exact copies; README explicitly links authority to original assets/QA. Whole-array identities and rearrangement are conveyed schematically. Footer explicitly says timeline not to scale and discloses 24 h safety cap. README embed present. Total imagegen calls: 3 (within user maximum 5). No programmatic timeline render; only required branding script.
