# Synthetic validation evidence

`gate_report.json` is the unchanged final genuine five-gate report copied from `outputs/qa/gate_report.json` after all five gates passed. All trial data in its captured logs are automated QA/simulation, not participant observations. Prior failed attempts remain locally in outputs, with repairs summarized in ../build_validation.json.

The two PsychoPy PNGs show the actual Chinese instructions and actual 12-item array. Three protocol tests cover all earlier-choice repetition (including A/B/A), immediate repeats, per-set reset, timeout as a separate outcome, complete shuffled pools and layout bounds. Web parity and genuine browser exports are in the H companion's references/validation directory.

TAPS has no failures. Its recommendations warn about variable per-block trial counts (intentional N choices for N items), four smoke blocks (one complete series for each of four conditions), and no outputs/sim directory (actual separate outputs/sim_scripted and outputs/sim_sampler are present). None was suppressed by shortening the protocol.
