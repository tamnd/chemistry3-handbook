"""Shared by the figures of the front matter of E2: the short names of the chapters, the four ways through the book and the things of
the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _e2_02 import (
    AIR,
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    card,
    drop,
    figure,
    page,
    sign,
    tint,
    words,
)
from _e2_ideas import link, point

CONTENT = Path(__file__).resolve().parents[2] / "content" / "E2-environmental-chemistry"
NAMES = {1: "store and flow", 2: "will it move", 3: "the air", 4: "the ozone layer", 5: "smog", 6: "greenhouse gases", 7: "rain and rivers", 8: "oxygen",
         9: "clean water", 10: "metals", 11: "molecules that stay", 12: "waste and repair", 13: "a trace", 14: "a decision"}
WAYS = [("the whole book", INK, tuple(range(1, 15))), ("what is in my glass", WATER, (1, 2, 7, 9, 10, 13, 14)), ("the climate", STUFF, (1, 3, 4, 6, 14)),
        ("the air of my street", AIR, (1, 3, 5, 13, 14))]
COLOUR = {n: GREY if n < 3 or n > 12 else AIR if n < 7 else WATER if n < 10 else SOIL for n in range(1, 15)}


def materials():
    """{name: {chapter: amount in words}} of the home labs, from the attribute `materials` of each lab block. A lab without this attribute
    needs no substance; the lab of Chapter 3 has a phone that knows the pressure."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and not found:
                out.setdefault("phone", {})[int(path.parent.name[:2])] = "1 piece"
            if "kind=home" in line and found:
                for part in found[1].split(", "):
                    name, _, amount = part.partition(" ")
                    out.setdefault(name, {})[int(path.parent.name[:2])] = amount
    return out


def chapter(c, x, y, n, r=0.27, color=None):
    """The number of a chapter in a filled circle. Gives an end for `link`."""
    ink = color or COLOUR[n]
    c.circle((x, y), r, color=ink, fill=ink, width=0.8)
    words(c, x, y, rf"\textbf{{{n}}}", color="white", size=FINE)
    return point(x, y, 2 * r, 2 * r)


__all__ = ["AIR", "BACK", "COLOUR", "COMPUTED", "FILL", "FINE", "FULL", "GREY", "INK", "LIFE", "NAMES", "SOIL", "STUFF", "WATER", "WAYS", "card", "chapter",
           "drop", "figure", "link", "materials", "page", "point", "sign", "tint", "words"]
