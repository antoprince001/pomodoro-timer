import unittest
from unittest.mock import patch, call
import io
import sys
from pomodoro.alerts import send_notification, beep, alert_session_end

class TestAlerts(unittest.TestCase):
    @patch('subprocess.run')
    def test_send_notification(self, mock_subprocess):
        send_notification("Test Title", "Test Message")
        expected_script = 'display notification "Test Message" with title "Test Title" sound name "Glass"'
        mock_subprocess.assert_called_once_with(["osascript", "-e", expected_script])

    @patch('builtins.print')
    def test_beep(self, mock_print):
        beep()
        mock_print.assert_called_once_with('\a', end='', flush=True)

    @patch('pomodoro.alerts.send_notification')
    @patch('pomodoro.alerts.beep')
    def test_alert_session_end_work(self, mock_beep, mock_send):
        alert_session_end("Work")
        mock_send.assert_called_once_with("Pomodoro Complete!", "Time for a break.")
        mock_beep.assert_called_once()

    @patch('pomodoro.alerts.send_notification')
    @patch('pomodoro.alerts.beep')
    def test_alert_session_end_short_break(self, mock_beep, mock_send):
        alert_session_end("Short Break")
        mock_send.assert_called_once_with("Break Over", "Back to work!")
        mock_beep.assert_called_once()

    @patch('pomodoro.alerts.send_notification')
    @patch('pomodoro.alerts.beep')
    def test_alert_session_end_long_break(self, mock_beep, mock_send):
        alert_session_end("Long Break")
        mock_send.assert_called_once_with("Long Break Complete", "Ready for another Pomodoro cycle?")
        mock_beep.assert_called_once()

if __name__ == '__main__':
    unittest.main()