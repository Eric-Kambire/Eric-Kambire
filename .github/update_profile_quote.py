"""Rotate a short original note in the marked profile README section."""

import re
import sys
from datetime import date
from pathlib import Path

QUOTES = (
    "A good baseline gives every improvement something to stand on.",
    "Make the experiment easy to rerun before making it bigger.",
    "A clear error analysis is worth a dozen extra runs.",
    "Let the data challenge the question before it answers it.",
    "Good tools make the next experiment cheaper.",
    "A simple model can teach you where a complex model should look.",
    "Measure the failure cases you would least like to demo.",
    "The most useful result is often the one you can explain in one figure.",
    "Change one assumption at a time and write down what moved.",
    "Start with the decision the system needs to support.",
    "A model is only as useful as the question its evaluation answers.",
    "A short, reproducible example can make a difficult result easier to trust.",
    "Give uncertainty a place in the report.",
    "The best debugging question is often what changed.",
)

START = "<!-- daily-profile-quote:start -->"
END = "<!-- daily-profile-quote:end -->"

day = date.fromisoformat(sys.argv[1])
quote = QUOTES[day.toordinal() % len(QUOTES)]
readme = Path("README.md")
original = readme.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in original else "\n"
pattern = re.escape(START) + r".*?" + re.escape(END)

if original.count(START) != 1 or original.count(END) != 1 or not re.search(pattern, original, re.S):
    raise SystemExit("Expected one pair of daily quote markers in README.md.")

section = newline.join((START, f"> {quote}", "", f"*Automatically updated for {day.isoformat()}.*", END))
updated = re.sub(pattern, lambda _: section, original, count=1, flags=re.S)
if updated != original:
    readme.write_bytes(updated.encode("utf-8"))
