"""P1, the front matter. The names of the chapters, their parts, and the things that the home labs need.

The amounts of the kit are read from the lab blocks of the chapters, so the figure of the kit and the labs agree. The things
that a lab block does not list, as the meter of Chapter 2, stand in TOOLS with the chapters whose lab uses them."""

import glob
import math
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTENT = os.path.join(ROOT, "content", "P1-general-chemistry-the-structure-of-matter")

PARTS = [("Atoms, and how to count them", [1, 2, 3]), ("Inside the atom", [4, 5, 6, 7, 8]), ("Atoms together", [9, 10, 11, 12]),
         ("Many molecules", [13, 14])]
TITLES = {1: "Who Has Seen an Atom?", 2: "Counting by Weighing", 3: "Who Runs Out First?", 4: "What Is Inside?",
          5: "The Bar Code of Light", 6: "An Electron Is Not a Planet", 7: "Why Does the Table Have This Shape?",
          8: "Pull and Shield", 9: "Give, Share or Pool", 10: "Dots That Predict", 11: "Why Is Water Bent?",
          12: "The Magnet and the Liquid Oxygen", 13: "The Crowd in the Box", 14: "Sticky Molecules"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 15)) == sorted(TITLES)

RED, WATER_BLUE, GLASS = "#B3261E", "#5B8DB8", "#5A6470"


def materials() -> dict[str, dict[int, tuple[float, str]]]:
    """The materials of the home labs: {name: {chapter: (amount, unit)}}. Water has no amount and is left out."""
    out: dict[str, dict[int, tuple[float, str]]] = {}
    for path in sorted(glob.glob(os.path.join(CONTENT, "[0-9][0-9]-*", "*.md"))):
        chapter = int(os.path.basename(os.path.dirname(path))[:2])
        with open(path, encoding="utf-8") as f:
            heads = re.findall(r'^::: lab [^\n]*kind=home[^\n]*materials="([^"]*)"', f.read(), re.M)
        for part in ", ".join(heads).split(", "):
            words = part.split()
            if len(words) >= 3:
                have = out.setdefault(words[0], {}).get(chapter, (0.0, words[2]))[0]
                out[words[0]][chapter] = (have + float(words[1]), words[2])
    return out


def flame(c, x, y, scale=1.0):
    """A drop with its point up and a small one inside."""
    for k, colour in ((scale, "#E08A1E"), (0.5 * scale, "#F7D26A")):
        turn = [2 * math.pi * i / 60 for i in range(60)]
        c.path([(x + k * 0.62 * math.sin(t) * math.sin(t / 2) ** 1.6, y + k * (0.72 + 0.72 * math.cos(t))) for t in turn], closed=True,
               fill=colour, color=None)
