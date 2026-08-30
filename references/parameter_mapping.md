# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| Set sizes | task.set_sizes | 6,8,10,12 | G2005 | Section 2.5.4 p464 | reference-supported | Abstract design version |
| Repetitions | task.repetitions | 3 successive series per size | G2005 | Section 2.5.4 | reference-supported | 108 choices |
| Memory rule | src/utils.py SetMemory | Any earlier chosen item in current set is repeat | PM1982; DB1993 | User procedure; DB Method | reference-supported | Reset between sets |
| Response pace | timing.response_deadline | 86400 s safety ceiling | DB1993 | Procedure: self-paced, accuracy emphasized | inferred adaptation | Ceiling differs from original unlimited time |
| Page turn | timing.page_gap | 0.25 s blank | DB1993 | Blank boundary concept, no digital timing | inferred | Digital transition |
| Layout | task.grid_columns/grid_dx/grid_dy/item_size | 4 / 220 / 190 / 120 px | G2005 | Shuffled arrays of abstract figures | inferred adaptation | Original generated figures |
| Pool overlap | assets/item_01–12 | First N reused across sizes | PM1982 | Unspecified in retrieved primary text | inferred adaptation | Potential proactive interference |
| Seed | task.overall_seed | 112031 plus set index | PM1982 | Spatial positions rearranged | inferred | LCG / Fisher–Yates |
| Language | task.language; stimuli.*.font | Chinese / SimHei | user | Local procedure | user-specified | Translation not normed |
| Input | task.response_mode | pointer | PM1982 | Pointing responses | adaptation | Mouse target bounding box |
| Feedback | stimuli | No correctness feedback | DB1993 | Method/Procedure | reference-supported | Errors do not stop set |
| Hardware | triggers; window | Behavioral mock; 1280×800 white | user | Behavioral acquisition default | inferred | No calibration claim |
