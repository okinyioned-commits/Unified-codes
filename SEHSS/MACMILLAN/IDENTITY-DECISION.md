# MACMILLAN — Official System Identity Decision

**Decision date:** 23 December 2026  
**Official system name:** MACMILLAN  
**Descriptive title:** Universal University Timetable and Unit Analysis System  
**Legacy technical identifier:** UUTUAS  
**Parent framework:** School of Education, Humanities and Social Sciences (SEHSS)  
**Repository:** `okinyioned-commits/Unified-codes`  
**Decision status:** Owner-designated name; implementation transition in progress

## 1. Decision

The system previously identified as UUTUAS is officially named **MACMILLAN**. The descriptive title remains **Universal University Timetable and Unit Analysis System** and describes the system's mandate; it is not an expansion of the word MACMILLAN.

UUTUAS is retained only as a legacy technical identifier for historical paths, earlier commits, branch names, test fixtures and provenance where changing those references immediately could break traceability.

## 2. Identity and mandate

MACMILLAN is a jurisdiction-aware, institution-independent research and decision-support system for collecting, interpreting, comparing and analysing university academic calendars, programme structures, course/unit catalogues, teaching schedules, examination timetables and workload models worldwide.

MACMILLAN is not an accreditor, registrar, university authority or replacement for institutional scheduling software. It must not certify programmes or publish official timetables without authorization from the relevant institution.

## 3. Transition rules

1. Use **MACMILLAN** in new user-facing documentation, reports, architecture diagrams and roadmap items.
2. Where needed for traceability, introduce the legacy identifier as: `UUTUAS (legacy identifier)`.
3. Preserve existing UUTUAS paths and commit history during this identity stage.
4. Do not rename the repository, delete legacy files or move implementation directories as part of this decision.
5. Before any later path migration, inventory inbound links, workflow references, tests, imports, documentation links and external references.
6. Update references in a controlled branch, run all relevant tests and CI, and record the before/after mapping.
7. Keep historical records immutable where practical; clarify their legacy naming rather than rewriting historical evidence.
8. Do not imply that a naming decision constitutes technical completion, independent review, institutional approval or operational acceptance.

## 4. Current implementation boundary

The existing prototype validates explicitly supplied timetable occurrences and detects selected room, cohort, instructor and capacity conflicts, plus unknown room references. It is not yet a scheduler, optimizer or global data platform. Source ingestion, recurrence expansion, jurisdiction-specific rule packs, broader constraints, security, deployment and independent acceptance remain separate work.

## 5. Acceptance gates for the identity transition

- [x] Official name decision recorded.
- [x] Legacy identifier and provenance policy defined.
- [ ] New documentation and roadmap consistently use MACMILLAN.
- [ ] Automated link/reference checks added where practical.
- [ ] CI passes on the final transition commit.
- [ ] Independent review of naming consistency and migration safety.
- [ ] Any later physical path migration separately approved and validated.

## 6. Authority

This document records the owner's naming decision. It does not transfer authority to MACMILLAN, authorize access to restricted institutional data, or grant permission to publish institutional timetables. Human and institutional approvals remain required for their respective decisions.
