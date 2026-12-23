# UUTUAS Data Dictionary and Canonical Model

**Status:** Initial schema specification; subject to technical and jurisdictional review.

## 1. Entity model

| Entity | Required identity | Key attributes |
|---|---|---|
| Jurisdiction | jurisdiction_id | country/territory, regulator, qualification framework, language, timezone |
| Institution | institution_id | legal name, aliases, institution type, official domain, recognition status |
| Campus | campus_id | institution_id, campus name, location, timezone |
| AcademicYear | academic_year_id | institution_id, label, start/end dates, status |
| AcademicPeriod | period_id | academic_year_id, period type, dates, teaching weeks, exam weeks |
| Programme | programme_id | institution_id, award, level, discipline, duration, mode |
| ProgrammeVersion | programme_version_id | programme_id, effective dates, approval evidence |
| Unit | unit_id | source code, source title, owning department, level, credit value |
| UnitOffering | offering_id | unit_id, period_id, campus, cohort, section, enrolment cap |
| UnitRelationship | relationship_id | prerequisite, co-requisite, equivalent, elective, exclusion |
| LearningOutcome | outcome_id | unit/programme mapping, outcome text, level and assessment alignment |
| TimetableEvent | event_id | offering_id, event type, date pattern, start/end, venue, mode |
| PersonRole | role_id | pseudonymous/public staff identifier where lawful, role and availability |
| Assessment | assessment_id | unit/offering, type, weight, due/exam date, duration |
| WorkloadRecord | workload_id | activity type, hours, student/lecturer, period |
| SourceRecord | source_id | URL, issuing body, title, publication date, access date, file hash |
| EvidenceClaim | claim_id | claim, source_id, evidence excerpt/location, confidence, verifier |
| AnalysisRun | run_id | input versions, method, parameters, timestamp, result |
| ApprovalRecord | approval_id | authority, scope, decision, date, evidence and conditions |

## 2. Original and normalized fields

For every unit, preserve both:
- `source_course_code`, `source_course_title`, `source_credit_label`, `source_credit_value`, `source_term_label`;
- `normalized_course_code`, `normalized_title`, `normalized_credit_type`, `normalized_credit_value`, `normalized_period_type`.

Normalization must never overwrite original data. Every normalized value must identify the rule and version used.

## 3. Credit and workload model

Do not use a single global conversion factor. Store:
- credit system name and jurisdiction;
- credit value as published;
- notional learning hours, if explicitly stated or officially derivable;
- lecture/contact hours;
- tutorial/seminar hours;
- laboratory/practical/fieldwork hours;
- independent study hours;
- assessment hours;
- placement/industrial practice hours;
- calculation method and evidence.

If a source does not specify a value, store `unknown` rather than estimating it as fact. Derived estimates must be labelled as estimates and kept separate from official values.

## 4. Timetable event model

A timetable event should include:
- event identifier and linked unit offering;
- event category: lecture, tutorial, seminar, laboratory, fieldwork, studio, clinical/practicum, examination, consultation or other;
- recurrence rule or explicit dates;
- local start/end time and timezone;
- campus, building, room and capacity where public;
- delivery mode: in-person, online synchronous, online asynchronous, hybrid or intensive/block;
- cohort/section identifiers;
- instructor assignment only where publicly available and lawful;
- source record and validity dates.

Never infer that a course runs weekly merely because a single sample timetable displays one weekly session.

## 5. Provenance and confidence

Every extracted claim must store:
- exact source URL and source owner;
- document/page/table/row locator where available;
- publication or revision date;
- date accessed;
- academic year/period covered;
- extraction method (manual, structured feed, OCR, API or other);
- verification status;
- confidence rationale;
- reviewer and review date.

Suggested evidence grades:
- A: current official structured record or official signed/published document;
- B: official institutional page with clear scope and date;
- C: official but undated, archived or ambiguous material;
- D: secondary source, useful for discovery but not authoritative confirmation;
- U: unavailable/unverified.

Grades indicate evidence quality, not institutional quality.

## 6. Privacy and data minimization

Public timetable research should prioritize course, time, room, cohort and aggregate workload data. Do not collect student names, IDs, individual grades, disability information, personal contact details or private staff availability unless a lawful, approved use case exists. For analytics, use anonymized cohorts and aggregate counts.

## 7. Interoperability

Design import/export adapters for CSV, XLSX, JSON, ICS/iCalendar and accessible HTML/PDF. Preserve original source files and hashes. Any integration with SIS/LMS/HR systems requires explicit authorization, least-privilege credentials and a documented data-sharing agreement.
