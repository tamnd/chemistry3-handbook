"""F1, Chapter 6, fig:var-mixed-order. The change of a change, first along the rows and first along the columns of a table."""

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, p

from chb.figlib import WIDE, figure, tint

AT = {(t, v): round(p(t, v), 3) for t in (290, 310) for v in (18, 22)}
ROW = {v: round(1000 * (AT[310, v] - AT[290, v])) for v in (18, 22)}           # mbar, 20 K more
COL = {t: round(1000 * (AT[t, 22] - AT[t, 18])) for t in (290, 310)}           # mbar, 4 L more
assert ROW == {18: 92, 22: 76} and COL == {290: -244, 310: -260}
assert ROW[22] - ROW[18] == COL[310] - COL[290] == -16


@figure("f1-06-mixed-order", size=(WIDE, 2.7), kind="drawing",
        alt="Four pressures at the corners of a square: 1.340 and 1.432 bar at 18 litres, 1.096 and 1.172 bar at 22 litres, on the left at "
            "290 and on the right at 310 kelvin. Along the upper edge the pressure gains 92 millibar, along the lower one 76. Down the "
            "left edge it changes by minus 244, down the right edge by minus 260. In the middle: 76 minus 92 is minus 16, and minus 260 "
            "minus minus 244 is minus 16 too.")
def mixed_order(c):
    x, y = {290: 0.0, 310: 7.6}, {18: 4.2, 22: 0.0}
    for (t, v), value in AT.items():
        c.polygon([(x[t] + a, y[v] + b) for a, b in ((-0.75, -0.32), (0.75, -0.32), (0.75, 0.32), (-0.75, 0.32))],
                  fill=tint(HOLD_P, 0.9), color=HOLD_P, width=0.9)
        c.text((x[t], y[v]), f"{value:.3f}", pos="center")
    for v in (18, 22):
        c.arrow((0.9, y[v]), (6.7, y[v]), color=HOLD_V, width=1.8)
        c.text((3.8, y[v]), f"+{ROW[v]}", pos="above" if v == 18 else "below", color=HOLD_V, gap=4)
        c.text((-1.75, y[v]), f"{v} L", pos="center", size="footnotesize")
    for t in (290, 310):
        c.arrow((x[t], 3.75), (x[t], 0.45), color=HOLD_T, width=1.8)
        c.text((x[t], 2.1), f"−{-COL[t]}", pos="left" if t == 290 else "right", color=HOLD_T, gap=4)
        c.text((x[t], 4.95), f"{t} K", pos="center", size="footnotesize")
    c.text((3.8, 2.55), "rows: 76 − 92 = −16", pos="center", color=HOLD_V)
    c.text((3.8, 1.65), "columns: −260 − (−244) = −16", pos="center", color=HOLD_T)
