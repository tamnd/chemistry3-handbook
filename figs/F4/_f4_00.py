"""F4, the front matter. The names of the chapters, their parts, and the things that the home labs need.

The amounts of the kit are read from the lab blocks of the chapters, so the figure of the kit and the labs agree. The things
that a lab block does not list, as paper and scissors, stand in THINGS with the chapters whose lab uses them."""

import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTENT = os.path.join(ROOT, "content", "F4-the-language-of-chemistry-names-formulas-and-structures")

PARTS = [("Signs and salts", [1, 2, 3, 4]), ("Drawings", [5, 6, 7]), ("Names of carbon compounds", [8, 9, 10, 11]),
         ("Names for machines and for people", [12, 13])]
TITLES = {1: "Why Names Fail", 2: "Symbols and Formulas", 3: "Ions and Salts", 4: "Complexes", 5: "Skeletons", 6: "Drawing in Depth",
          7: "Arrows", 8: "Chains and Branches", 9: "Groups", 10: "Rings and Trivial Names", 11: "Left and Right",
          12: "Lines for Computers", 13: "Names in the World"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 14)) == sorted(TITLES)

# The clay and the toothpicks of the model labs, one run of each. Chapter by chapter: (grams of clay, toothpicks).
MODELS = {4: (200, 40), 6: (40, 5), 8: (150, 26), 11: (100, 8)}


def materials() -> dict[str, dict[int, tuple[float, str]]]:
    """The materials of the home labs: {name: {chapter: (amount, unit)}}. Water has no amount and is left out."""
    out: dict[str, dict[int, tuple[float, str]]] = {}
    for path in sorted(glob.glob(os.path.join(CONTENT, "[0-9][0-9]-*", "*.md"))):
        chapter = int(os.path.basename(os.path.dirname(path))[:2])
        with open(path, encoding="utf-8") as f:
            heads = re.findall(r'^::: lab [^\n]*kind=(?:home|activity)[^\n]*materials="([^"]*)"', f.read(), re.M)
        for part in ", ".join(heads).split(", "):
            words = part.split()
            if len(words) >= 3:
                have = out.setdefault(words[0], {}).get(chapter, (0.0, words[2]))[0]
                out[words[0]][chapter] = (have + float(words[1]), words[2])
    return out


def check_models() -> None:
    """The table MODELS and the lab blocks that stand in the chapters say the same."""
    stuff = materials()
    for k, name in enumerate(("clay", "toothpicks")):
        for chapter, (amount, _) in stuff.get(name, {}).items():
            assert MODELS[chapter][k] == amount, (name, chapter, amount)
