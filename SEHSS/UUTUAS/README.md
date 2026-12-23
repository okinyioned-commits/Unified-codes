# Universal University Timetable and Unit Analysis System (UUTUAS)

**Parent framework:** School of Education, Humanities and Social Sciences (SEHSS)  
**Status:** FRAMEWORK ESTABLISHED — implementation and validation in progress  
**Version:** 0.1.0  
**Repository:** `okinyioned-commits/Unified-codes`

## 1. Mission

UUTUAS is a jurisdiction-aware, institution-independent research and decision-support framework for collecting, interpreting, comparing and analysing university academic calendars, programme structures, course/unit catalogues, teaching schedules, examination timetables and workload models worldwide.

It is designed to help universities and academic researchers:
- understand how academic years, terms, programmes and units are structured;
- analyse unit content, credits, prerequisites, learning outcomes and assessment;
- compare academic systems without falsely treating unlike credit systems as equivalent;
- detect timetable collisions, excessive workload, poor distribution and resource constraints;
- generate draft timetable options subject to institutional rules and human approval;
- preserve evidence, source provenance, version history and review decisions.

UUTUAS is not an accreditor, registrar, university authority or replacement for institutional scheduling software. It does not certify a programme or publish an official timetable without the relevant institution's authorization.

## 2. Global scope and research boundary

The research ambition is worldwide coverage. "Worldwide" is a progressive evidence-collection target, not a claim that every university timetable is already publicly accessible or that a complete global census can be achieved immediately.

Coverage will be measured by:
1. countries and territories represented;
2. recognized institutions identified;
3. institutions with verified official academic calendars;
4. institutions with verified programme and unit catalogues;
5. institutions with official teaching timetables;
6. institutions with examination schedules;
7. records with current academic-year validity and provenance.

Use official university sources first, followed by national regulators/qualification authorities and other authoritative sources. Public data must be accessed lawfully and respectfully; do not bypass authentication, paywalls, robots restrictions or access controls. Record unavailable and non-public data as such rather than inventing it.

## 3. Core modules

| Module | Responsibility |
|---|---|
| UUTUAS-01 Global Institution Registry | Countries, jurisdictions, institutions, campuses and official domains |
| UUTUAS-02 Academic Calendar Observatory | Academic years, semesters, trimesters, quarters, modules and teaching weeks |
| UUTUAS-03 Programme & Qualification Mapper | Awards, levels, disciplines, programme structures and graduation rules |
| UUTUAS-04 Unit/Course Intelligence | Unit identity, codes, titles, credits, prerequisites, outcomes and content |
| UUTUAS-05 Timetable Observatory | Class sessions, days, times, venues, delivery modes and teaching staff where public |
| UUTUAS-06 Assessment & Examination Planner | Assessment windows, examination schedules and assessment patterns |
| UUTUAS-07 Workload & Credit Analyzer | Notional hours, contact hours, independent study and workload distribution |
| UUTUAS-08 Comparative Academic Analytics | Cross-institution and cross-jurisdiction comparisons |
| UUTUAS-09 Timetable Optimization | Conflict detection and constrained draft schedule generation |
| UUTUAS-10 Evidence, Quality & Provenance | Source records, confidence, validation, audit trail and review |
| UUTUAS-11 Reports & Visualizations | Institution profiles, comparison reports, calendars and timetable views |
| UUTUAS-12 Governance & Access | Roles, approvals, privacy, security and publication controls |

## 4. Universal data principles

- Preserve the institution's original course code, title, credit unit and terminology.
- Store normalized comparison fields separately from source-original fields.
- Never assume that a credit in one country equals a credit in another.
- Keep academic calendar types and teaching patterns configurable.
- Distinguish official, provisional, inferred and user-supplied records.
- Keep timetable event data separate from course catalogue data.
- Keep student personal data out of public research datasets; use anonymized or aggregate data.
- Record the source URL, issuing body, publication/update date, access date, academic year and verification status.
- Every comparison must disclose its method, limitations and comparability level.

## 5. Timetable constraints

**Hard constraints** may include room capacity, room suitability, lecturer unavailability, cohort conflicts, required contact hours, campus travel time, accessibility, safety and institutional rules.

**Soft objectives** may include minimizing student gaps, balancing daily load, distributing difficult units, reducing unnecessary evening/weekend sessions, balancing lecturer workload and improving room utilization.

Hard constraints must never be silently relaxed to improve a score. Infeasible cases must be reported with the reason and the smallest explainable conflict set where possible.

## 5A. Executable prototype baseline — 23 December 2026

A first UUTUAS timetable-validation engine prototype is available in [engine/](engine/README.md). Its current release candidate validates explicit timetable-event records and detects room double-booking, overlapping student cohorts, overlapping instructors, room-capacity excesses and unknown room references. Times require ISO-8601 offsets and are normalized to UTC for interval comparisons. Credit-to-workload calculation returns no estimate unless an institution/jurisdiction-specific conversion is explicitly supplied.

- Ten local standard-library unit tests passed.
- GitHub Actions validation passed: [run 51348326175](https://github.com/okinyioned-commits/Unified-codes/actions/runs/51348326175).
- Draft implementation PR: [#3](https://github.com/okinyioned-commits/Unified-codes/pull/3).

This is a prototype validator, not a timetable optimizer or global data platform. Recurrence expansion, campus travel, staff availability, accessibility/equipment rules, examination scheduling, source ingestion, multi-tenant security, deployment and official acceptance remain outstanding.

## 6. Human authority and operating model

The system may perform authorized discovery, extraction, classification, deduplication, draft analysis, testing and reporting without requiring the user to repeat "Go" for every routine step, where connected tools and permissions allow.

Human approval remains mandatory for:
- selecting or changing the governing institution or jurisdiction;
- resolving ambiguous or conflicting official records;
- changing academic policy assumptions;
- publishing or representing a timetable as official;
- accessing restricted or personal student/staff records;
- accepting a final institutional curriculum or timetable;
- spending money, creating external accounts or making commitments.

The system cannot independently run continuously between conversations unless an authorized scheduled automation or external service is configured. It must report this limitation honestly and preserve a resumable work queue.

## 7. Initial implementation sequence

1. Establish governance, data dictionary and evidence model.
2. Build global institution/jurisdiction registry.
3. Define academic calendar, programme, unit and timetable schemas.
4. Pilot on Kenya using regulator and university official sources.
5. Add a deliberately diverse international sample across regions and academic-calendar models.
6. Validate extraction and comparison rules against source documents.
7. Build workload and conflict-analysis prototypes.
8. Produce reports and test cases.
9. Expand country-by-country using a transparent coverage register.
10. Obtain independent academic, scheduling and data-governance review before operational deployment.

## 8. Current evidence baseline

Initial research confirms:
- Kenya's Commission for University Education (CUE) curriculum guidance expects programme documentation to identify unit codes/titles, credit and contact hours, lecturer/student workload, and unit distribution by academic period.
- Public university scheduling examples demonstrate the value of section-specific meeting patterns, times, rooms and instructor assignments.
- Timetabling research treats curriculum compliance, student workload, instructor workload, room/resource limits and conflict minimization as distinct model dimensions.

These are design inputs, not universal rules. Each jurisdiction's current legal and academic requirements must be verified independently.

## 9. Status vocabulary

`PROPOSED`, `DISCOVERED`, `SOURCE-VERIFIED`, `NORMALIZED`, `ANALYZED`, `INDEPENDENTLY-REVIEWED`, `APPROVED`, `PUBLISHED`, `STALE`, `CONFLICTED`, `UNAVAILABLE`.

A repository commit or successful software test does not equal academic approval or official university authorization.
