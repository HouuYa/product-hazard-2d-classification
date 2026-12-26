# Open questions

What is wrong, what is missing, and what comes next. Kept public on purpose: a standard needs reviewers more than it needs polish.

## Known errors in the v0.9.7 specification

Found by checking the text against its sources. The code tables are not affected. The full list, with the planned wording, is in the [plan for v0.9.8](v0.9.8-plan.md).

| In v0.9.7 | Correct |
|---|---|
| "Hazard factor" and "harm type" are quoted as definitions from ISO 5665, 3.4 and 3.5 | Those clauses define *consumer incident* and *consumer incident investigation*. The two terms are this project's own, built on *causal factor* (3.1), *underlying factor* (3.17) and *harm* (3.8) |
| The 0 to 5 severity scale is attributed to ISO 5665 | We found no such scale in that standard. The scale is this project's own |
| "M-SHELL" | ISO 5665 writes *M-SHEL* |
| (EU) 2024/3173 is called an implementing regulation | It is a Commission **delegated** regulation |

## Gaps in the codes

Coding [20 public US recalls](../examples/public_recalls.csv) gave 11 that fit, 6 that fit in part and 3 with no suitable cause code. The sample was picked by hand to cover many hazard types, so these are not success rates.

**Causes with no code**

- Instability or weak structure: a dresser that tips over, a mirror that falls off its mounting
- Flammable material: a mattress pad that fails a flammability rule
- Bacteria or mould: a contaminated conditioner
- A failed non-electrical safety device: a boiler switch that lets carbon monoxide build up
- Pressure burst: a carbonation bottle that explodes
- Button cells within a child's reach, now coded only as a "small part"

Most of these appear in the hazard table of the EU guidelines (EU) 2019/417, and several were in the first working notes of December 2025 but were not carried into the codes. The same notes also listed gaps that trap a body part, moving or flying parts, thin plastic film, expanding materials, noise and light.

**Harms with no good code**

- Internal injury from swallowed magnets or batteries. Choking does not describe it
- Infection
- Suffocation or entrapment without a cord

**Severity**

- A fall or tip-over is capped at 3, but tip-overs can kill children.
- Several harms that can kill, such as electric shock and poisoning, are capped at 4, while fire reaches 5. The rule for the caps needs to be stated or changed.
- Psychological harm needs its own severity criteria.
- Property damage is capped at 2, so damage to a whole building cannot be shown.
- Strangulation is capped at 5 in one table of the specification and at 4 in another.
- Guidance is needed on severity by body part.

## Before any standards proposal

1. Correct the errors above and decide on the gaps.
2. Have experts code the same cases independently and measure how often they agree.
3. Compare the codes with other schemes. The EU Safety Gate column in `data/damage_types.csv` is a first draft and has not been checked against the official list.
4. Have the English names and definitions reviewed.
5. Identify the right committee and national channel.
