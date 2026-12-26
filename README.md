# Product Hazard 2D Classification (PHICS)

**Code every product accident twice: once for what caused it, once for what harm it did.**

[한국어](README_KO.md) · Version 0.9.7, working draft · 50 cause codes × 16 harm codes

If a car crashes because its brakes failed, "brake failure" is the cause and "crash" is the result. Most accident statistics keep only one of the two, or mix them in one list. This system keeps both, as a pair.

| | Question | Example |
|---|---|---|
| **HF**, Hazard Factor | *Why* did it happen? | `HF.H.ELEC.BAT` battery defect |
| **DT**, Damage Type | *What* harm followed? | `DT.THERMAL.FIRE` fire or explosion |

## Why two codes?

The same harm can need very different action. Take three fires:

| Harm | Cause | What has to change |
|---|---|---|
| Fire | `HF.H.ELEC.BAT` battery defect | the product |
| Fire | `HF.S.NATL.ABS` no national standard exists | the standard |
| Fire | `HF.S.INFO` missing warnings | the instructions |

A harm code alone counts three fires. The pair shows who has to fix what.

## The codes at a glance

**Six families of cause, plus "unknown"** (50 codes, [full table](data/hazard_factors.csv))

| Family | Plain meaning | Codes |
|---|---|---|
| `HF.H` Hardware | something in the product itself, including its firmware | 21 |
| `HF.S` Standards and procedures | rules, inspection or safety information are missing or weak | 10 |
| `HF.M` Management | design review, quality system or legal compliance failed | 5 |
| `HF.E` Environment | heat, moisture or conditions of use | 3 |
| `HF.L0` User | who was using it: child, adult, older person, person with a disability | 4 |
| `HF.L1` Others involved | guardian, manufacturer, importer, agent, distributor, retailer | 6 |
| `HF.UNKNOWN` | not identified yet | 1 |

**Eight groups of harm** (16 codes, [full table](data/damage_types.csv))

Thermal · Electric · Mechanical · Choking, strangulation and drowning · Chemical · Body · Non-physical (psychological, economic, property) · Near miss

**Read a code like an address.** `HF.H.ELEC.BAT` = cause → hardware → electrical → battery.

## One real example

A 2024 US recall of [magnetic wireless power banks](https://www.cpsc.gov/Recalls/2024/Baseus-Magnetic-Wireless-Charging-Power-Banks-Recalled-Due-to-Fire-Hazard-Imported-by-Shenzhen-Baseus-Technology): the lithium-ion battery can overheat, with 39 fires and 13 burn injuries reported.

```
Cause  HF.H.ELEC.BAT      battery defect            (primary)
       HF.H.ELEC.OHT      overheating by design     (secondary)
Harm   DT.THERMAL.FIRE    fire or explosion         (primary)
       DT.THERMAL.BURN    burn
       DT.NON-PHYS.PROP   property damage
```

[Twenty public recalls](examples/public_recalls.csv) are coded the same way, including the ones the system does **not** handle well yet.

## Where it is used

| Use | Status |
|---|---|
| Collecting overseas recall information | In use |
| Collecting early signs of consumer accidents from social media and similar sources | In use |
| Classifying accidents reported to an AI call centre | Planned |

## Goal: an international standard

The aim is a common language, so that an accident recorded in Seoul, Tokyo or Brussels can be compared. **This is a goal. The system has not been submitted to or adopted by any standards body.**

The need is already on record. In its [Recommendation on Consumer Product Safety](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0459), the OECD encourages countries to work together on a global injury data taxonomy.

It builds on published work rather than starting from zero: the M-SHEL analysis in ISO 5665:2024, Japan's METI risk assessment handbook, EU and UK risk assessment methods, and ISO 12100. [How the design got here](docs/design-history.md) shows what was taken from each, what was tried and dropped, and why.

## Find your way around

| File | What it is for |
|---|---|
| [docs/coding-rules.md](docs/coding-rules.md) | How to code an accident, in seven rules |
| [docs/design-history.md](docs/design-history.md) | The thinking behind the codes, version by version |
| [docs/open-questions.md](docs/open-questions.md) | Known errors, gaps and next steps |
| [data/](data) | Both code tables as CSV, English and Korean |
| [examples/](examples) | Public recalls coded as a test |
| `python scripts/validate.py` | Checks the tables and the examples |

Can you find an accident that does not fit? [Open an issue](../../issues). That is the most useful thing you can send.

## Notes

- The Korean names and definitions are the source text. The English is a working translation.
- The full Korean specification is [v0.9.7 in the companion project](https://github.com/HouuYa/kc-regulation-based-product-hazard-analysis/blob/main/codebook/%EC%A0%9C%ED%92%88_%EC%9C%84%ED%95%B4%EC%9A%94%EC%9D%B8_%EB%B6%84%EB%A5%98%EC%B2%B4%EA%B3%84_%EC%A0%95%EB%A6%BD_PDR_v0_9_7.md). Its known errors are listed in [open questions](docs/open-questions.md).
- This is a personal repository by Seungho Bae. It is not an official publication of the Korean Agency for Technology and Standards or the Korean government.
- No licence has been chosen yet, so please ask before reusing the material.
