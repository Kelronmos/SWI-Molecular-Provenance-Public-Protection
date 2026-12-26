# Evidence and Provenance Model

## Core distinction

A molecule or material may be chemically identified without its source being known. A source may be documented without proving a specific batch entered a product. A product may contain a substance without proving an individual was exposed. Exposure does not by itself prove harm.

## Claim ladder

| Level | Claim | Minimum evidence expectation |
|---|---|---|
| 1 | Substance/material identified | Validated identification and quality controls |
| 2 | Source category plausible | Reliable reference data and alternatives considered |
| 3 | Specific source documented | Traceable source records |
| 4 | Supply-chain link corroborated | Independent records linking entities, product and time |
| 5 | Presence in product/environment measured | Representative sample, validated method and chain of custody |
| 6 | Exposure established | Exposure pathway and suitable measurement or documented evidence |
| 7 | Health or other harm assessed | Appropriate study design, confounder assessment and qualified review |
| 8 | Responsibility attributed | Multiple independent evidence streams, due process and legal review where relevant |

No level automatically establishes the next.

## Provenance graph

Nodes may include:
- substance/material;
- reference standard;
- sample;
- product;
- batch/lot;
- manufacturer;
- supplier;
- distributor;
- location;
- document;
- measurement;
- claim;
- reviewer.

Edges must carry a relationship type, source citation, date or time range, confidence/evidence state and limitations. Example relationships include `reported_in`, `measured_in`, `manufactured_by`, `supplied_by`, `distributed_by` and `sampled_at`.

## Required safeguards

- Preserve original records and record transformations.
- Keep observations separate from interpretations.
- Record missingness explicitly.
- Record conflicting evidence rather than silently choosing one account.
- Do not treat a database match as a verified commercial relationship.
- Do not publish sensitive facility, personal or child-level location information.
- Publish correction history and versioned datasets.
