"""O3, Chapter 10, fig:may-check-place. A model partner with two runs."""

from _o3_10 import IN, dots, model, page, plot, spot, words

from chb.figlib import FULL, figure

H = 2.7
PTS = [(-5.53, 2.0), (-1.36, 5.0)]


@figure("o3-10-check-place-a-partner", size=(FULL, H), kind="graph",
        alt="Two points in a plot of lg k against E: 2.0 at E = -5.53 and 5.0 at E = -1.36.")
def two_points(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.4, 5.75), (-10, 2), (-2, 8), range(-10, 3, 2), range(-2, 9, 2))
    c.segment(spot(f, -10, 0), spot(f, 2, 0), color="mutedtext", width=0.7)
    dots(c, f, PTS, IN, 0.11)
    for x, y in PTS:
        p = spot(f, x, y)
        words(c, p[0] + 0.2, p[1] - 0.35, f"$E = {x}$, $\\lg k = {y}$", "ink", "right")
    model(c, 12.4, 5.4)
