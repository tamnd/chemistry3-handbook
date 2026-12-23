"""A1, Chapter 13, fig:ubg-summary. The six steps of a budget, and the way back to the second one."""

from _a1_13 import END, GLASS, IODINE, REPEATS, STRUT, W, page, tint
from chb.figlib import FULL, figure

H = 1.95
STEPS = ("walk", "number", "square", "add", "largest?", "decide")


@figure("a1-13-summary-one-page-budget", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Six boxes in a row with arrows: walk along the strip, give each bone a number, square, add under the root, look at the largest, decide. An arrow goes from the last box back to the second one, with the words: after each step the order is a new one.")
def steps(c):
    page(c, FULL, H)
    wide, gap = 1.86, 0.4
    xs = [0.15 + wide / 2 + k * (wide + gap) for k in range(6)]
    assert xs[-1] + wide / 2 < W
    y = 3.05
    for k, (x, t) in enumerate(zip(xs, STEPS, strict=True)):
        c.rounded_rect(x - wide / 2, y - 0.95, x + wide / 2, y + 0.95, 0.12, fill="white", color="#374151", width=1.1)
        c.text((x, y + 1.35), STRUT + t)
        if k < 5:
            c.arrow((x + wide / 2 + 0.04, y), (xs[k + 1] - wide / 2 - 0.04, y), width=1.2)

    def sq(x, y0, s, colour, on=True):
        c.polygon([(x, y0), (x + s, y0), (x + s, y0 + s), (x, y0 + s)], fill=tint(colour, 0.6 if on else 0.92), color=colour, width=0.9)

    for i in range(4):                                             # the strip
        a = xs[0] - 0.72 + 0.36 * i
        c.polygon([(a, y - 0.2), (a + 0.27, y - 0.2), (a + 0.36, y), (a + 0.27, y + 0.2), (a, y + 0.2), (a + 0.09, y)], fill=tint(REPEATS, 0.8), color=REPEATS, width=0.7)
    sizes = ((0.30, IODINE), (0.60, END), (0.10, GLASS), (0.40, REPEATS))
    for i, (u, colour) in enumerate(sizes):                        # a number for each, as a bar
        z = y + 0.6 - 0.4 * i
        c.segment((xs[1] - 0.6, z), (xs[1] - 0.6 + 2 * u, z), color=colour, width=4.0)
    for x, on in ((xs[2], (1, 1, 1, 1)), (xs[4], (0, 1, 0, 0))):   # the squares
        for (u, colour), at, lit in zip(sizes, ((-0.72, -0.68), (-0.16, -0.1), (-0.62, 0.1), (-0.05, -0.77)), on, strict=True):
            s = 1.25 * u if colour != END else 0.8
            s = 0.6 if colour == REPEATS else s
            sq(x + at[0], y + at[1], s, colour, bool(lit))
    c.text((xs[3], y), r"$\sqrt{\text{sum}}$")
    c.text((xs[5], y + 0.25), STRUT + "change")
    c.text((xs[5], y - 0.25), STRUT + "or stop")
    c.path([(xs[5], y - 1.0), (xs[5], 1.15), (xs[1], 1.15)], color=IODINE, width=1.5)
    c.arrow((xs[1], 1.15), (xs[1], y - 1.0), color=IODINE, width=1.5)
    c.text(((xs[1] + xs[5]) / 2, 0.65), STRUT + "after each better step the order is a new one", color="mutedtext")
