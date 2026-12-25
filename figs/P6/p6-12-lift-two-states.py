"""P6, Chapter 12, fig:ups-lift. The upper one of two levels is lifted at one stroke."""

from _p6_12 import ENERGY, FULL, GREY, MARK, SMALL, WAY, arrow, page, upper, words

from chb.figlib import figure


@figure("p6-12-lift-two-states", size=(FULL, 2.9), kind="drawing",
        alt="Two ladders. Before: 731 molecules on the level 0 and 269 on the level 1 kT, drawn as 19 and 7 dots. After: the lower "
        "level is where it was, the upper one stands at 2 kT with its 269 molecules. The work is 0 for the lower and 1 kT for "
        "each upper molecule.")
def f(c):
    page(c, FULL, 2.9)
    assert [round(1000 * v) for v in (1 - upper(1), upper(1))] == [731, 269]
    y0, k = 1.5, 2.1
    for x, top, s in ((1.5, 1, "before"), (6.4, 2, "after the stroke")):
        words(c, x + 1.5, 6.85, s)
        for e, n in ((0, 19), (top, 7)):
            y = y0 + k * e
            c.segment((x, y), (x + 3.0, y), width=2.0, color="ink" if e == 0 else ENERGY)
            for i in range(n):
                c.circle((x + 3.0 * (i + 0.5) / n, y + 0.11), 0.075, color=WAY, width=0.4, fill=WAY, layer=MARK)
            words(c, x - 0.2, y, f"{e} $kT$" if e else "0", pos="left", size=SMALL)
    c.segment((6.4, y0 + k), (9.4, y0 + k), color=GREY, width=0.8, dash="dashed")
    arrow(c, (9.0, y0 + k + 0.1), (9.0, y0 + 2 * k - 0.1), color=ENERGY, width=2.0)
    words(c, 9.7, y0 + 2 * k, "269 of 1000", pos="right")
    words(c, 9.7, y0 + 2 * k - 0.5, "work 1 $kT$ each", pos="right", color=ENERGY)
    words(c, 9.7, y0, "731 of 1000", pos="right")
    words(c, 9.7, y0 - 0.5, "work 0", pos="right", color=ENERGY)
