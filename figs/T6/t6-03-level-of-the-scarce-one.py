"""T6, Chapter 3, fig:sel-level-of-the-scarce-one. The level of D over the time when all is given at once and when it is given over 20 minutes (the still picture of a moving one)."""

from _t6 import B, FILL, RIGHT, WRONG, page, plot, rect, says, tint, words
from _t6_03 import COAL, same, slowly

from chb.figlib import FULL, figure


@figure("t6-03-level-of-the-scarce-one", size=(FULL, 3.1), kind="graph",
        alt="The level of D over 26 minutes. Poured in at once, it starts at 1 and falls to nearly 0 within five minutes. Fed over "
            "20 minutes, it stays between 0.02 and 0.04 and drops to 0 when the feed ends. Two bars at the right show the share of "
            "D that becomes B, 0.53 at once and 0.93 over 20 minutes.")
def views(c):
    page(c, FULL, 3.1)
    once, over = slowly(0, 26), slowly(20, 26)
    at = plot(c, (1.6, 1.2, 9.2, 6.6), (0, 26), (0, 1), (0, 5, 10, 15, 20, 25), (0, 0.2, 0.4, 0.6, 0.8, 1), "time, min", "level of D, mol/L")
    c.path([at(r[0], r[2]) for r in once[::10]], color=WRONG, width=2.4)
    c.path([at(r[0], r[2]) for r in over[::10]], color=RIGHT, width=2.4)
    peak = max(r[2] for r in over)
    same(peak, 0.04, 2)
    words(c, *at(2.8, 0.6), "all at once", pos="right", colour=WRONG)
    words(c, *at(8.5, 0.12), "over 20 minutes: at most 0.04", pos="right", colour=RIGHT)
    for x, v, ink, name in ((10.6, once[-1][3], WRONG, ["at", "once"]), (12.3, over[-1][3], RIGHT, ["20", "min"])):
        y0, hh = 2.0, 3.9
        rect(c, x - 0.5, y0, x + 0.5, y0 + hh * v, colour=B, width=1.2, fill=tint(B, 0.5), layer=FILL)
        rect(c, x - 0.5, y0 + hh * v, x + 0.5, y0 + hh, colour=COAL, width=1.2, fill=tint(COAL, 0.45), layer=FILL)
        words(c, x, y0 + hh * v / 2, f"{v:.2f}", colour="ink")
        words(c, x, 1.35, name, colour=ink)
    words(c, 11.45, 7.1, ["share of D", "that is B"], colour=B)
    says(c, 13.2, 0.3, "computed, an invented pair")
