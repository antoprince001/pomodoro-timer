import unittest
from pomodoro.config import PomodoroConfig

class TestPomodoroConfig(unittest.TestCase):
    def test_default_values(self):
        config = PomodoroConfig()
        self.assertEqual(config.work_minutes, 25)
        self.assertEqual(config.short_break_minutes, 5)
        self.assertEqual(config.long_break_minutes, 15)
        self.assertEqual(config.pomodoros_before_long_break, 4)

    def test_custom_values(self):
        config = PomodoroConfig(work_minutes=20, short_break_minutes=3, long_break_minutes=10, pomodoros_before_long_break=3)
        self.assertEqual(config.work_minutes, 20)
        self.assertEqual(config.short_break_minutes, 3)
        self.assertEqual(config.long_break_minutes, 10)
        self.assertEqual(config.pomodoros_before_long_break, 3)

if __name__ == '__main__':
    unittest.main()