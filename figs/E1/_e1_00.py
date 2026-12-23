"""Shared by the figures of the front matter of E1: the parts, the names of the chapters and the things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "E1-chemistry-of-everyday-things"

PARTS = [("the bathroom, seven in the morning", (1, 2, 3, 4)), ("the kitchen, noon", (5, 6, 7)), ("the cupboard under the sink, three o'clock", (8, 9)),
         ("the living room, evening", (10, 11, 12)), ("the label, at night", (13, 14))]
NAMES = {1: "soap", 2: "shampoo", 3: "teeth", 4: "sun", 5: "coffee, tea", 6: "pans", 7: "baking", 8: "laundry", 9: "limescale", 10: "paint, glue",
         11: "lamps", 12: "medicines", 13: "labels", 14: "one day"}
FLOOR = ("#0F6868", "#B45309", "#1D4ED8", "#86198F", "#BE123C")
COLOUR = {n: FLOOR[k] for k, (_, chapters) in enumerate(PARTS) for n in chapters}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(NAMES)


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and found:
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(int(path.parent.name[:2]))
    return out


__all__ = ["COLOUR", "FLOOR", "NAMES", "PARTS", "materials"]
