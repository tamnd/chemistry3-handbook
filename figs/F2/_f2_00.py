"""F2, the front matter. The names of the chapters, their parts, and the things that the home labs need.

The amounts of the kit are read from the lab blocks of the chapters, so the figure of the kit and the labs agree."""

import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTENT = os.path.join(ROOT, "content", "F2-laboratory-practice-and-safety")

PARTS = [("Before you start", [1, 2, 3]), ("Amounts", [4, 5]), ("Techniques", [6, 7, 8, 9, 10, 11]), ("Habits", [12, 13, 14])]
TITLES = {1: "What Could Go Wrong", 2: "Reading the Label", 3: "Eyes, Hands and Air", 4: "Weighing and Volume", 5: "Making a Solution",
          6: "Heat, Cold and Stirring", 7: "Solids from Liquids", 8: "Liquids from Liquids", 9: "Following a Reaction", 10: "Is It Pure",
          11: "Keeping Air Out", 12: "The Notebook", 13: "Waste and Storage", 14: "When Something Happens"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 15)) == sorted(TITLES)


def materials() -> dict[str, dict[int, list[tuple[float, str]]]]:
    """The materials of the home labs: {name: {chapter: [(amount, unit) for each lab]}}. Water has no amount and is left out."""
    out: dict[str, dict[int, list[tuple[float, str]]]] = {}
    for path in sorted(glob.glob(os.path.join(CONTENT, "[0-9][0-9]-*", "*.md"))):
        chapter = int(os.path.basename(os.path.dirname(path))[:2])
        with open(path, encoding="utf-8") as f:
            heads = re.findall(r'^::: lab [^\n]*kind=home[^\n]*materials="([^"]*)"', f.read(), re.M)
        for part in ", ".join(heads).split(", "):
            words = part.split()
            if len(words) >= 3:
                out.setdefault(words[0], {}).setdefault(chapter, []).append((float(words[1]), words[2]))
    return out
