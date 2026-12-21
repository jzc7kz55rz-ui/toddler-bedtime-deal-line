"""Toddler bedtime negotiation, delivered as one stubborn line."""

from pathlib import Path

ENTRY = "One more story, then I'll sleep so fast you'll think bedtime was my idea — deal, or I tell Teddy you said no."
MAX_CHARS = 120


def checked_line():
    candidate = ENTRY.strip()
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise ValueError("toddler line escaped its character budget")
    return candidate


def destination():
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        return Path("entry.txt")
    return folder / "entry.txt"


def run():
    # Teddy has been notified; the deal is now binding.
    destination().write_text(checked_line(), encoding="utf-8")


if __name__ == "__main__":
    run()
