# How to code an accident

Seven rules, taken from the v0.9.7 specification.

1. **Give every case both codes.** One primary cause (HF) and at least one harm (DT). Add secondary causes when they matter.
2. **Choose the primary cause in this order** when several apply: `H` > `S` > `M` > `E` > `L0`/`L1` > `UNKNOWN`. Start with the product, end with the person.
3. **Choose the most severe harm as the primary one.** Statistics count only the primary harm, so one fire that also burned someone is not counted twice.
4. **Never code a person alone.** A user or other-party code (`HF.L0`, `HF.L1`) must sit beside a management code (`HF.M.DES` or `HF.M.QMS`). If a child could misuse the product, the question is why the design allowed it.
5. **Rate severity by the reasonably foreseeable worst case,** not only by what happened. A smoking power bank that hurt nobody could have burned a house down. Record the higher of the actual and the foreseeable severity.
6. **Never delete a code.** Mark it deprecated and keep it, so old data can still be read.
7. **An AI may suggest, a person decides.** A suggested code needs a stated reason and human approval.

## Severity scale

This 0 to 5 scale is this project's own. Its starting point is the four levels in the EU guidelines (EU) 2019/417 and the five ranks in Japan's METI handbook. Both put death and permanent disability in one top level. Here death has its own level, 5.

| Level | Meaning |
|---|---|
| 5 | Death |
| 4 | Life-threatening injury or permanent disability |
| 3 | Serious injury, hospital treatment |
| 2 | Moderate injury |
| 1 | Slight injury |
| 0 | Negligible, near miss |

## Rule 4 in practice

A 2025 recall of a [toy kitchen](https://www.cpsc.gov/Recalls/2025/Backyard-Kids-Recalls-KidKraft-Farm-to-Table-Play-Kitchens-Due-to-Strangulation-Hazard-One-Death-Reported): a child's clothing can catch on its hooks while the child climbs, and one child died.

- Coding only `HF.L0.CHILD` would say "a child climbed on it", and nothing would change.
- `HF.M.DES` with `HF.L0.CHILD` says "the design did not allow for a child climbing on it", and the hooks can be redesigned.
