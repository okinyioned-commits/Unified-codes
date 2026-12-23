import unittest

from uutuas_engine import InputError, analyze_timetable, workload_hours


BASE = {
    "rooms": [
        {"id": "R1", "capacity": 40, "campus_id": "C1"},
        {"id": "R2", "capacity": 20, "campus_id": "C1"},
    ],
    "events": [
        {
            "id": "E1", "offering_id": "O1",
            "start": "2026-09-01T09:00:00+03:00",
            "end": "2026-09-01T10:00:00+03:00",
            "room_id": "R1", "expected_enrolment": 30,
            "cohort_ids": ["Y1"], "instructor_ids": ["I1"],
        },
        {
            "id": "E2", "offering_id": "O2",
            "start": "2026-09-01T10:00:00+03:00",
            "end": "2026-09-01T11:00:00+03:00",
            "room_id": "R2", "expected_enrolment": 12,
            "cohort_ids": ["Y2"], "instructor_ids": ["I2"],
        },
    ],
}


class TimetableAnalyzerTests(unittest.TestCase):
    def test_non_overlapping_events_are_feasible(self):
        result = analyze_timetable(BASE)
        self.assertTrue(result["feasible_under_checked_constraints"])
        self.assertEqual(result["hard_violation_count"], 0)

    def test_room_double_booking_detected(self):
        data = {**BASE, "events": [BASE["events"][0], {
            **BASE["events"][1], "room_id": "R1",
            "start": "2026-09-01T09:30:00+03:00",
            "end": "2026-09-01T10:30:00+03:00",
        }]}
        self.assertIn("ROOM_DOUBLE_BOOKING", {v["code"] for v in analyze_timetable(data)["violations"]})

    def test_cohort_overlap_detected(self):
        data = {**BASE, "events": [BASE["events"][0], {
            **BASE["events"][1], "start": "2026-09-01T09:30:00+03:00",
            "end": "2026-09-01T10:30:00+03:00", "cohort_ids": ["Y1"],
        }]}
        self.assertIn("COHORT_OVERLAP", {v["code"] for v in analyze_timetable(data)["violations"]})

    def test_instructor_overlap_detected(self):
        data = {**BASE, "events": [BASE["events"][0], {
            **BASE["events"][1], "start": "2026-09-01T09:30:00+03:00",
            "end": "2026-09-01T10:30:00+03:00", "instructor_ids": ["I1"],
        }]}
        self.assertIn("INSTRUCTOR_OVERLAP", {v["code"] for v in analyze_timetable(data)["violations"]})

    def test_room_capacity_violation_detected(self):
        data = {**BASE, "events": [{**BASE["events"][0], "expected_enrolment": 45}]}
        self.assertIn("ROOM_CAPACITY", {v["code"] for v in analyze_timetable(data)["violations"]})

    def test_unknown_room_reported(self):
        data = {**BASE, "events": [{**BASE["events"][0], "room_id": "UNKNOWN"}]}
        self.assertIn("UNKNOWN_ROOM", {v["code"] for v in analyze_timetable(data)["violations"]})

    def test_naive_time_rejected(self):
        data = {**BASE, "events": [{**BASE["events"][0], "start": "2026-09-01T09:00:00"}]}
        with self.assertRaises(InputError):
            analyze_timetable(data)

    def test_invalid_interval_rejected(self):
        data = {**BASE, "events": [{**BASE["events"][0], "end": "2026-09-01T08:00:00+03:00"}]}
        with self.assertRaises(InputError):
            analyze_timetable(data)

    def test_online_event_does_not_require_room(self):
        data = {"rooms": [], "events": [{
            "id": "E1", "offering_id": "O1",
            "start": "2026-09-01T09:00:00+03:00",
            "end": "2026-09-01T10:00:00+03:00",
            "delivery_mode": "online_sync",
        }]}
        self.assertTrue(analyze_timetable(data)["feasible_under_checked_constraints"])

    def test_no_global_credit_conversion_is_assumed(self):
        self.assertIsNone(workload_hours(3, None))
        self.assertEqual(workload_hours(3, 25), 75)


if __name__ == "__main__":
    unittest.main()
