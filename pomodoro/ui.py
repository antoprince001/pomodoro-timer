import os
from .config import PomodoroConfig

RESET = "\033[0m"
RED = "\033[1;31m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
CYAN = "\033[1;36m"
MAGENTA = "\033[1;35m"
DIM = "\033[2;37m"
BOLD = "\033[1;37m"

def color(text: str, code: str) -> str:
    return f"{code}{text}{RESET}"

def divider() -> str:
    return color("━" * 45, DIM)

def clear():
    os.system('clear')

def startup_banner():
    print(divider())
    print(color("  🍅  POMODORO TIMER", RED))
    print(divider())

def config_prompt(config: PomodoroConfig):
    print("Configure your Pomodoro session (press Enter for defaults):")
    print(f"  Work duration     {color(f'[ {config.work_minutes} min ]', DIM)} → ", end="")
    work = input().strip()
    print(f"  Short break       {color(f'[ {config.short_break_minutes} min ]', DIM)} → ", end="")
    short_break = input().strip()
    print(f"  Long break        {color(f'[ {config.long_break_minutes} min ]', DIM)} → ", end="")
    long_break = input().strip()
    print(f"  Pomodoros before long break {color(f'[ {config.pomodoros_before_long_break} ]', DIM)} → ", end="")
    pomodoros = input().strip()

    if work:
        config.work_minutes = int(work)
    if short_break:
        config.short_break_minutes = int(short_break)
    if long_break:
        config.long_break_minutes = int(long_break)
    if pomodoros:
        config.pomodoros_before_long_break = int(pomodoros)

def timer_display(session_type: str, session_num: int, total_sessions: int, time_str: str, paused: bool):
    if session_type == "Work":
        emoji = "🍅"
        label_color = RED
    elif session_type == "Short Break":
        emoji = "☕"
        label_color = GREEN
    else:  # Long Break
        emoji = "🌿"
        label_color = CYAN

    if paused:
        time_display = color("⏸  PAUSED", MAGENTA)
        action = "Resume"
    else:
        time_display = color(f"⏱  {time_str}", YELLOW)
        action = "Pause"

    if session_type == "Work":
        session_info = f"{session_num} of {total_sessions}"
    else:
        session_info = ""

    line = f"{emoji} {color(session_type, label_color)} {session_info}  |  {time_display}  |  [SPACE] {action}"
    # Pad to 80 chars to ensure proper overwriting
    line = line.ljust(80)
    print(f"\033[2K\r{line}", end="", flush=True)

def session_transition(message: str):
    clear()
    print(divider())
    print(color(f"  {message}", GREEN))
    print(divider())
    import time
    time.sleep(2)
    clear()

def session_summary(pomodoros_completed: int, total_focus_time: int, breaks_taken: int):
    print(divider())
    print(color("  Session Summary", BOLD))
    print(divider())
    print(f"  ✅  {color('Pomodoros completed', DIM)} : {color(str(pomodoros_completed), YELLOW)}")
    print(f"  ⏱   {color('Total focus time', DIM)}    : {color(f'{total_focus_time} min', YELLOW)}")
    print(f"  ☕  {color('Breaks taken', DIM)}        : {color(str(breaks_taken), YELLOW)}")
    print(divider())
    print(color("  Great work! 🎉", GREEN))
    print(divider())