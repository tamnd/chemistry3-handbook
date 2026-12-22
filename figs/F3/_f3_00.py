"""F3, the front matter. The names of the chapters, their parts, what each chapter uses, and the things that the home labs need.

The things are read from the lab blocks of the chapters. For a chapter whose home lab is not in the folder yet, PLANNED has
what its writer or the plan (docs/plan/volumes/F3.md, Section 7) says. The two kinds of scale stand in SCALES, because a lab
block names a scale only as a kit."""

import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTENT = os.path.join(ROOT, "content", "F3-measurement-and-statistics-for-chemists")

PARTS = [("One number", [1, 2, 3, 4]), ("How far to trust it", [5, 6, 7]), ("Decisions", [8, 9, 10, 11]),
         ("Numbers that everybody uses", [12, 13])]
TITLES = {1: "What Is a Measurement?", 2: "The Units of Chemistry", 3: "Scatter", 4: "Trueness and Precision", 5: "The Budget",
          6: "Combining", 7: "Reporting", 8: "Comparing Two Means", 9: "A Line through Points", 10: "Outliers",
          11: "Many Laboratories", 12: "Atomic Weights", 13: "The Constants"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 14)) == sorted(TITLES)

# Section 3 of the plan: what a chapter uses. Each chapter also uses the first one, and only a few lines say so.
USES = {2: [1], 3: [1], 4: [3], 5: [1, 3], 6: [5], 7: [6], 8: [3, 7], 9: [3], 10: [3], 11: [3, 8], 12: [6], 13: [11]}
PATHS = [("whole book", set(range(1, 14))), ("a report", {1, 3, 5, 6, 7, 9}), ("I read papers", {3, 7, 8, 9, 10, 11})]
LENT = {"I read papers": {1, 6}}         # two pages that the text of the front matter names for this path
for _name, _path in PATHS:
    for _ch in _path:
        assert set(USES.get(_ch, [])) - _path <= LENT.get(_name, set()), (_name, _ch)

PLANNED = {1: "water, syringe 1, coin 1, measuring-jug 1", 2: "water", 3: "water, syringe 1, measuring-jug 1", 4: "coin 10, water, syringe 1",
           5: "water, salt 50, measuring-jug 1", 6: "aluminium-foil 4, gloves 4", 7: "tea-bag 20", 8: "water, syringe 1, coin 1",
           9: "water, syringe 2", 10: "coin 20, magnet 1", 11: "water, salt 50, measuring-jug 1", 12: "coin 20, paper-bag 3",
           13: "clay 30, water, syringe 1"}
SCALES = {"kitchen": [1, 2, 4, 5, 11, 12], "pocket": [3, 6, 7, 8, 9, 10]}


def materials():
    """{name: {chapter: amount}} of the home labs. Water has the amount 0."""
    text = dict(PLANNED)
    for path in sorted(glob.glob(os.path.join(CONTENT, "[0-9][0-9]-*", "*.md"))):
        with open(path, encoding="utf-8") as f:
            for found in re.findall(r'^::: lab [^\n]*kind=home[^\n]*materials="([^"]*)"', f.read(), re.M):
                text[int(os.path.basename(os.path.dirname(path))[:2])] = found
    out = {}
    for chapter, words in text.items():
        for part in words.split(", "):
            name, amount = (part.split() + ["0"])[:2]
            out.setdefault(name, {})[chapter] = float(amount)
    return out
