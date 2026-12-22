"""P2, the front matter. The names of the chapters, their parts, and the things that the home labs need.

The amounts of the kit are read from the lab blocks of the chapters, so the figure of the kit and the labs agree. The things
that a lab block does not list, as the thermometer, stand in TOOLS with the chapters whose lab uses them."""

import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTENT = os.path.join(ROOT, "content", "P2-general-chemistry-reactions-and-energy")

PARTS = [("Counting", [1, 2]), ("Will it go, how far, how fast?", [3, 4, 5, 6, 7]), ("Protons and stones", [8, 9, 10]),
         ("Electrons", [11, 12]), ("All of it at once", [13])]
TITLES = {1: "What Does an Equation Promise?", 2: "A Kitchen of Solutions", 3: "Where Does the Heat Come From?",
          4: "Why Does Anything Happen?", 5: "How Far?", 6: "How Fast?", 7: "The Way Over the Hill",
          8: "Give a Proton, Take a Proton", 9: "The Mixture That Refuses to Change", 10: "When Does a Stone Dissolve?",
          11: "Who Takes the Electron?", 12: "Rust, Silver and Aluminium", 13: "One Glass of Sea Water"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 14)) == sorted(TITLES)

TOOLS = {"thermometer": [3, 4, 5, 6], "phone": [2, 5, 6, 8], "multimeter, wires with clips": [11]}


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
