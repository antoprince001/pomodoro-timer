# Pomodoro Timer — Project Spec

## Overview
A terminal-based Pomodoro timer written in Python 3. It runs in the macOS terminal, counts down work and break sessions, alerts the user via macOS notifications and a beep, and supports pause/resume during any session.

---

## Project Structure

```
pomodoro/
├── pomodoro/
│   ├── __init__.py
│   ├── main.py          # Entry point + CLI command
│   ├── timer.py         # Countdown logic, pause/resume
│   ├── sessions.py      # Session sequencing (work → break → long break)
│   ├── alerts.py        # macOS notification + beep
│   ├── ui.py            # All terminal color/styling helpers
│   └── config.py        # User config dataclass
├── pyproject.toml       # CLI entry point declaration
└── README.md
```

---

## CLI Setup

### `main.py` — shebang + entry point
```python
#!/usr/bin/env python3

def main():
    # config prompts → session loop → summary
    ...

if __name__ == "__main__":
    main()
```

### `pyproject.toml`
```toml
[project]
name = "pomodoro-timer"
version = "1.0.0"
requires-python = ">=3.8"

[project.scripts]
pomodoro = "pomodoro.main:main"

[build-system]
requires = ["setuptools"]
build-backend = "setuptools.backends.legacy:build"
```

### Install
```bash
pip install -e .
```

After install, the user can run the timer from anywhere with:
```bash
pomodoro
```

---

## User Flow

1. User runs `python main.py`
2. App prompts for custom durations (or accepts defaults by pressing Enter)
3. Timer starts with a clear terminal display
4. At end of each session, a macOS notification + beep fires and the next session begins
5. User can press `Space` to pause/resume at any time
6. After 4 Pomodoros, a long break is triggered automatically
7. At the end of the full cycle (or on `Ctrl+C`), a session summary is printed

---

## Configuration (`config.py`)

```python
@dataclass
class PomodoroConfig:
    work_minutes: int = 25
    short_break_minutes: int = 5
    long_break_minutes: int = 15
    pomodoros_before_long_break: int = 4
```

Prompt the user for each value at startup. If they press Enter, use the default.

---

## Session Sequencing (`sessions.py`)

Session order:
```
Work → Short Break → Work → Short Break → Work → Short Break → Work → Long Break
```
Repeat the full cycle until the user quits with `Ctrl+C`.

Session types:
```python
class SessionType(Enum):
    WORK = "Work"
    SHORT_BREAK = "Short Break"
    LONG_BREAK = "Long Break"
```

---

## Timer Display (`timer.py`)

- Use `\r` (carriage return) to update the countdown line in-place — do not scroll the terminal
- Display format:
  ```
  🍅 Work Session 1 of 4  |  ⏱  24:59  |  [SPACE] Pause
  ```
- When paused, replace the countdown with:
  ```
  🍅 Work Session 1 of 4  |  ⏸  PAUSED  |  [SPACE] Resume
  ```
- Use `sys.stdout.write` + `sys.stdout.flush` for in-place updates

### Pause / Resume
- Listen for `Space` keypress on a background thread using `readchar` or `tty`/`termios` (no Enter required)
- Use a `threading.Event` or a shared boolean flag `is_paused`
- When paused, the countdown loop blocks without decrementing
- Remaining time is preserved exactly when pausing

**Library to use for keypress detection (no pip needed):**
```python
import tty, termios, sys, threading

def listen_for_space(pause_flag):
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        while True:
            ch = sys.stdin.read(1)
            if ch == ' ':
                pause_flag['paused'] = not pause_flag['paused']
            elif ch == '\x03':  # Ctrl+C
                raise KeyboardInterrupt
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
```

---

## Alerts (`alerts.py`)

### macOS Notification
Use `osascript` via `subprocess` — no third-party library needed:
```python
import subprocess

def send_notification(title: str, message: str):
    script = f'display notification "{message}" with title "{title}" sound name "Glass"'
    subprocess.run(["osascript", "-e", script])
```

