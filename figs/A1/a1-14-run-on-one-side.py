"""A1, Chapter 14, fig:qua-run. A run of nine on one side: a chart at peace and one after a shift by one standard deviation. The numbers are invented."""

from _a1_14 import Chart, TITRANT, page, tint, words

from chb.figlib import FULL, figure

PEACE = (0.4, -1.1, 0.8, 0.2, -0.6, -1.5, 0.9, -0.3, 1.4, 0.1, -0.8, 0.6, -0.2, 1.2, -0.9, 0.5, -1.3, 0.3)
SHIFT = (-0.5, 0.7, -1.2, 0.3, 0.9, -0.8, 1.1, -0.4, -0.1, 1.5, 0.6, 1.9, 0.4, 1.2, 2.1, 0.8, 1.4, 0.3)


def longest(values):
    best = run = 0
    for a, b in zip((0, *values), values):
        run = run + 1 if a * b > 0 else 1
        best = max(best, run)
    return best


assert longest(PEACE) <= 3 and longest(SHIFT) == 9 and max(SHIFT) < 3


@figure("a1-14-run-on-one-side", size=(FULL, 2.05), aspect="auto", kind="graph",
        alt="Two charts of eighteen days. Left, the points go up and down and never more than two follow each other on one side. Right, the last nine points all lie above the middle, inside the limits, with a band "
            "around them.")
def run(c):
    page(c, FULL, 2.05)
    for k, values in enumerate((PEACE, SHIFT)):
        x = 0.1 + 6.75 * k
        g = Chart(c, (x, 0.75, x + 6.5, 4.5), 18)
        if k:
            c.rounded_rect(g.x(10) - 0.17, g.y(0) + 0.05, g.x(18) + 0.17, g.y(2.45), 0.15, fill=tint(TITRANT, 0.8), color=TITRANT, width=1.0)
        g.points(values, r=0.08)
        words(c, (x + 3.25, 4.85), ("at peace: such a row is rare", "after a shift: nine in a row")[k])
        words(c, (x + 3.25, 0.35), ("chance of nine in a row: 0.4 percent", "chance of nine in a row: 21 percent")[k], colour="mutedtext")
