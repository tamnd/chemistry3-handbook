"""F7, Chapter 14, fig:flx-summary. A shape, a time, and the group that belongs to both."""

from _f7_14 import BLUE, DARK, HEAD, ORANGE, TURN, five, formula, group, page, polar, square, tint, words

from chb.figlib import FULL, figure


@figure("f7-14-summary-fluxional", size=(FULL, 2.9), kind="drawing",
        alt="From left to right: a model of phosphorus pentafluoride, then two watches, and two boxes. A short look of ten to the minus 13 seconds leads to the group D3h with 12 moves and two kinds of atoms. A long look of ten to the minus 3 seconds leads to 240 exchanges, 20 forms and one kind of atom.")
def summary(c):
    page(c, FULL, 2.9)
    five(c, (24, 16, 0.98, (2.1, 4.0)), order=("F",) * 5, fills=(ORANGE, ORANGE, BLUE, BLUE, BLUE), r=0.28)
    c.label((2.1, 1.6), formula("PF5"), pos="center")
    c.text((2.1, 0.7), "which shape?", size="small", color="mutedtext")
    c.text((6.3, 0.7), "how long do you look?", size="small", color="mutedtext")
    c.text((11.0, 0.7), "which exchanges?", size="small", color="mutedtext")
    assert sum(k for k, _ in HEAD["D3h"]) == 12
    for y, part, e, top, low, soft in ((5.65, 14, -13, "", ("two kinds of atoms",), 0.9), (2.75, 300, -3, "240 exchanges", ("20 forms, one kind of atom",), 0.72)):
        c.circle((5.6, y), 0.72, fill="white", color=DARK, width=1.8)
        c.path([(5.6, y), *[polar(0.62, 90 - part * k / 30, (5.6, y)) for k in range(31)]], closed=True, color=None, fill=tint(TURN, 0.45))
        c.segment((5.6, y), polar(0.6, 90 - part, (5.6, y)), color=DARK, width=1.8)
        c.label((7.1, y), rf"10^{{{e}}}\ \mathrm{{s}}", pos="center", size="small")
        c.arrow((3.85, 4.0 + (0.5 if y > 4 else -0.5)), (4.7, y), width=1.4, color="mutedtext")
        c.arrow((7.85, y), (8.6, y), width=1.6)
        square(c, (8.8, y - 0.95), (13.25, y + 0.95), color=TURN, fill=tint(TURN, soft), width=1.2)
        if top:
            c.text((11.0, y + 0.35), top)
        else:
            c.label((10.0, y + 0.35), group("D3h"), pos="center")
            c.text((11.6, y + 0.35), "12 moves")
        words(c, (11.0, y - 0.4), low)
