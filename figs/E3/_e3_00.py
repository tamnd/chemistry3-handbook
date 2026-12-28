"""Shared by the figures of the front matter of E3: the short names of the chapters, the four ways through the book and the things of the
home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _e3 import FAT, FAT_LIGHT, FILL, FOOD, STRUT, hexagon, sign, zigzag
from _e3_02 import table
from _e3_04 import chain, fold, wave
from _e3_06 import enzyme
from _e3_plot import BACK, COMPUTED, FINE, FULL, GREY, INK, PROTEIN, SUGAR, WATER, card, figure, lines, page, tint, way, words
from _e3_plot import FILL as FILL_LAYER

CONTENT = Path(__file__).resolve().parents[2] / "content" / "E3-food-chemistry"
NAMES = {1: "water", 2: "sugars and starch", 3: "fats", 4: "proteins", 5: "browning", 6: "enzymes at work", 7: "oil and air", 8: "colour", 9: "flavour",
         10: "foams and gels", 11: "preserving", 12: "fermentation", 13: "additives", 14: "food and health"}
WAYS = [("the whole book", INK, tuple(range(1, 15))), ("the baker", SUGAR, (1, 2, 4, 5, 10, 12)), ("why it goes bad", COMPUTED, (1, 6, 7, 11, 12, 13)),
        ("what the news says", PROTEIN, (1, 5, 11, 13, 14))]
COLOUR = {n: WATER if n < 5 else SUGAR if n < 8 else PROTEIN if n < 11 else COMPUTED for n in range(1, 15)}


def materials():
    """{name: {chapter: [amounts]}} of the home labs, from the attribute `materials` of each lab block. A name in brackets is a second amount of water."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" not in line:
                continue
            for part in found[1].split(", "):
                name, _, amount = part.partition(" ")
                out.setdefault(name, {}).setdefault(int(path.parent.name[:2]), []).append(amount)
    return out


def chapter(c, x, y, n, r=0.27, color=None):
    """The number of a chapter in a filled circle."""
    ink = color or COLOUR[n]
    c.circle((x, y), r, color=ink, fill=ink, width=0.8)
    words(c, x, y, rf"\textbf{{{n}}}", color="white", size=FINE)


__all__ = ["BACK", "COLOUR", "COMPUTED", "FAT", "FAT_LIGHT", "FILL", "FILL_LAYER", "FINE", "FOOD", "FULL", "GREY", "INK", "NAMES", "PROTEIN", "STRUT", "SUGAR", "WATER", "WAYS", "card", "chain",
           "chapter", "enzyme", "figure", "fold", "hexagon", "lines", "materials", "page", "sign", "table", "tint", "wave", "way", "words", "zigzag"]
