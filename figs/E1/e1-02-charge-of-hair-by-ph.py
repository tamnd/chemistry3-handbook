"""E1, Chapter 2, fig:hai-charge-ph. The pH where a hair changes its sign, with the usual pH of three kinds of products."""

from _e1 import MINUS, PLAIN, PLUS, page
from _e1_02 import HAIR, STRUT, rows, tint

from chb.figlib import FILL, FULL, figure

X0, S = 1.5, 1.27                                       # the place of pH 2 and one step of pH


@figure("e1-02-charge-of-hair-by-ph", size=(FULL, 2.6), kind="graph",
        alt="A scale of pH from 2 to 11. Above it four dots with the zero point of hair: 3.31 for bare hair, 3.42, 3.47 and 3.70 after three conditioners. Left of them "
            "the hair is plus, right of them minus. Below it three bars: conditioners from 3.5 to 5.5, shampoos from 4 to 8, and soap from 9 to 10.")
def charge_by_ph(c):
    page(c, FULL, 2.6)
    points = {r["conditioner"]: float(r["zero_point_pH"]) for r in rows("data/E1/hair-combing/extract/zero-points.csv")}
    assert [points[k] for k in "0231"] == [3.31, 3.42, 3.47, 3.70]
    at = lambda p: X0 + S * (p - 2)
    c.rounded_rect(at(2), 2.75, at(3.31), 6.2, 0.02, color=None, fill=tint(PLUS, 0.86), layer=FILL)
    c.rounded_rect(at(3.31), 2.75, at(11), 6.2, 0.02, color=None, fill=tint(MINUS, 0.88), layer=FILL)
    c.text((at(2.62), 5.85), STRUT + "hair plus", color=PLUS)
    c.text((at(8), 5.85), STRUT + "hair minus", color=MINUS)
    for y, key, words in ((5.2, "0", "bare hair"), (4.55, "2", "conditioner 2"), (3.9, "3", "conditioner 3"), (3.25, "1", "conditioner 1")):
        p = points[key]
        c.segment((at(p - 0.2), y), (at(p + 0.2), y), color=HAIR, width=1.2)
        for q in (p - 0.2, p + 0.2):
            c.segment((at(q), y - 0.09), (at(q), y + 0.09), color=HAIR, width=1.0)
        c.circle((at(p), y), 0.1, color="ink", width=0.6, fill=HAIR)
        c.text((at(4.1), y), STRUT + f"{words}: {p:.2f}", pos="right", gap=0)
    c.arrow((at(2), 2.75), (at(11.25), 2.75), color="ink", width=1.2)
    for p in range(2, 12):
        c.segment((at(p), 2.75), (at(p), 2.62), color="ink", width=0.9)
        c.text((at(p), 2.35), STRUT + str(p), color="mutedtext")
    c.text((at(11.35), 2.75), STRUT + "pH", pos="right", gap=0)
    for y, a, b, words, colour, place in ((1.75, 3.5, 5.5, "conditioners", "#C2410C", 5.7), (1.1, 4.0, 8.0, "shampoos", PLAIN, 8.2), (0.45, 9.0, 10.0, "soap", "#4B5563", 8.8)):
        c.rounded_rect(at(a), y - 0.17, at(b), y + 0.17, 0.1, color=colour, width=0.8, fill=tint(colour, 0.6))
        c.text((at(place), y), STRUT + words, pos="left" if words == "soap" else "right", gap=0, color=colour)
