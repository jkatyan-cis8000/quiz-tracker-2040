def parse_bool(value: str) -> bool:
    """Parse yes/no/true/false strings into boolean."""
    if isinstance(value, bool):
        return value
    return value.lower().strip() in ("yes", "true", "1", "y")


def parse_int(value: str) -> int:
    """Parse string into integer with validation."""
    return int(value.strip())


def parse_string(value: str) -> str:
    """Parse and strip strings."""
    return value.strip()
