"""Shared by the figures of the front and the back matter of M1: the chapters, what each one uses, the ways through the book, chains
that lie in a box without touching, and the plastics of the volume with the way in which each one is made."""

import math
import random
import re
from pathlib import Path

from _m1 import CAP, CRYSTAL, GREY, LOOSE, ONE, RADICAL, RIGHT, STRUT, THREE, TWO, WRONG, bead, chain, page, says, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "M1-polymer-chemistry"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("What a plastic is", (1, 2, 3)), ("Chains that join by steps", (4, 5, 6)), ("Chains that grow at one end", (7, 8, 9, 10, 11, 12)),
         ("From the chain to the thing", (13, 14))]
TITLES = {1: "The Bottle, the Bag and the Jacket", 2: "The Fight over Giant Molecules", 3: "Counting Chains", 4: "Joining by Steps", 5: "The Flory Distribution",
          6: "Networks and Gels", 7: "Joining by Chains", 8: "Heat and the Ceiling", 9: "Two Monomers at Once", 10: "Control", 11: "Metals that Knit",
          12: "Rings that Open", 13: "Hard, Soft and Stretchy", 14: "The Life of a Plastic"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():
    _index = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert _title == re.search(r"^title: (.*)$", _index, re.MULTILINE)[1].strip('"'), _title

# docs/plan/volumes/M1.md, Section 3.1: what a chapter uses, and the ways through the volume
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (3,), 8: (7,), 9: (7,), 10: (7,), 11: (3,), 12: (4, 8), 13: (1, 3, 11), 14: (8, 12, 13)}
PATHS = [("all", set(range(1, 15))), ("work", {1, 3, 4, 7, 13, 14}), ("soft", {1, 2, 3, 4, 5, 6, 10, 13})]
LENT = {"work": {2, 8, 11, 12}, "soft": {7, 11}}                  # what a way borrows from a chapter that it leaves out; the text says so
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)


def crowd(sizes, box, r=0.1, step=0.25, seed=1, far=2.35):
    """Chains of these lengths in the box (x0, y0, x1, y1), as lists of points. No bead touches a bead of another chain, and none of its own
    chain but its neighbours. The long ones are laid first. The same seed gives the same crowd."""
    dice = random.Random(seed)
    x0, y0, x1, y1 = box
    taken, out = [], []
    for n in sorted(sizes, reverse=True):
        for _ in range(20000):
            a = dice.uniform(0, 2 * math.pi)
            new = [(dice.uniform(x0, x1), dice.uniform(y0, y1))]
            tries = 0
            while len(new) < n and tries < 40 * n:
                tries += 1
                b = a + dice.uniform(-1.1, 1.1)
                q = (new[-1][0] + step * math.cos(b), new[-1][1] + step * math.sin(b))
                if x0 <= q[0] <= x1 and y0 <= q[1] <= y1 and all(math.dist(q, p) > far * r for p in taken + new[:-1]):
                    new.append(q)
                    a = b
                elif tries % 8 == 0:
                    a = dice.uniform(0, 2 * math.pi)
            if len(new) == n and all(math.dist(new[0], p) > far * r for p in taken):
                break
        else:
            raise ValueError(f"no room for a chain of {n}")
        taken += new
        out.append(new)
    return out


# name, the way: steps, radical, metal, ring; the chapter that makes it; what the solid piece has: crystals, glass, net; the figure says what the marks mean
PLASTICS = [("soft polyethylene", "radical", 7, "crystals"), ("stiff polyethylene", "metal", 11, "crystals"), ("polypropylene", "metal", 11, "crystals"),
            ("polystyrene", "radical", 7, "glass"), ("acrylic glass (PMMA)", "radical", 8, "glass"), ("PVC", "radical", 7, "glass"),
            ("PET", "steps", 4, "crystals"), ("nylon 6,6", "steps", 4, "crystals"), ("nylon 6", "ring", 12, "crystals"), ("polylactide (PLA)", "ring", 12, "crystals"),
            ("glue with two parts", "steps", 6, "net")]
WAYS = [("steps", "by", "steps", ONE), ("radical", "with", "radicals", RADICAL), ("metal", "at a", "metal", TWO), ("ring", "from", "rings", THREE)]

__all__ = ["CAP", "CONTENT", "CRYSTAL", "GREY", "LOOSE", "ONE", "PARTS", "PATHS", "PLASTICS", "RADICAL", "RIGHT", "STRUT", "THREE", "TITLES", "TWO", "USES", "W",
           "WAYS", "WRONG", "bead", "chain", "crowd", "page", "says", "tint"]
