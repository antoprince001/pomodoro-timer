from enum import Enum

class SessionType(Enum):
    WORK = "Work"
    SHORT_BREAK = "Short Break"
    LONG_BREAK = "Long Break"

def get_session_sequence(config):
    sequence = []
    for i in range(config.pomodoros_before_long_break):
        sequence.append(SessionType.WORK)
        if i < config.pomodoros_before_long_break - 1:
            sequence.append(SessionType.SHORT_BREAK)
        else:
            sequence.append(SessionType.LONG_BREAK)
    return sequence

def get_session_duration(session_type: SessionType, config):
    if session_type == SessionType.WORK:
        return config.work_minutes * 60
    elif session_type == SessionType.SHORT_BREAK:
        return config.short_break_minutes * 60
    else:
        return config.long_break_minutes * 60