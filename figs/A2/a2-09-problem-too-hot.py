"""A2, Chapter 9, fig:exh-too-hot. The two CH3 signals of N,N-dimethylformamide at 60 MHz for five measured rates."""

from _a2_09 import FULL, STRUT, figure, math, melted, page

RATES = ((80, 0.94), (103, 5.23), (111, 9.61), (119, 15.61), (128, 29.20))
APART = 7.0
assert abs(math.pi * APART / math.sqrt(2) - 15.6) < 0.1


@figure("a2-09-problem-too-hot", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Five small curves side by side for 80, 103, 111, 119 and 128 degrees. Two sharp lines at 80 degrees grow broad at 103, lean to each other at 111, are one flat hill at "
            "119 and one narrower hill at 128.")
def hot(c):
    page(c, FULL, 2.2)
    for k, (celsius, rate) in enumerate(RATES):
        x0 = 0.2 + 2.66 * k
        c.segment((x0, 1.2), (x0 + 2.4, 1.2), color="ink", width=0.6)
        melted(c, (x0, x0 + 2.4, 1.2, 4.0), APART, rate, 0.5, 10)
        for hz in (5, 0, -5):
            x = x0 + (10 - hz) / 20 * 2.4
            c.tick((x, 1.2), (0, 1), length=5)
            c.text((x, 0.88), STRUT + f"${hz}$", color="mutedtext")
        c.text((x0 + 1.2, 5.1), STRUT + f"{celsius} °C")
        c.text((x0 + 1.2, 4.6), STRUT + f"$k$ = {rate:.2f}", color="mutedtext")
    c.text((6.73, 0.3), STRUT + "distance from the middle in Hz")
