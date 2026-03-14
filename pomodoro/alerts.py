import subprocess

def send_notification(title: str, message: str):
    script = f'display notification "{message}" with title "{title}" sound name "Glass"'
    subprocess.run(["osascript", "-e", script])

def beep():
    print('\a', end='', flush=True)

def alert_session_end(session_type: str):
    if session_type == "Work":
        title = "Pomodoro Complete!"
        message = "Time for a break."
    elif session_type == "Short Break":
        title = "Break Over"
        message = "Back to work!"
    else:  # Long Break
        title = "Long Break Complete"
        message = "Ready for another Pomodoro cycle?"

    send_notification(title, message)
    beep()