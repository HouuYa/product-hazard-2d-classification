# Code tables

Taken from the v0.9.7 specification (27 April 2026). UTF-8 CSV.

- `hazard_factors.csv`: 50 cause codes. `mshel_element` is the top level (`H S M E L0 L1`), `group` the second level.
- `damage_types.csv`: 16 harm codes. `severity_min` and `severity_max` use this project's 0 to 5 scale, see [coding rules](../docs/coding-rules.md). `eu_safety_gate_draft` is an unchecked draft mapping.

Columns ending in `_ko` are the source text. Columns ending in `_en` are a working translation.
