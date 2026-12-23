"""P4, Chapter 2, fig:fad-how-far-to-follow. The largest gap of the best curve of order one to the orders 2, 3/2 and 0."""

from _p4_02 import COLOUR, DASH, FULL, NAME, frame, np, page

from chb.figlib import figure

KS = np.linspace(0.1, 3.0, 5801)


def gap(n, part):
    """In percent of the start: the smallest largest distance, with the start fixed and k free (as in far.py of the plan)."""
    end = ((1 - part) ** (1 - n) - 1) / (n - 1)
    t = np.linspace(0, end, 160)
    y = np.maximum(1 + (n - 1) * t, 0) ** (1 / (1 - n))
    return 100 * float(np.min(np.max(np.abs(np.exp(-np.outer(KS, t)) - y), axis=1)))


PARTS = [0.05 * i for i in range(1, 17)]
GAPS = {n: [gap(n, p) for p in PARTS] for n in (2, 1.5, 0)}
assert [round(GAPS[n][PARTS.index(0.5)], 1) for n in (2, 1.5, 0)] == [2.9, 1.4, 2.6]


@figure("p4-02-how-far-to-follow", size=(FULL, 2.5), kind="graph",
        alt="The largest gap in percent against the part that has reacted, for a truth of order 2, 3/2 and 0. All three start flat near zero and then climb. "
            "A line across at 1 percent is crossed at about 32 percent by the orders 2 and 0 and at 43 percent by the order 3/2. At 80 percent the gaps are "
            "9.2, 4.6 and 8.0.")
def far(c):
    page(c, FULL, 2.5)
    f = frame(c, (0, 80), (0, 10), (1.05, 0.9, 10.6, 5.6))
    f.axes("\\text{has reacted}", "\\text{largest gap}", "\\%", "\\%", xticks=(0, 10, 20, 30, 40, 50, 60, 70, 80), yticks=(0, 1, 3, 6, 9), over=0.2)
    c.segment(f(0, 1), f(80, 1), color="muted", width=1.1, dash="dashed")
    c.text(f(2, 1), "the points jump", pos="above right", gap=2, color="muted")
    for n in (2, 1.5, 0):
        pts = [(0, 0)] + [(100 * p, g) for p, g in zip(PARTS, GAPS[n], strict=True) ]
        c.path([f(*p) for p in pts], color=COLOUR[n], width=1.6, dash=DASH[n])
    for n, x, y in ((2, 60, 6.4), (0, 75.5, 5.6), (1.5, 72, 2.2)):
        c.label(f(x, y), "\\text{order }" + NAME[n], pos="center", color=COLOUR[n])
