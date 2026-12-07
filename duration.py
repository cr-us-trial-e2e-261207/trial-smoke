"""Format a whole number of minutes for display."""


def format_duration(minutes: int) -> str:
    if minutes < 0:
        raise ValueError("minutes must be nonnegative")
    hours, remainder = divmod(minutes, 60)
    return f"{hours}h {remainder:02d}m"
