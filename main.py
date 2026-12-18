"""Fridge at Midnight entry: one sentence, at most 280 characters.

The joke: nobody opens a fridge at midnight for what they came for.
The little interior light acts like a stage spotlight and a rubber
stamp at once, so cold pizza eaten standing up feels pre-approved.
"""
from pathlib import Path

ERRAND = "I opened the fridge at midnight for water"
DETUR = "and left with cold pizza"
REASON = "because that little light makes every bad decision look pre-approved"

LINE = f"{ERRAND} {DETUR}, {REASON}."
LIMIT = 280


def check_midnight_line(text: str) -> str:
    """One sentence about the midnight fridge, inside the cap."""
    if len(text) > LIMIT:
        raise ValueError(f"line is {len(text)} chars, limit {LIMIT}")
    if "\n" in text.strip():
        raise ValueError("the fridge scene is a single sentence")
    if "midnight" not in text.lower() or "fridge" not in text.lower():
        raise ValueError("the scene must name the fridge at midnight")
    return text


def serve(text: str) -> Path:
    """Write the line to the judge folder, or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the midnight line")


if __name__ == "__main__":
    line = check_midnight_line(LINE)
    print(serve(line))
    print(line)
