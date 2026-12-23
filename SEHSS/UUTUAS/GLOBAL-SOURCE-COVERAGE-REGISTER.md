# MACMILLAN Global Source Coverage Register

**Legacy path:** `SEHSS/UUTUAS/`  
**Version:** 0.1.0  
**Status:** Implementation specification and empty intake template  
**Scope:** Source discovery and evidence coverage; not a claim of worldwide university coverage.

## Purpose

This register tracks official or research sources identified, checked and reviewed for MACMILLAN timetable and unit analysis. A university is not counted as covered merely because its name or website is known.

The machine-readable record contract is [source-record.schema.json](source-record.schema.json). The starter CSV is [source-coverage-register.csv](source-coverage-register.csv). Keep one row per source URL and purpose; do not collapse separate timetable, calendar and unit-catalogue sources.

## Coverage states

| State | Meaning | Does not mean |
|---|---|---|
| not_assessed | Identified but not checked | Usable data exists |
| link_only | URL located | Content verified |
| metadata_verified | Owner, type and version checked | Timetable reviewed |
| partial_content_reviewed | Some relevant fields reviewed | Full institutional coverage |
| full_scope_reviewed | Declared scope reviewed and limitations recorded | Independent approval or completeness |
| blocked | Access restriction documented | Permission to bypass it |
| not_found | Search completed within recorded scope | Proof no source exists |

## Source priority

1. Official university registrar, timetable, calendar, catalogue and programme pages.
2. Official national/regional regulators and qualification-framework publications.
3. Official institutional policy documents.
4. Peer-reviewed research for methods and context, distinguished from current institutional data.
5. Secondary directories as discovery aids only, never sole proof of official status.

## Evidence and quality rules

- Record source URL, owner, checked timestamp, publication/version year and evidence scope.
- Preserve archived, draft and current official sources as distinct statuses.
- Never infer a timetable, credit value, contact-hour conversion, instructor, room or unit code from another institution.
- Treat credits, notional workload and contact hours separately; comparisons require explicit jurisdiction and qualification-framework rules.
- Record inaccessible sources as blocked; do not bypass authentication, paywalls or access controls.
- Do not collect identifiable student or staff data in the research register.
- Record missing fields as missing, not plausible substitutes.
- Source review is not partnership, endorsement, accreditation or authorization to republish.

## Coverage dimensions

Report coverage separately by jurisdiction/regulator, institution/type, academic calendar/year, unit catalogue/programme, timetable sections/patterns/rooms/delivery modes, examinations, freshness, accessibility and review status.

Do not report a global percentage until the denominator is a dated, reproducible recognized-institution inventory.

## Intake workflow

1. Identify a jurisdiction and recognized-university authority.
2. Establish a dated institution list from official sources.
3. Locate official calendar, timetable and unit-catalogue sources separately.
4. Create one source record per URL and purpose.
5. Verify ownership, current/archive status, academic year and visible fields.
6. Record coverage state and limitations.
7. Apply jurisdiction-specific rules before comparing credits/workload.
8. Submit source records for independent review before using them in published findings.

## Current implementation boundary

The MACMILLAN prototype validates explicitly supplied timetable occurrences. This register does not yet ingest external sites, authenticate with institutional systems, normalize all qualification frameworks or establish global coverage. Each capability requires separate implementation, permissions, evidence and review.
