"""O1, the front matter and the back matter. The names of the chapters, their parts, what each one uses, and the things that the
home labs need.

The amounts of the kit are read from the lab blocks of the chapters, so the figure of the kit and the labs agree."""

import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTENT = os.path.join(ROOT, "content", "O1-organic-chemistry-i")

PARTS = [("Seeing molecules", [1, 2, 3, 4]), ("Shape", [5, 6]), ("The first reactions", [7, 8, 9, 10, 11, 12, 13, 14])]
TITLES = {1: "Why Carbon", 2: "Drawing Without Fear", 3: "Where the Electrons Are", 4: "The Curved Arrow", 5: "Molecules That Turn",
          6: "Left and Right", 7: "The Energy Hill", 8: "SN2 and SN1", 9: "E2 and E1", 10: "Alkenes", 11: "Alkynes and Conjugation",
          12: "Radicals", 13: "Alcohols, Ethers and Epoxides", 14: "The Map of Volume One"}
USES = {2: [1], 3: [2], 4: [3], 5: [2], 6: [5], 7: [3], 8: [4, 6, 7], 9: [5, 7, 8], 10: [7, 9], 11: [10], 12: [7, 10, 11], 13: [8, 10],
        14: [8, 9, 10, 11, 12, 13]}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 15)) == sorted(TITLES)
assert all(u < n for n, before in USES.items() for u in before)


def materials() -> dict[str, dict[int, tuple[float, str]]]:
    """The materials of the home labs: {name: {chapter: (amount, unit)}}. What has no amount is left out."""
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
