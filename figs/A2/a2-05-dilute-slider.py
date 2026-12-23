"""A2, Chapter 5, fig:ifr-dilute-slider. An O-H without and with a neighbour, computed from a simple rule. The moving figure is interactive/dilute-slider.

The rule: the number of bound molecules grows with the square of the number of free ones. The free share f solves f + x f^2 = 1, with x = 100 for the liquid
that is not thinned and x = 100/n when it is n times thinner. Free: a band at 3640. Bound: a band at 3340, nine times as wide. Each O-H has the same height in both.
"""

from _a2_05 import FULL, WIDTH, Curve, math, np, page, text

from chb.figlib import figure

H = 3.3
ROWS = ((1, "not thinned"), (30, "30 times thinner"), (1000, "1000 times thinner"))


def free(n):
    """The share of the molecules without a neighbour when the alcohol is n times thinner."""
    x = 100 / n
    return (math.sqrt(1 + 4 * x) - 1) / (2 * x)


assert [round(free(n), 2) for n, _ in ROWS] == [0.1, 0.42, 0.92]


def light(n):
    v = np.linspace(3000, 3800, 900)
    f = free(n)
    return v, 10 ** -(f * np.exp(-(((v - 3640) / 18) ** 2)) + (1 - f) * np.exp(-(((v - 3340) / 156) ** 2)))


@figure("a2-05-dilute-slider", size=(FULL, H), kind="spectrum",
        alt="Three curves from 3800 to 3000. Not thinned: a wide deep valley at 3340 and a tiny one at 3640. Thirty times thinner: both are there. A thousand times thinner: a deep narrow valley at 3640, and the wide one is nearly gone.")
def dilute(c):
    page(c, FULL, H)
    for k, (n, words) in enumerate(ROWS):
        y = 5.85 - 2.32 * k
        last = {"ticks": (3800, 3600, 3400, 3200, 3000), "axis": "wavenumber in cm$^{-1}$"} if k == 2 else {}
        Curve(c, (4.0, WIDTH - 0.4, y, y + 2.15), light(n), 3800, 3000, scale=(0.1, 1.0), **last)
        text(c, 0.2, y + 1.3, words, pos="right", gap=0, size="small")
        text(c, 0.2, y + 0.75, f"{100 * free(n):.0f} \\% free", pos="right", gap=0)
