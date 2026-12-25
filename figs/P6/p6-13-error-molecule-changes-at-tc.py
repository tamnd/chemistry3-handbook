"""P6, Chapter 13, fig:nei-error-molecule. The wrong and the right idea about the molecule at 31 degrees."""

from _p6_13 import (
    DARK,
    ENERGY,
    FACTOR,
    FULL,
    GREY,
    MARK,
    STORE,
    cos,
    page,
    places,
    radians,
    rect,
    sin,
    words,
)
from chb.figlib import elements, figure


@figure("p6-13-error-molecule-changes-at-tc", size=(FULL, 2.8), kind="drawing",
        alt="Left, crossed out: a straight molecule of carbon dioxide at 30 °C and a bent one at 32 °C. Right: the straight "
            "molecule is the same at both temperatures. At 30 °C the crowd has a dense lower part and a thin upper part, at 32 °C "
            "it is even.")
def f(c):
    page(c, FULL, 2.8)
    def molecule(x, y, bend=0.0, r=0.27, d=0.52, turn=0.0):
        for s in (-1, 1):
            w = radians(turn + (0 if s > 0 else 180) - s * bend)
            p = (x + d * cos(w), y + d * sin(w))
            elements.atom(c, p, "O", r=r, show="none")
        elements.atom(c, (x, y), "C", r=1.08 * r, show="none", layer=MARK)
    for x, s in ((3.2, "wrong"), (10.1, "right")):
        words(c, x, 6.75, s, color=ENERGY if s == "wrong" else FACTOR)
    c.segment((6.45, 0.2), (6.45, 6.9), color=GREY, width=0.5)
    for i, (x, s) in enumerate(((1.7, "30 °C"), (4.7, "32 °C"), (8.4, "30 °C"), (11.6, "32 °C"))):
        words(c, x, 0.45, s)
        if i < 2:
            molecule(x, 3.6, bend=0 if i == 0 else 28)
        else:
            molecule(x, 5.7)
            rect(c, x - 1.15, 1.0, x + 1.15, 4.75, color=STORE, width=1.6)
            spots = places(4, 34, x - 0.95, 1.2, x + 0.95, 2.75, 0.24) + places(6, 9, x - 0.95, 3.05, x + 0.95, 4.55, 0.4) if i == 2 else places(8, 43, x - 0.95, 1.2, x + 0.95, 4.55, 0.28)
            for p in spots:
                c.circle(p, 0.07, color=DARK, fill=DARK, width=0.2)
            if i == 2:
                c.segment((x - 1.15, 2.9), (x + 1.15, 2.9), width=1.0)
    c.segment((0.7, 2.2), (5.7, 5.0), color=ENERGY, width=2.0, layer=MARK)
    c.segment((0.7, 5.0), (5.7, 2.2), color=ENERGY, width=2.0, layer=MARK)
