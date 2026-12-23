"""UUTUAS v0.1: deterministic, jurisdiction-aware timetable validation.

Analyzes explicitly supplied event records only. No network access, official
timetable publication, or automatic schedule optimization is performed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any


class InputError(ValueError):
    """Raised when the supplied timetable dataset is structurally invalid."""


@dataclass(frozen=True)
class Violation:
    code: str
    severity: str
    event_ids: tuple[str, ...]
    message: str

    def to_dict(self) -> dict[str, Any]:
        item = asdict(self)
        item["event_ids"] = list(self.event_ids)
        return item


def _utc_time(value: Any, field: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"{field} must be a non-empty ISO-8601 datetime string")
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise InputError(f"{field} is not a valid ISO-8601 datetime") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise InputError(f"{field} must include a UTC offset or timezone")
    return parsed.astimezone(timezone.utc)


def _required_text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"{field} must be a non-empty string")
    return value.strip()


def _text_list(value: Any, field: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
        raise InputError(f"{field} must be an array of non-empty strings")
    return tuple(dict.fromkeys(v.strip() for v in value))


def _overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
    return a["start"] < b["end"] and b["start"] < a["end"]


def analyze_timetable(dataset: dict[str, Any]) -> dict[str, Any]:
    """Return hard-constraint findings for a supplied rooms/events dataset.

    Each event is one scheduled occurrence; recurrence expansion is not done.
    ISO-8601 times must include a UTC offset, for example +03:00 or Z.
    """
    if not isinstance(dataset, dict):
        raise InputError("dataset must be an object")
    rooms_raw = dataset.get("rooms", [])
    events_raw = dataset.get("events", [])
    if not isinstance(rooms_raw, list) or not isinstance(events_raw, list):
        raise InputError("rooms and events must be arrays")

    rooms: dict[str, dict[str, Any]] = {}
    for index, raw in enumerate(rooms_raw):
        if not isinstance(raw, dict):
            raise InputError(f"rooms[{index}] must be an object")
        room_id = _required_text(raw.get("id"), f"rooms[{index}].id")
        if room_id in rooms:
            raise InputError(f"duplicate room id: {room_id}")
        capacity = raw.get("capacity")
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 0:
            raise InputError(f"rooms[{index}].capacity must be a non-negative integer")
        rooms[room_id] = {"id": room_id, "capacity": capacity, "campus_id": raw.get("campus_id")}

    events: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for index, raw in enumerate(events_raw):
        if not isinstance(raw, dict):
            raise InputError(f"events[{index}] must be an object")
        event_id = _required_text(raw.get("id"), f"events[{index}].id")
        if event_id in seen_ids:
            raise InputError(f"duplicate event id: {event_id}")
        seen_ids.add(event_id)
        start = _utc_time(raw.get("start"), f"events[{index}].start")
        end = _utc_time(raw.get("end"), f"events[{index}].end")
        if end <= start:
            raise InputError(f"events[{index}].end must be later than start")
        mode = raw.get("delivery_mode", "in_person")
        if mode not in {"in_person", "online_sync", "online_async", "hybrid", "intensive"}:
            raise InputError(f"events[{index}].delivery_mode is unsupported")
        room_id = raw.get("room_id")
        if room_id is not None:
            room_id = _required_text(room_id, f"events[{index}].room_id")
        if mode in {"in_person", "hybrid", "intensive"} and not room_id:
            raise InputError(f"events[{index}] requires a room for delivery_mode={mode}")
        enrolment = raw.get("expected_enrolment", 0)
        if not isinstance(enrolment, int) or isinstance(enrolment, bool) or enrolment < 0:
            raise InputError(f"events[{index}].expected_enrolment must be a non-negative integer")
        events.append({
            "id": event_id,
            "offering_id": _required_text(raw.get("offering_id"), f"events[{index}].offering_id"),
            "start": start,
            "end": end,
            "room_id": room_id,
            "delivery_mode": mode,
            "expected_enrolment": enrolment,
            "cohort_ids": _text_list(raw.get("cohort_ids", []), f"events[{index}].cohort_ids"),
            "instructor_ids": _text_list(raw.get("instructor_ids", []), f"events[{index}].instructor_ids"),
        })

    findings: list[Violation] = []
    for event in events:
        room_id = event["room_id"]
        if room_id:
            room = rooms.get(room_id)
            if room is None:
                findings.append(Violation(
                    "UNKNOWN_ROOM", "hard", (event["id"],),
                    f"Room {room_id} is not present in the supplied room register."
                ))
            elif event["expected_enrolment"] > room["capacity"]:
                findings.append(Violation(
                    "ROOM_CAPACITY", "hard", (event["id"],),
                    f"Expected enrolment {event['expected_enrolment']} exceeds room capacity {room['capacity']}."
                ))

    for index, first in enumerate(events):
        for second in events[index + 1:]:
            if not _overlap(first, second):
                continue
            if first["room_id"] and first["room_id"] == second["room_id"]:
                findings.append(Violation(
                    "ROOM_DOUBLE_BOOKING", "hard", (first["id"], second["id"]),
                    f"Both events are assigned to room {first['room_id']} at overlapping times."
                ))
            cohorts = sorted(set(first["cohort_ids"]) & set(second["cohort_ids"]))
            if cohorts:
                findings.append(Violation(
                    "COHORT_OVERLAP", "hard", (first["id"], second["id"]),
                    f"Cohort(s) {', '.join(cohorts)} have overlapping events."
                ))
            instructors = sorted(set(first["instructor_ids"]) & set(second["instructor_ids"]))
            if instructors:
                findings.append(Violation(
                    "INSTRUCTOR_OVERLAP", "hard", (first["id"], second["id"]),
                    f"Instructor(s) {', '.join(instructors)} have overlapping events."
                ))

    findings.sort(key=lambda item: (item.code, item.event_ids, item.message))
    return {
        "system": "UUTUAS",
        "engine_version": "0.1.0",
        "analysis_scope": "supplied_events_only",
        "event_count": len(events),
        "room_count": len(rooms),
        "hard_violation_count": len(findings),
        "feasible_under_checked_constraints": not findings,
        "violations": [item.to_dict() for item in findings],
        "limitations": [
            "Only supplied event intervals are analyzed; recurrence expansion is not implemented.",
            "Campus travel, staff availability, room equipment, accessibility and local institutional policies are not yet modeled.",
            "This is a validator, not a timetable optimizer or official scheduling authority.",
        ],
    }


def workload_hours(credit_value: float, notional_hours_per_credit: float | None) -> float | None:
    """Calculate hours only when a jurisdiction-specific conversion is supplied."""
    if credit_value < 0:
        raise InputError("credit_value must be non-negative")
    if notional_hours_per_credit is None:
        return None
    if notional_hours_per_credit < 0:
        raise InputError("notional_hours_per_credit must be non-negative")
    return credit_value * notional_hours_per_credit
