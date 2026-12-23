"""P3, Chapter 13, fig:sqz-misconception-pressure-changes-k. The constant and the share at four pressures."""

from _p3_13 import AMMO, ATM, HOT, ROSE, page, rect, share, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
PS = (10, 50, 100, 300)
YS = [100 * share(HOT, p * ATM) for p in PS]
assert [round(y, 1) for y in YS] == [2.2, 9.4, 16.2, 32.0]


@figure("p3-13-misconception-pressure-changes-k", size=(FULL, 2.5), kind="graph",
        alt="Four columns for 10, 50, 100 and 300 atmospheres at 450 degrees Celsius. In the upper row the bars for K are "
            "equally high, 4.90 times ten to the minus five each time. In the lower row the bars for the share of ammonia "
            "grow: 2.2, 9.4, 16.2 and 32.0 percent.")
def misconception_pressure_changes_k(c):
    page(c, FULL, 2.5)
    for y0, title, colour in ((3.5, "$K$, in $10^{-5}$", ROSE), (0.95, "ammonia, percent", AMMO)):
        c.text((3.1, y0 + 0.7), title, pos="left", color=colour, gap=2)
        c.segment((3.4, y0), (13.0, y0), width=0.9)
    for k, (p, y) in enumerate(zip(PS, YS)):
        x = 4.5 + 2.4 * k
        rect(c, x - 0.5, 3.5, x + 0.5, 4.7, tint(ROSE, 0.5), ROSE)
        words(c, (x, 4.7), "4.90", pos="above", color=ROSE, gap=3)
        h = 0.054 * y
        rect(c, x - 0.5, 0.95, x + 0.5, 0.95 + h, tint(AMMO, 0.5), AMMO)
        words(c, (x, 0.95 + h), f"{y:.1f}", pos="above", color=AMMO, gap=3)
        words(c, (x, 0.45), f"{p} atm")
