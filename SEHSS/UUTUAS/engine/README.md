# UUTUAS Timetable Validation Engine — Prototype 0.1.0

This is the first executable deterministic prototype for validating explicitly supplied university timetable events. It is not a production scheduler, a global timetable database or an official university scheduling authority.

## Implemented

- Validate room and event input structure.
- Require timezone-aware ISO-8601 start/end times and compare intervals in UTC.
- Detect room double-bookings.
- Detect overlapping events for shared student cohorts.
- Detect overlapping events for shared instructors.
- Detect expected enrolment above a registered room capacity.
- Report unknown room references.
- Permit roomless online synchronous/asynchronous events.
- Keep credit/workload conversion jurisdiction-specific; no global conversion is assumed.
- Emit a deterministic JSON report and explicit limitations.

## Run

From this directory:

```bash
python -m unittest discover -s tests -v
python -m json.tool sample-timetable.synthetic.json
```

No external Python packages are required. The sample dataset is synthetic and is not an official university timetable.

## Input model

Each event is one scheduled occurrence with an offering identifier, timezone-aware start/end time, delivery mode, optional room and expected enrolment, cohort IDs and instructor IDs. Room capacities are stored separately. A timetable event is distinct from a unit catalogue record and a course offering.

## Not yet implemented

- Academic calendar and recurrence expansion.
- Campus travel-time and building-change constraints.
- Instructor availability and maximum-load rules.
- Room equipment, accessibility and specialist-space requirements.
- Examination timetable analysis.
- Validated cross-jurisdiction credit equivalency.
- Optimization and automatic schedule generation.
- University portal/API/SIS/LMS data ingestion.
- Authentication, multi-tenant storage, privacy/security review, deployment and operational acceptance.

Every additional rule must be configurable by institution and jurisdiction and verified against official evidence before being treated as a hard constraint.


## Current CI evidence

The implementation branch validation completed successfully on 23 December 2026. See [GitHub Actions run 51348326175](https://github.com/okinyioned-commits/Unified-codes/actions/runs/51348326175). The workflow runs the ten unit tests and validates the synthetic JSON. This run is software validation only, not independent academic review or institutional approval.
