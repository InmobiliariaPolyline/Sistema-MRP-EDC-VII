"""Aviso de inactividad por la pausa del plan gratuito de Supabase."""
import unittest
from datetime import datetime, timezone

import pandas as pd

from utils import activity

NOW = datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc)


class ActivityTests(unittest.TestCase):
    def test_last_activity_is_the_newest_entry(self):
        audit = pd.DataFrame({"created_at": ["2026-10-20T10:00:00+00:00", "2026-10-22 15:30:00", None]})
        self.assertEqual(activity.last_activity(audit), datetime(2026, 10, 22, 15, 30, tzinfo=timezone.utc))
        self.assertIsNone(activity.last_activity(pd.DataFrame({"created_at": []})))
        self.assertIsNone(activity.last_activity(None))

    def test_idle_days(self):
        self.assertEqual(activity.idle_days(datetime(2026, 11, 28, 11, 0, tzinfo=timezone.utc), NOW), 4)
        self.assertEqual(activity.idle_days(NOW), 0)
        self.assertIsNone(activity.idle_days(None))

    def test_notice_only_from_day_four(self):
        self.assertIsNone(activity.pause_notice(None))
        self.assertIsNone(activity.pause_notice(3))
        warn = activity.pause_notice(4)
        self.assertIn("Hace 4 días", warn)
        self.assertIn("Resume project", warn)
        self.assertIn("no es un error del sistema", warn)

    def test_notice_after_a_week_says_it_may_already_be_paused(self):
        self.assertIn("puede haberse pausado", activity.pause_notice(9))
        self.assertNotIn("puede haberse pausado", activity.pause_notice(5))


if __name__ == "__main__":
    unittest.main()
