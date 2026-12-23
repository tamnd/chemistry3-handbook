"""P3, Chapter 13, fig:sqz-budget-of-errors. What each doubt does to the share of ammonia."""

from _p3_13 import ATM, HOT, K, ROSE, SHIFT, SKY, page, rect, share, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
BASE = 100 * share(HOT, 100 * ATM, True)
HEAT = BASE - 100 * share(HOT, 100 * ATM, True, shift=SHIFT)
KAY = 100 * share(HOT, 100 * ATM, True, k=1.03 * K(HOT)) - BASE
PRESS = 100 * share(HOT, 101 * ATM, True) - BASE
WARMER = BASE - 100 * share(HOT + 0.5, 100 * ATM, True)
assert [round(v, 2) for v in (HEAT, KAY, PRESS, WARMER)] == [0.70, 0.18, 0.13, 0.07]


@figure("p3-13-budget-of-errors", size=(FULL, 2.6), kind="graph",
        alt="Four bars around the value 16.9 percent. The heat of formation, 0.35 kilojoules per mole: 0.70 points up and "
            "down. The constant of the measurement, 3 percent: 0.18. The pressure, one percent, a guess: 0.13. The "
            "temperature, half a degree: 0.07.")
def budget_of_errors(c):
    page(c, FULL, 2.6)
    rows = (("heat of formation, ±0.35 kJ/mol", HEAT, ROSE), ("experiment: constant, ±3 percent", KAY, SKY),
            ("experiment: pressure, ±1 percent (guess)", PRESS, SKY), ("experiment: temperature, ±0.5 °C", WARMER, SKY))
    mid, unit = 9.9, 3.3
    for k, (t, v, colour) in enumerate(rows):
        y = 5.6 - 1.05 * k
        rect(c, mid - unit * v, y - 0.3, mid + unit * v, y + 0.3, tint(colour, 0.5), colour)
        words(c, (0.2, y), t, pos="right", gap=0)
        words(c, (mid + unit * v, y), f"±{v:.2f}", pos="right", color=colour, gap=4)
    c.segment((mid, 1.5), (mid, 6.2), width=1.0)
    c.segment((mid - 1.05 * unit, 1.5), (mid + 0.95 * unit, 1.5), width=0.9)
    for v in (-1, -0.5, 0, 0.5):
        c.segment((mid + unit * v, 1.4), (mid + unit * v, 1.6), width=0.9)
        words(c, (mid + unit * v, 1.4), f"{BASE + v:.1f}", pos="below", gap=2)
    words(c, (mid, 0.45), "percent of ammonia", color="mutedtext")