### Terminal Beep
```python
def beep():
    print('\a', end='', flush=True)
```

Call both together at the end of each session.

---

## Session Summary

Print on `Ctrl+C` or after a full cycle:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Session Summary
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ✅ Pomodoros completed : 3
  ⏱  Total focus time    : 75 min
  ☕ Breaks taken        : 2
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Good work! 🎉
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Track: pomodoros completed, total focus minutes, breaks taken.

---

## Colorful UI (`ui.py`)

Use **ANSI escape codes** only — no third-party libraries.

### Color Palette

| Element                  | Color                        | ANSI Code        |
|--------------------------|------------------------------|------------------|
| Work session label       | Bold Red                     | `\033[1;31m`     |
| Short break label        | Bold Green                   | `\033[1;32m`     |
| Long break label         | Bold Cyan                    | `\033[1;36m`     |
| Countdown timer          | Bold Yellow                  | `\033[1;33m`     |
| Paused state             | Bold Magenta                 | `\033[1;35m`     |
| Divider lines            | Dim White                    | `\033[2;37m`     |
| Summary stats            | Bold White                   | `\033[1;37m`     |
| Reset                    | —                            | `\033[0m`        |

### Helper functions in `ui.py`
```python
RESET   = "\033[0m"
RED     = "\033[1;31m"
GREEN   = "\033[1;32m"
YELLOW  = "\033[1;33m"
CYAN    = "\033[1;36m"
MAGENTA = "\033[1;35m"
DIM     = "\033[2;37m"
BOLD    = "\033[1;37m"

def color(text: str, code: str) -> str:
    return f"{code}{text}{RESET}"

def divider() -> str:
    return color("━" * 45, DIM)

def clear():
    os.system('clear')
```

### Startup Banner
Print once when the app launches:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  🍅  POMODORO TIMER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
"POMODORO TIMER" in Bold Red.

### Config Prompt Style
Each prompt should show the default value in dim/yellow:
```
  Work duration     [ 25 min ] → _
  Short break       [  5 min ] → _
  Long break        [ 15 min ] → _
```
Labels in Bold White, default values in Dim Yellow, `→` as a separator.

### Timer Display (in-place, single line)
Color the label based on session type:

- Work:        `🍅  Work  3 of 4  |  ⏱  18:42  |  [SPACE] Pause`
- Short Break: `☕  Short Break   |  ⏱  04:30  |  [SPACE] Pause`
- Long Break:  `🌿  Long Break   |  ⏱  14:00  |  [SPACE] Pause`
- Paused:      Replace `⏱  MM:SS` with `⏸  PAUSED` in Bold Magenta

Use `\r` to rewrite the line in place. Pad the line to a fixed width (60 chars) to avoid display artifacts when the line gets shorter.

### Session Transition Screen
Between sessions, briefly print a full-width colored banner before starting the next countdown:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ✅  Work session complete! Starting Short Break...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
Hold for 2 seconds, then clear and start the next timer.

### Summary Screen
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Session Summary
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ✅  Pomodoros completed :  3
  ⏱   Total focus time    :  75 min
  ☕  Breaks taken        :  2
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Great work! 🎉
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
Stat labels in Dim White, values in Bold Yellow, closing message in Bold Green.

---

## Dependencies

- **Python 3.8+**
- **No pip installs required** — uses only:
  - `time`, `sys`, `os`, `subprocess`, `threading`, `tty`, `termios`, `dataclasses`, `enum`
  - ANSI color codes (built into the terminal, no library needed)

---

## Implementation Notes

- Clear the terminal at the start with `os.system('clear')`
- Print session headers with a blank line between them for readability
- Restore terminal settings in a `finally` block if using raw mode for keypresses
- Handle `KeyboardInterrupt` gracefully — always print the summary before exiting
- Keep each file under ~60 lines; all logic separated by responsibility

---

## Out of Scope

- GUI or web interface
- Persistent history / log file
- Sound file playback (beyond system beep and osascript sound)
- Windows / Linux support
