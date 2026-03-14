import unittest
from pomodoro.timer import format_time

class TestTimer(unittest.TestCase):
    def test_format_time_full_minutes(self):
        self.assertEqual(format_time(150), "02:30")
        self.assertEqual(format_time(60), "01:00")
        self.assertEqual(format_time(0), "00:00")

    def test_format_time_with_seconds(self):
        self.assertEqual(format_time(125), "02:05")
        self.assertEqual(format_time(59), "00:59")

    def test_format_time_edge_cases(self):
        self.assertEqual(format_time(3599), "59:59")
        self.assertEqual(format_time(3600), "60:00")

if __name__ == '__main__':
    unittest.main()