# MACMILLAN — Universal University Timetable and Unit Analysis System

**Official name:** MACMILLAN  
**Legacy technical identifier:** UUTUAS  
**Parent framework:** SEHSS  
**Status:** Framework established; implementation and validation in progress  
**Version:** 0.1.0

The official naming decision is recorded in [MACMILLAN/IDENTITY-DECISION.md](../MACMILLAN/IDENTITY-DECISION.md). The historical `UUTUAS` directory is retained temporarily to preserve provenance and compatibility. New user-facing material must use MACMILLAN.

## Mission

MACMILLAN is a jurisdiction-aware, institution-independent research and decision-support system for collecting, interpreting, comparing and analysing university academic calendars, programme structures, course/unit catalogues, teaching schedules, examination timetables and workload models worldwide.

It supports:
- analysis of academic years, terms, programmes and units;
- comparison of unit content, credits, prerequisites, outcomes and assessment;
- conflict detection and constrained draft timetable planning;
- workload and resource analysis;
- evidence, source provenance, version history and review decisions.

MACMILLAN is not an accreditor, registrar, university authority or replacement for institutional scheduling software. It must not certify programmes or publish official timetables without relevant institutional authorization.

## Core modules

| Module | Responsibility |
|---|---|
| MACMILLAN-01 Global Institution Registry | Jurisdictions, institutions, campuses and official domains |
| MACMILLAN-02 Academic Calendar Observatory | Academic years, terms and teaching weeks |
| MACMILLAN-03 Programme & Qualification Mapper | Awards, levels and programme structures |
| MACMILLAN-04 Unit/Course Intelligence | Codes, titles, credits, prerequisites and outcomes |
| MACMILLAN-05 Timetable Observatory | Sessions, times, venues and delivery modes |
| MACMILLAN-06 Assessment & Examination Planner | Assessment windows and examination schedules |
| MACMILLAN-07 Workload & Credit Analyzer | Notional hours, contact hours and independent study |
| MACMILLAN-08 Comparative Academic Analytics | Cross-institution and cross-jurisdiction comparison |
| MACMILLAN-09 Timetable Optimization | Conflict detection and constrained draft schedules |
| MACMILLAN-10 Evidence, Quality & Provenance | Source records, validation and audit trail |
| MACMILLAN-11 Reports & Visualizations | Institution profiles and comparison reports |
| MACMILLAN-12 Governance & Access | Roles, approvals, privacy, security and publication controls |

## Data and comparison rules

- Preserve original institutional codes, titles, terminology and credit units.
- Store normalized comparison fields separately from source-original fields.
- Never assume that a credit in one country equals a credit in another.
- Treat credits, notional workload and contact hours as distinct dimensions.
- Use jurisdiction-specific qualification and workload rules.
- Distinguish official, provisional, inferred and user-supplied records.
- Keep personal student/staff data out of public research datasets.
- Record source owner, URL, publication/update date, access date, academic year and verification status.
- Disclose method, limitations and comparability level in every comparison.

## Timetable constraints

Hard constraints may include room capacity/suitability, instructor availability, cohort conflicts, required contact hours, campus travel, accessibility, safety and institutional rules. Soft objectives may include minimizing student gaps, balancing daily load, reducing unnecessary evening/weekend sessions and improving room utilization. Hard constraints must never be silently relaxed; infeasible cases must be explained.

## Prototype baseline — 23 December 2026

The first validator prototype checks explicit timetable occurrences for room double-booking, cohort overlap, instructor overlap, room-capacity excesses and unknown room references. It requires offset-aware ISO-8601 times and compares intervals in UTC. Workload conversion is not estimated unless a jurisdiction/institution-specific rule is supplied.

- Ten local standard-library tests passed in the initial implementation record.
- An earlier GitHub Actions run passed: [run 51348326175](https://github.com/okinyioned-commits/Unified-codes/actions/runs/51348326175).
- Current implementation PR: [#3](https://github.com/okinyioned-commits/Unified-codes/pull/3).

The earlier run is historical evidence, not proof that the latest commit passes. The prototype is not a scheduler, optimizer or global data platform. Recurrence expansion, broader constraints, source ingestion, security, deployment and independent acceptance remain outstanding.

## Source coverage

See [GLOBAL-SOURCE-COVERAGE-REGISTER.md](GLOBAL-SOURCE-COVERAGE-REGISTER.md). It is an evidence intake specification and empty template, not proof of worldwide coverage. Do not publish a global percentage until the institution denominator is dated and reproducible.

## Human authority

Human approval is required for governing policy choices, resolving conflicting official records, restricted/personal data access, official publication, final institutional acceptance, spending and external commitments. A repository commit or passing software test is not academic approval or institutional authorization.

## Implementation sequence

1. Governance, data dictionary and evidence model.
2. Global institution/jurisdiction registry.
3. Calendar, programme, unit and timetable schemas.
4. Kenya pilot using official regulator and university sources.
5. Diverse international sample.
6. Source-grounded extraction and comparison validation.
7. Workload and conflict-analysis prototypes.
8. Reproducible reports and tests.
9. Country-by-country expansion using the coverage register.
10. Independent academic, scheduling and data-governance review before deployment.

## Status vocabulary

`PROPOSED`, `DISCOVERED`, `SOURCE-VERIFIED`, `NORMALIZED`, `ANALYZED`, `INDEPENDENTLY-REVIEWED`, `APPROVED`, `PUBLISHED`, `STALE`, `CONFLICTED`, `UNAVAILABLE`.
