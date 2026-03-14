import unittest
from pomodoro.config import PomodoroConfig
from pomodoro.sessions import SessionType, get_session_sequence, get_session_duration

class TestSessions(unittest.TestCase):
    def setUp(self):
        self.config = PomodoroConfig()

    def test_session_sequence_default(self):
        sequence = get_session_sequence(self.config)
        expected = [SessionType.WORK, SessionType.SHORT_BREAK, SessionType.WORK, SessionType.SHORT_BREAK,
                    SessionType.WORK, SessionType.SHORT_BREAK, SessionType.WORK, SessionType.LONG_BREAK]
        self.assertEqual(sequence, expected)

    def test_session_sequence_custom(self):
        config = PomodoroConfig(pomodoros_before_long_break=2)
        sequence = get_session_sequence(config)
        expected = [SessionType.WORK, SessionType.SHORT_BREAK, SessionType.WORK, SessionType.LONG_BREAK]
        self.assertEqual(sequence, expected)

    def test_get_session_duration_work(self):
        duration = get_session_duration(SessionType.WORK, self.config)
        self.assertEqual(duration, 25 * 60)

    def test_get_session_duration_short_break(self):
        duration = get_session_duration(SessionType.SHORT_BREAK, self.config)
        self.assertEqual(duration, 5 * 60)

    def test_get_session_duration_long_break(self):
        duration = get_session_duration(SessionType.LONG_BREAK, self.config)
        self.assertEqual(duration, 15 * 60)

if __name__ == '__main__':
    unittest.main()