import time
import sys
import threading
import tty
import termios

def format_time(seconds: int) -> str:
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"

def listen_for_space(pause_flag, stop_flag):
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        while True:
            ch = sys.stdin.read(1)
            if ch == ' ':
                pause_flag['paused'] = not pause_flag['paused']
            elif ch == '\x03':  # Ctrl+C
                stop_flag['stop'] = True
                break
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)

def run_timer(duration_seconds: int, display_callback, pause_flag, stop_flag=None):
    remaining = duration_seconds
    while remaining > 0:
        if stop_flag and stop_flag.get('stop'):
            break
        if not pause_flag['paused']:
            display_callback(format_time(remaining), False)
            time.sleep(1)
            remaining -= 1
        else:
            display_callback("PAUSED", True)
            time.sleep(0.1)  # Shorter sleep when paused to respond quickly
    if not (stop_flag and stop_flag.get('stop')):
        display_callback(format_time(remaining), False)