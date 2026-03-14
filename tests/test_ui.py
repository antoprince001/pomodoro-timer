import unittest
from unittest.mock import patch
from pomodoro.ui import color, divider, startup_banner, timer_display, session_summary
from pomodoro.config import PomodoroConfig

class TestUI(unittest.TestCase):
    def test_color(self):
        result = color("test", "\033[1;31m")
        self.assertEqual(result, "\033[1;31mtest\033[0m")

    def test_divider(self):
        result = divider()
        self.assertEqual(result, "\033[2;37m" + "━" * 45 + "\033[0m")

    @patch('builtins.print')
    @patch('pomodoro.ui.clear')
    def test_startup_banner(self, mock_clear, mock_print):
        startup_banner()
        calls = [
            unittest.mock.call("\033[2;37m" + "━" * 45 + "\033[0m"),
            unittest.mock.call("\033[1;31m  🍅  POMODORO TIMER\033[0m"),
            unittest.mock.call("\033[2;37m" + "━" * 45 + "\033[0m")
        ]
        mock_print.assert_has_calls(calls)

    @patch('sys.stdout.flush')
    @patch('sys.stdout.write')
    def test_timer_display_work(self, mock_write, mock_flush):
        timer_display("Work", 1, 4, "24:59", False)
        # Check that write was called with a string containing the expected visible pieces
        call_args = mock_write.call_args[0][0]
        self.assertIn("🍅", call_args)
        self.assertIn("Work", call_args)  # Note: color codes make exact match hard
        self.assertIn("1 of 4", call_args)
        self.assertIn("⏱  24:59", call_args)
        self.assertIn("[SPACE] Pause", call_args)

    @patch('sys.stdout.flush')
    @patch('sys.stdout.write')
    def test_timer_display_paused(self, mock_write, mock_flush):
        timer_display("Work", 1, 4, "PAUSED", True)
        call_args = mock_write.call_args[0][0]
        self.assertIn("⏸  PAUSED", call_args)
        self.assertIn("[SPACE] Resume", call_args)

    @patch('builtins.print')
    def test_session_summary(self, mock_print):
        session_summary(3, 75, 2)
        # Check multiple print calls
        calls = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Pomodoros completed" in call and "3" in call for call in calls))
        self.assertTrue(any("Total focus time" in call and "75 min" in call for call in calls))
        self.assertTrue(any("Breaks taken" in call and "2" in call for call in calls))

if __name__ == '__main__':
    unittest.main()