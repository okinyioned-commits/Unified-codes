# UUTUAS Implementation Roadmap and Autonomous Work Queue

## 1. Delivery principle

Routine, low-risk research and engineering tasks should proceed from an approved backlog without requiring a new user command for each small step, when the required tools, access and data are available.

This is an autonomous workflow design, not a claim that ChatGPT can continue executing in the background between conversations. Background execution requires a separately configured and authorized scheduler, agent or institutional service. Until that exists, work resumes when the project is active in a conversation or connected execution environment.

## 2. Work queue

| ID | Workstream | First deliverable | Gate |
|---|---|---|---|
| W01 | Governance | scope, roles, approval matrix | user/academic review |
| W02 | Global coverage | jurisdiction and institution register | source verification |
| W03 | Data architecture | canonical schema and dictionary | technical review |
| W04 | Source discovery | official source directory and source log | provenance check |
| W05 | Kenya pilot | CUE + selected university calendar/unit/timetable profiles | local academic review |
| W06 | International pilot | regionally diverse institutional sample | comparative-method review |
| W07 | Unit analysis | unit profile and programme mapping engine | academic review |
| W08 | Workload analysis | credit/workload calculator with jurisdiction rules | validation |
| W09 | Timetable analysis | conflict and utilization analyzer | benchmark tests |
| W10 | Optimization | constraint-based draft timetable generator | institutional approval |
| W11 | Reporting | dashboards and reproducible reports | accessibility and QA |
| W12 | Security/privacy | data minimization, access controls, retention rules | security review |

## 3. Autonomous task policy

The system may proceed without additional approval for:
- public-source discovery and metadata capture;
- drafting documentation and schemas;
- non-destructive analysis of public or user-authorized data;
- creating draft reports labelled as drafts;
- tests using synthetic or openly licensed datasets;
- identifying gaps, conflicts and uncertainty;
- preparing proposed next tasks.

It must stop and request authorization before:
- accessing restricted systems or personal records;
- accepting terms, creating accounts or purchasing services;
- sending messages or contacting institutions;
- changing official university records or timetables;
- publishing claims of official status or accreditation;
- deleting, overwriting or migrating authoritative data;
- making policy choices not already approved by the user or institution.

## 4. Quality gates

Every workstream must pass:
1. Scope and source identification.
2. Evidence capture and provenance.
3. Data validation.
4. Reproducible analysis.
5. Independent review where academic or operational significance warrants it.
6. Explicit acceptance by the proper authority.
7. Versioned release and maintenance plan.

A green software test does not prove academic correctness. A successful GitHub commit does not prove a timetable is feasible or approved.

## 5. Milestones

### M0 — Framework
- [x] Mission and boundaries documented.
- [x] Core modules defined.
- [x] Global research protocol drafted.
- [x] Canonical data model drafted.
- [x] Autonomous work policy documented.

### M1 — Pilot specification
- [ ] Confirm pilot institution(s) and programme(s).
- [ ] Build jurisdiction rules register.
- [ ] Create evidence/source register.
- [ ] Define benchmark test cases.

### M2 — Data acquisition
- [ ] Collect official academic calendars.
- [ ] Collect programme and unit catalogues.
- [ ] Collect public teaching and examination timetables.
- [ ] Record missing and restricted data.

### M3 — Analysis prototype
- [ ] Unit and programme analysis.
- [ ] Credit/workload analysis.
- [ ] Calendar comparison.
- [x] First explicit-event conflict validator prototype: room, cohort, instructor and capacity checks; see engine/ and its passing test suite.\n- [ ] Extend timetable analysis to calendar recurrence, travel time, staff availability, equipment/accessibility and examination conflicts.

### M4 — Optimization prototype
- [ ] Define hard and soft constraints.
- [ ] Implement draft schedule generation.
- [ ] Test on synthetic and authorized real datasets.
- [ ] Report infeasibility and trade-offs.

### M5 — Validation and expansion
- [ ] Independent academic and technical review.
- [ ] Improve data quality and accessibility.
- [ ] Expand country and institution coverage.
- [ ] Publish versioned research outputs.

### M3 prototype evidence — 23 December 2026

- [x] Implemented a standard-library Python validator for explicitly supplied timetable occurrences.
- [x] Added ten deterministic unit tests; all passed locally.
- [x] Added GitHub Actions validation; run 51348326175 completed successfully.
- [x] Added a clearly labelled synthetic timetable dataset.
- [ ] Independent technical and scheduling review.
- [ ] Validate the model against dated, authorized real university timetables.
- [ ] Add recurrence/calendar expansion and institution-specific policy rules.
- [ ] Design and test optimization only after the hard-constraint model is reviewed.

## 6. User collaboration

User contributions can include:
- institution names and priority countries;
- official timetable PDFs, spreadsheets, screenshots or links;
- programme handbooks and course catalogues;
- clarification of local terminology and institutional practices;
- corrections and prioritization decisions;
- approval or rejection of proposed models.

User-supplied material must be labelled as user-provided until independently verified against an authoritative source.

## 7. Immediate next tasks

1. Preserve the SEHSS subject inventory as a pilot unit-analysis dataset, but do not treat provisional course codes as verified.
2. Establish Kenya as the initial jurisdictional pilot because the current SEHSS work and first source review are Kenya-oriented; confirm each institution's official rules individually.
3. Create a first institution coverage register from official regulator and university sources.
4. Select a small, diverse pilot sample before scaling global research.
5. Build the first unit and timetable analysis templates and test them on public, dated source material.
