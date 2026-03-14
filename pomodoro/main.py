#!/usr/bin/env python3

import time
import threading
from .config import PomodoroConfig
from .ui import startup_banner, config_prompt, clear, timer_display, session_transition, session_summary
from .sessions import get_session_sequence, get_session_duration, SessionType
from .timer import run_timer, listen_for_space
from .alerts import alert_session_end

def main():
    clear()
    startup_banner()

    config = PomodoroConfig()
    config_prompt(config)

    sequence = get_session_sequence(config)
    pomodoros_completed = 0
    total_focus_time = 0
    breaks_taken = 0
    work_session_in_cycle = 0
    stop_flag = {'stop': False}

    try:
        while not stop_flag['stop']:
            for session_type in sequence:
                if stop_flag['stop']:
                    break
                if session_type == SessionType.WORK:
                    work_session_in_cycle += 1
                    session_num = work_session_in_cycle
                    total_sessions = config.pomodoros_before_long_break
                else:
                    session_num = 0  # Not used for breaks
                    total_sessions = 0

                duration = get_session_duration(session_type, config)

                # Start pause listener thread
                pause_flag = {'paused': False}
                listener_thread = threading.Thread(target=listen_for_space, args=(pause_flag, stop_flag), daemon=True)
                listener_thread.start()

                # Display callback
                def display(time_str, paused):
                    timer_display(session_type.value, session_num, total_sessions, time_str, paused)

                # Run timer
                run_timer(duration, display, pause_flag)

                if stop_flag['stop']:
                    break

                # Session end
                alert_session_end(session_type.value)

                if session_type == SessionType.WORK:
                    pomodoros_completed += 1
                    total_focus_time += config.work_minutes
                    message = f"✅  {session_type.value} session complete! Starting {sequence[(sequence.index(session_type) + 1) % len(sequence)].value}..."
                else:
                    breaks_taken += 1
                    next_session = sequence[(sequence.index(session_type) + 1) % len(sequence)]
                    message = f"✅  {session_type.value} complete! Starting {next_session.value}..."

                session_transition(message)
            # Reset work session counter for next cycle
            work_session_in_cycle = 0

    except KeyboardInterrupt:
        pass  # Handle Ctrl+C gracefully
    finally:
        clear()
        session_summary(pomodoros_completed, total_focus_time, breaks_taken)

if __name__ == "__main__":
    main()