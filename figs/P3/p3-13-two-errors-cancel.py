"""P3, Chapter 13, fig:sqz-two-errors-cancel. Two shifts of the share at 100 and at 10 atmospheres."""

from _p3_13 import ATM, GOLD, HOT, ROSE, SHIFT, page, ph, rect, share, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
def shifts(p):
    real = 100 * share(HOT, p * ATM, True)
    return real - 100 * share(HOT, p * ATM, True, shift=SHIFT), 100 * share(HOT, p * ATM) - real


BIG, SMALL = shifts(100), shifts(10)
assert [round(v, 2) for v in BIG + SMALL] == [0.70, -0.68, 0.12, -0.01]


@figure("p3-13-two-errors-cancel", size=(FULL, 2.6), kind="graph",
        alt="Two pairs of arrows from a line at zero. At 100 atmospheres a heat that is 0.35 kilojoules too low lifts the "
            "share by 0.70 points, and the ideal gas law lowers it by 0.68. At 10 atmospheres the heat lifts by 0.12 and the "
            "gas law lowers by 0.01.")
def two_errors_cancel(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 10), (-0.9, 0.9), box=(1.9, 0.6, 13.0, 6.0))
    f.axes("", "\\text{shift}", "", "points", xticks=(), yticks=(-0.8, -0.4, 0, 0.4, 0.8), yticklabels=("−0.8", "−0.4", "0", "0.4", "0.8"))
    c.segment(f(0, 0), f(10, 0), width=1.0)
    for x, (up, down), t in ((2.2, BIG, "100 atm"), (7.3, SMALL, "10 atm")):
        words(c, f(x + 0.5, 0.88), t, color="mutedtext", pos="above", gap=0)
        for dx, v, colour, name in ((0, up, ROSE, ("heat of the table",)), (1.0, down, GOLD, ("ideal gas law",))):
            p, q = f(x + dx - 0.3, 0), f(x + dx + 0.3, v)
            rect(c, p[0], min(p[1], q[1]), q[0], max(p[1], q[1]), tint(colour, 0.5), colour)
            words(c, f(x + dx + 0.35, v / 2 if abs(v) > 0.3 else v + (0.12 if v > 0 else -0.14)), f"{'+' if v > 0 else '−'}{abs(v):.2f}", pos="right", color=colour, gap=2)
    words(c, f(4.15, 0.6), "heat of the table", pos="right", color=ROSE, gap=2)
    words(c, f(4.15, -0.6), "ideal gas law", pos="right", color=GOLD, gap=2)
