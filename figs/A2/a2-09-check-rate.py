"""A2, Chapter 9, fig:exh-check-rate. One substance at four temperatures, in mixed order."""

from _a2_09 import FULL, STRUT, figure, math, melted, page

RATES = {"A": 35, "B": 1500, "C": 1, "D": math.pi * 40 / math.sqrt(2)}
assert round(RATES["D"]) == 89


@figure("a2-09-check-rate", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Four small spectra with the letters A to D. A has two broad hills that lean to each other. B has one narrow line in the middle. C has two sharp lines. "
            "D has one broad and flat hill.")
def check_rate(c):
    page(c, FULL, 1.9)
    for k, (name, rate) in enumerate(RATES.items()):
        x0 = 0.2 + 3.38 * k
        c.segment((x0, 1.2), (x0 + 2.95, 1.2), color="ink", width=0.6)
        melted(c, (x0, x0 + 2.95, 1.2, 4.2), 40, rate, 1.0, 50)
        for hz in (20, -20):
            x = x0 + (50 - hz) / 100 * 2.95
            c.tick((x, 1.2), (0, 1), length=5)
            c.text((x, 0.88), STRUT + f"${hz}$", color="mutedtext")
        c.text((x0 + 0.25, 4.3), STRUT + name, size="large")
    c.text((6.73, 0.3), STRUT + "distance from the middle in Hz")
