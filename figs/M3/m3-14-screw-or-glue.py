"""M3, Chapter 14, fig:las-screw-or-glue. A lid on a box, once with a screw and a soft ring, once with a glue. Drawn, not to scale."""

from _m3_14 import (
    FULL,
    GREY,
    METAL,
    POLYMER,
    PULL,
    RIGHT,
    WRONG,
    card,
    figure,
    hook,
    page,
    rect,
    says,
    tint,
    words,
)
from _propmap import cross

GLUE = "#CA8A04"


@figure("m3-14-screw-or-glue", size=(FULL, 2.8), kind="drawing",
        alt="Two boxes cut through. Left the lid is held by two screws, and a soft ring keeps the water out; it can be opened again. Right the lid is held by glue on its whole border; the load is spread and it needs little room, and it does not open without harm.")
def joints(c):
    page(c, FULL, 2.8)
    for k, title in enumerate(("a screw", "a glue")):
        x = 0.15 + 6.65 * k
        card(c, x, 0.75, x + 6.5, 6.95, color=GREY)
        words(c, x + 3.25, 6.55, rf"\textbf{{{title}}}")
        lid = tint(PULL, 0.75)
        rect(c, x + 0.8, 5.0, x + 5.7, 5.35, colour=PULL, fill=lid)
        c.polygon([(x + 0.8, 4.85), (x + 1.7, 4.85), (x + 1.7, 3.55), (x + 4.8, 3.55), (x + 4.8, 4.85), (x + 5.7, 4.85), (x + 5.7, 3.1), (x + 0.8, 3.1)], color=METAL, width=1.1, fill=tint(METAL, 0.7))
        if k == 0:
            for s in (x + 1.12, x + 5.38):
                rect(c, s - 0.09, 3.9, s + 0.09, 5.35, colour=METAL, fill="white", width=1.0)
                for i in range(4):
                    c.segment((s - 0.13, 4.0 + 0.2 * i), (s + 0.13, 4.08 + 0.2 * i), color=METAL, width=0.9)
                rect(c, s - 0.25, 5.35, s + 0.25, 5.6, colour=METAL, fill=tint(METAL, 0.3), width=1.0)
            for s in (x + 1.52, x + 4.98):
                c.circle((s, 4.925), 0.11, color=POLYMER, width=1.0, fill=tint(POLYMER, 0.4))
            words(c, x + 3.25, 4.45, "soft ring", colour=POLYMER)
            c.path([(x + 2.4, 4.5), (x + 1.68, 4.85)], arrow="->", color=POLYMER, width=1.0)
        else:
            for a, b in ((0.8, 1.7), (4.8, 5.7)):
                rect(c, x + a, 4.85, x + b, 5.0, colour=GLUE, fill=tint(GLUE, 0.2), width=0.8)
            words(c, x + 3.25, 4.4, ["glue on the", "whole border"], colour=GLUE)
        rows = (("+", "opens and closes again"), ("+", "can be sorted at the end"), ("-", "needs a hole and room")) if k == 0 else (("+", "spreads the load"), ("+", "keeps water out, needs no head"), ("-", "does not open without harm"))
        for i, (sign, what) in enumerate(rows):
            y = 2.45 - 0.55 * i
            (hook if sign == "+" else cross)(c, x + 0.95, y)
            words(c, x + 1.35, y, what, pos="right", gap=0, colour=RIGHT if sign == "+" else WRONG)
    says(c, 13.2, 0.35, "drawn, not to scale")
