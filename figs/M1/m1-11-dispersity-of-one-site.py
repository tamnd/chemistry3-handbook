"""M1, Chapter 11, fig:tac-dispersity. The dispersity of samples made at one kind of site and at the surface of solid catalysts, from three papers of 2019 and 2023, against the 2 of the law of Flory."""

from _m1_11 import ONE, OTHERS, TRIADS, TWO, WRONG, mark, page, words
from chb.figlib import FULL, figure


@figure("m1-11-dispersity-of-one-site", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A scale of dispersity from 1 to 17. Eight points of catalysts with one kind of site lie between 1.8 and 2.9 and three open ones between 4.4 and 4.9. The solid catalysts lie at 2.4, 5.3, 11.0, 11.4, 12.3 and 16.3. A dashed line stands at 2.")
def dispersity_of_one_site(c):
    page(c, FULL, 2.7)
    def at(v):
        return 4.6 + 0.52 * (v - 1)
    c.segment((at(1), 1.65), (at(17.2), 1.65), color="ink", width=0.9)
    for v in (1, 2, 5, 10, 15):
        c.segment((at(v), 1.65), (at(v), 1.52), color="ink", width=0.9)
        words(c, at(v), 1.2, str(v))
    words(c, at(9), 0.5, "dispersity Đ")
    c.segment((at(2), 1.65), (at(2), 5.9), color=WRONG, width=1.2, dash="dashed")
    words(c, at(2) + 0.1, 6.25, "one kind of site and chance: 2", colour=WRONG, pos="right")
    one = [r["dispersity"] for r in TRIADS if r["dispersity"] and not (r["family"] == "H" and r["filler"])] + [r["dispersity"] for r in OTHERS if r["catalyst"] == "one site"]
    held = [r["dispersity"] for r in TRIADS if r["dispersity"] and r["family"] == "H" and r["filler"]]
    solid = [r["dispersity"] for r in OTHERS if r["catalyst"] == "surface"]
    for y, group, kind, colour, title in ((5.0, one, "circle", ONE, "one kind of site"), (3.75, held, "open", ONE, "the same, on a filler"), (2.5, solid, "triangle", TWO, "solid catalysts")):
        words(c, 0.2, y, title, pos="right")
        for v in group:
            mark(c, (at(v), y), kind, colour)
