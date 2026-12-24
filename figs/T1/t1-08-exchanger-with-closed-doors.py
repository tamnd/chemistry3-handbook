"""T1, Chapter 8, Section 4. The exchanger of Houston in 2008 as an account: heat goes in, and both ways out are closed. A box with
arrows and no more: no pressures, no times, no conditions."""

from _t1 import ENERGY, LINE, arrow, page, tint, words
from _t1_08 import GREY, MASS, METAL, rect, valve

from chb.figlib import FULL, figure

H = 2.55


@figure("t1-08-exchanger-with-closed-doors", size=(FULL, H), kind="apparatus",
        alt="A heat exchanger as a box. A stream of steam goes through a tube in it. Around the tube, in the shell, is liquid ammonia. Red wavy arrows go from the tube into the shell. Two ways lead out of the shell at the top, and each has a valve that is marked as closed. A dotted line goes round the shell. Beside it stand the questions: in, heat; out, nothing; so what is stored?")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 2.6, 8.3, 1.2, 3.6
    rect(c, x0, y0, x1, y1, width=1.4, fill=tint(MASS, 0.86))
    rect(c, x0, 2.0, x1, 2.6, width=1.1, fill=tint(ENERGY, 0.9))
    arrow(c, [(1.1, 2.3), (9.8, 2.3)], "mass", width=1.5)
    words(c, 1.55, 2.75, "steam")
    for x in (3.4, 7.5):
        arrow(c, [(x, 2.6), (x, 3.35)], "energy")
        arrow(c, [(x, 2.0), (x, 1.35)], "energy")
    words(c, 5.45, 3.08, "liquid ammonia in the shell")
    words(c, 5.45, 1.6, "the heat stays")
    for x, name in ((4.0, ["to the", "relief valve"]), (6.9, ["to the control", "of the pressure"])):
        c.path([(x, y1), (x, 5.35)], width=1.4)
        valve(c, x, 4.35, 0.3, stem=False)
        c.segment((x - 0.42, 4.35 - 0.28), (x + 0.42, 4.35 + 0.28), color=ENERGY, width=2.0, layer=6)
        words(c, x + 0.5, 4.35, "closed", pos="right", colour=ENERGY)
        words(c, x, 5.85, name)
    c.path([(x0 - 0.3, y0 - 0.35), (x1 + 0.3, y0 - 0.35), (x1 + 0.3, y1 + 0.28), (x0 - 0.3, y1 + 0.28)], closed=True, color=LINE, width=1.7, dash="dotted")
    words(c, 11.5, 4.7, "The second book")
    for k, (a, b) in enumerate((("in", "heat"), ("out", "nothing"), ("stored", "?"))):
        words(c, 11.2, 4.05 - 0.55 * k, a, pos="left", colour=GREY)
        words(c, 11.5, 4.05 - 0.55 * k, b, pos="right")
    assert METAL
