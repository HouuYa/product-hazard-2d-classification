# Twenty public recalls, coded

`public_recalls.csv` applies the codes to recalls published by the US Consumer Product Safety Commission. Each row links to the notice.

**This is an illustration, not data for analysis.** The codes were drafted with AI help from the public notice alone and have not been reviewed by an expert. The sample was picked by hand to cover many hazard types. The CPSC did not assign or endorse any code.

| Column | Meaning |
|---|---|
| `hf_primary`, `hf_secondary` | Cause codes |
| `dt_codes` | Harm codes, most severe first, separated by `;` |
| `fit` | `full`: the codes describe the case. `partial`: something is lost. `gap`: no suitable code exists |
| `coding_note` | The reason, and what is missing |
