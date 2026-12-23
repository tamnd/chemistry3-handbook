"""O1, Chapter 5, fig:trn-prices-of-propane. The curve of ethane, and the curve that the prices foretell for propane."""

from _o1_05 import COLD, DEAR, HH, MH, PROPANE, circle, hidden_pairs, page, three_hills, turn_axes

from chb.figlib import WIDE, figure

COLOURS = "real"
H = 2.6
SUM = hidden_pairs(*PROPANE, 0)[1]
assert abs(SUM - (2 * HH + MH)) < 1e-9 and round(SUM, 2) == 14.25


@figure("o1-05-prices-of-propane", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Two curves of energy against the turn angle from 0 to 360 degrees. The curve of ethane has three hills of 12.5 "
            "kilojoules per mole. The curve that the prices foretell for propane has three hills of 14.3 at the same angles. A circle of "
            "propane shows one pair of CH3 behind H and two pairs of H behind H.")
def prices_of_propane(c):
    page(c, WIDE, H)
    f = turn_axes(c, (1.25, 1.35, 7.4, 5.0), 16, (0, 4, 8, 12, 16))
    f.curve(three_hills(3 * HH), color=COLD, width=1.3)
    f.curve(three_hills(SUM), color=DEAR, width=1.7)
    for y, name, col in ((6.05, "propane", DEAR), (5.55, "ethane", COLD)):
        c.segment((8.1, y), (8.7, y), color=col, width=1.6)
        c.text((8.85, y), name, pos="right", gap=0, color=col)
    circle(c, (9.15, 3.5), *PROPANE, 0, r=0.4, reach=0.9, back_color=DEAR)
    c.text((9.15, 1.75), r"$5.9 + 4.2 + 4.2$", color=DEAR)
