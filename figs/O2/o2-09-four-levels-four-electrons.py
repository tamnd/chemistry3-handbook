"""O2, Chapter 9, fig:bnz-four-levels. A square on one corner, its levels, and four electrons, two of them single."""

from _o2_09 import CENTRE, OUT, WRONG, compass, filling, ladder, page, polygon_levels, words

from chb.figlib import FULL, figure

H = 2.35
MID, UNIT = 3.2, 1.15


@figure("o2-09-four-levels-four-electrons", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, a circle with a square that stands on one corner. Right of it the levels 2, two times 0, and minus 2. Two electrons are in the lowest level, and the two levels at the height of the "
            "centre have one electron each. A sum on the right: two times 2 and two times 0 make 4, the same as two separate double bonds.")
def four(c):
    page(c, FULL, H)
    x = polygon_levels(4)
    x = [0.0 if abs(v) < 1e-9 else v for v in x]
    c.path([(0.3, MID), (9.3, MID)], color="muted", width=0.9, dash="dotted")
    compass(c, 2.75, MID, 2 * UNIT, 4, CENTRE)
    for s in (-1, 1):
        c.path([(2.75, MID + s * 2 * UNIT), (6.4, MID + s * 2 * UNIT)], color=CENTRE, width=0.7, dash="dotted")
    ladder(c, 6.95, MID, x, filling(x, 4), UNIT, 0.95, 0.35, OUT, 0.62)
    for v in (2, 0, -2):
        words(c, 8.75, MID - UNIT * v + (0.28 if v == 0 else 0), f"${v}$", "muted")
    words(c, 8.35, MID + 0.78, "two single electrons", WRONG, "right")
    words(c, 9.6, 2.05, r"$2\times 2 + 2\times 0 = 4$", OUT, "right")
    words(c, 9.6, 1.4, "two double bonds:", "muted", "right")
    words(c, 9.6, 0.85, r"$2\times 2 = 4$", "ink", "right")
