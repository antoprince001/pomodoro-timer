# Pomodoro Timer

A terminal-based Pomodoro timer written in Python 3.

## Installation

Install locally (editable):

```bash
pip install -e .
```

Install directly from GitHub (replace `<user>`/`<repo>`):

```bash
pip install git+https://github.com/<user>/<repo>.git
```

## Usage

```bash
pomodoro
```

Follow the prompts to configure your session durations, then enjoy focused work sessions with automatic breaks!

### Controls
- **Spacebar**: Pause/resume the current session
- **Ctrl+C**: Stop the timer and view session summary

## Testing

To run the test suite:

```bash
python -m unittest discover tests
```

This will run all unit tests for the core functionality.