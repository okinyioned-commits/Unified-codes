# UUTUAS Global Source Coverage Register

**Version:** 0.1.0  
**Status:** Implementation specification and empty intake template  
**Scope:** Source discovery and evidence coverage; not a claim of worldwide university coverage.

## Purpose

The register tracks which official or research sources have been identified, checked and reviewed for timetable and unit analysis. It is the evidence layer behind any later global comparison. A university is not counted as covered merely because its name or website is known.

## Required record model

The machine-readable record contract is in [source-record.schema.json](source-record.schema.json). The starter CSV is [source-coverage-register.csv](source-coverage-register.csv). Keep one row per source URL and source purpose; do not collapse a university's timetable, academic calendar and unit catalogue into one record when they are separate sources.

## Coverage states

| State | Meaning | What it does not mean |
|---|---|---|
| not_assessed | Identified but not checked | No evidence of usable data |
| link_only | URL located | Content not verified |
| metadata_verified | Owner, source type and version checked | Underlying timetable not reviewed |
| partial_content_reviewed | Some relevant fields reviewed | Full institutional coverage |
| full_scope_reviewed | Declared scope reviewed and limitations recorded | Independent approval or data completeness |
| blocked | Access restriction or technical barrier documented | Permission to bypass the barrier |
| not_found | Search completed within a recorded scope; source not located | Proof that no source exists |

## Source priority

1. Official university registrar, timetable, academic calendar, catalogue and programme pages.
2. Official national/regional regulator and qualification-framework publications.
3. Official institutional policy documents.
4. Peer-reviewed research for methods and contextual comparison, clearly distinguished from current institutional data.
5. Secondary directories only as discovery aids, never as sole proof of official status.

## Evidence and quality rules

- Record the source URL, owner, checked timestamp, publication/version year and evidence scope.
- Preserve archived, draft and current official sources as distinct statuses.
- Never infer a timetable, credit value, contact-hour conversion, instructor, room or unit code from a different institution.
- Treat credits, notional workload and contact hours as separate dimensions. Comparisons require an explicit jurisdiction and qualification-framework rule pack.
- Record inaccessible sources as blocked; do not bypass authentication, paywalls or access controls.
- Do not collect identifiable student or staff data in the research register.
- Record missing fields as missing; do not fill gaps with plausible values.
- A source review is not an institutional partnership, endorsement, accreditation or authorization to republish.

## Global coverage dimensions

Coverage should be reported separately by:
- jurisdiction and regulator/qualification framework;
- institution and institution type;
- academic calendar and academic year;
- unit catalogue and programme structure;
- timetable sections, meeting patterns, rooms and delivery modes;
- examination scheduling;
- data freshness, accessibility and review status.

Do not report a single global percentage until the denominator is defined using a reproducible recognized-institution inventory and its date/version.

## Intake workflow

1. Identify a jurisdiction and its recognized-university authority.
2. Establish a dated institution list from official sources.
3. Locate official institution sources for calendar, timetable and unit catalogue separately.
4. Create one source record per URL and purpose.
5. Verify ownership, current/archive status, academic year and fields visible.
6. Record coverage status and limitations.
7. Apply a jurisdiction-specific rule pack before comparing credits or workload.
8. Submit the source record for independent review before it is used in published comparative findings.

## Current implementation boundary

The initial UUTUAS prototype validates explicitly supplied timetable occurrences. This register does not yet ingest external sites, authenticate with institutional systems, normalize all qualification frameworks or establish global coverage. Those capabilities require separate implementations, source permissions, evidence and review.
