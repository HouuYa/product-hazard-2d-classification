# How the design got here

[한국어](design-history_KO.md)

A code list shows only the answer. This page keeps the working: what was tried, what was dropped, and which published sources shaped each choice. The dates come from the working drafts.

## The question that started it

In December 2025 a working note listed Korean fire statistics, consumer injury reports and thirteen overseas recall sites side by side, and hit a problem. Their categories used words for the hazard, the cause and the harm as if they meant the same thing.

- No protective device → electric shock or burn
- No cut-off device → fire or burn

The left side is a cause. The right side is a harm. Putting both in one list makes it impossible to count either. The note ends: *these words must be separated.* Everything after that follows from it.

## Version by version

<img src="../assets/png/08-history.en.png" alt="Cause codes grew from 17 in version 0.2 to 50 in version 0.9.7" width="100%">

| Version | Date | What changed | Why |
|---|---|---|---|
| Notes | Dec 2025 | Cause and harm separated as concepts | Existing lists mixed them |
| 0.2 | 23 Feb 2026 | First two-code version: 17 causes, 10 harms | Flat list: electrical, physical, chemical, manufacturing |
| 0.3 | 24 Feb | 21 causes, 14 harms | EU cases did not fit: harmful fragrance, heavy metals, persistent chemicals, water products |
| 0.4 | 27 Feb | **Causes rebuilt on the six M-SHEL elements,** 30 causes, 16 harms | The flat list described products only. It had no place for missing standards, weak management or the user |
| 0.5 to 0.7 | 3 Mar | Rewritten in the form of a standard and named PHICS | To make it reviewable by standards people |
| 0.8 | 4 Mar | Rules for changing codes and for AI-suggested codes | AI had begun to suggest codes, and it can sound certain while being wrong |
| 0.9 | 4 Mar | 46 causes, harms arranged in groups, worst-case severity rule | See "Choices" below |
| 0.9.2 | Mar | 50 causes, severity levels written out | "Seller" was too broad, and the severity levels needed definitions |
| 0.9.4 to 0.9.6 | 9 Mar to Apr | Corrections for consistency | |
| **0.9.7** | 27 Apr 2026 | Current version, 50 causes and 16 harms | |

## Choices, and what was given up

**One list of hazards → two lists.** A single list is simpler to teach. It was dropped because the same fire can come from a bad cell, a missing standard or a missing warning, and each needs a different fix.

**Product-only causes → six M-SHEL elements.** The first versions could only blame the product. The M-SHEL view also looks at standards, management, environment and people.

**"User error" as a cause → never on its own.** From version 0.4, a user code must be paired with a management code. Blaming the user ends an investigation too early.

**"Inadequate standard" → absent or insufficient, at three levels.** One code could not tell a regulator what to do. Version 0.9 split it by international, national and company level, and by whether the rule is missing or merely weak. Writing a new standard and amending an old one are different jobs.

**"Regulatory problem" → illegal or outside the rules.** Deliberately skipping certification is an enforcement problem. A product that no scheme covers is a gap in the rules.

**"Fire" → fire, or a thermal event without fire.** Scorching and sparking are warnings. Counting them as fires inflates the numbers, and ignoring them loses the warning.

**"Seller" → manufacturer, importer, purchasing agent, distributor, retailer.** Each has different duties, and overseas direct purchase made the difference matter.

**Software as its own cause.** Version 0.9 added algorithm errors, firmware defects and faults that appear after an update, because a product can now become unsafe after it is sold.

**Physical harm only → psychological, economic and property harm too.** Added in version 0.4. The criteria for psychological harm are still weak, see [open questions](open-questions.md).

**One top severity level → death on its own.** EU and Japanese scales place death and permanent disability together at the top. So that deaths can be counted separately, level 5 is death and level 4 is life-threatening injury or permanent disability.

**Actual harm → the foreseeable worst case.** A near miss with a fatal potential should not look harmless in the data.

## What each source gave

Each row was checked against the source itself. The last column matters as much as the others, because a borrowed idea should not borrow authority the source never gave.

| Source | What it says | How it is used here | What it does not say |
|---|---|---|---|
| **ISO 5665:2024**, *Consumer incident investigation, requirements and guidance* ([ISO](https://www.iso.org/standard/81377.html)) | Annex A.4 describes M-SHEL analysis: management, procedures and information, products, environment, the person concerned, other people. It warns against blaming language | The six families of cause, and the rule that a user is never coded alone | The annex is informative. The standard gives no code list and no 0 to 5 severity scale |
| **METI risk assessment handbook for consumer products**, first edition, Japan ([PDF, Japanese](https://www.meti.go.jp/product_safety/recall/risk_assessment.pdf)) | Ranks harm in five steps from none to fatal, and asks for the assumed worst case rather than the harm that occurred | The severity levels and the worst-case rule | It puts death and permanent disability in one rank. Here they are separate levels, 5 and 4 |
| **ISO 12100:2010**, *Safety of machinery* | A hazard can be named by its origin or by the harm it may cause, and Table B.1 lists origins and consequences in separate columns. It also asks for the highest foreseeable severity to be considered | The closest precedent for two axes. Supports the worst-case rule | It covers machinery, and lets the user fill in only one of the columns. Here both are required |
| **Commission Implementing Decision (EU) 2019/417**, Safety Gate guidelines | Links product properties to injury scenarios and injuries, ranks severity in four levels, and takes the highest risk among the scenarios | Severity levels and the worst-case rule. Its hazard table is the checklist for [missing codes](open-questions.md) | It assesses risk. It is not a cause classification |
| **PRISM v2.0**, UK Office for Product Safety and Standards, October 2024 | Includes a section on psychological harm | Support for coding psychological harm | |
| **ISO/IEC Guide 51:2014**, *Safety aspects* | Defines harm and reasonably foreseeable misuse, and names older people, children and people with disabilities among the users to consider | The basis for the harm axis and the user codes | It gives no list of causes or harms |
| **Delegated Regulation (EU) 2024/3173** | Sets four harm levels, based on the medical care needed and later quality of life | The next version will use it as the main source for severity | It keeps death and severe disability in one level |
| **OECD Recommendation on Consumer Product Safety** ([OECD/LEGAL/0459](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0459)) | Encourages joint work on a global injury data taxonomy, aligned with well-established systems | The reason to aim for an international standard | It does not propose a taxonomy |

The ISO 12100 table, Guide 51 and the OECD text were matched to the design while preparing this page. They support it, but the working notes do not name them as the reason for the two axes.

## What may be new here

These are claims to be tested, not settled facts. A systematic comparison with other classifications has not been done.

1. **Cause and harm recorded as a pair for every case,** so the two can be cross-counted.
2. **The state of the standard is itself a cause code.** The data can show where a standard is missing or weak, which is what standards bodies need to know.
3. **A person is never the whole answer.** The data structure enforces it, not only the guidance text.
4. **It started from working data.** It was built to code overseas recalls and accident signals, then written up as a specification.
5. **It covers software and AI products,** including faults that appear after sale.

## Early evidence

The public [companion project](https://github.com/HouuYa/kc-regulation-based-product-hazard-analysis) shows why the cause axis is worth having:

| Data | Cases | Cause unknown |
|---|---|---|
| Accident investigation reports | 70 | 54 (77%) |
| Overseas recalls | 2,299 | 227 (10%) |

Accident reports often state the harm but not the cause. Recalls usually state the cause. With both coded the same way, recalls can suggest what to look for when an accident report cannot.
