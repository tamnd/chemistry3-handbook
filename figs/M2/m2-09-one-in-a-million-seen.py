"""How far is the next empty place? Rows of sodium places, one dot for each step, for three shares."""

from _m2_vac import *

A0, STEP = 564.01, 564.01 / math.sqrt(2)               # edge of the cell and the step from sodium to sodium, in pm
ROWS = ((1e-2, "1 in 100"), (1e-4, "1 in 10,000"), (1e-6, "1 in a million"))


def steps(x):
    """The edge of a cube that holds one empty place, in steps from sodium to sodium."""
    return (A0**3 / (4 * x)) ** (1 / 3) / STEP


@figure("m2-09-one-in-a-million-seen", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three rows of dots to one scale, and each dot is one step from sodium to sodium. Between two empty places there are about 4 steps when 1 place in 100 is empty, 19 steps when it is 1 in 10,000, and 89 steps when it is 1 in a million.")
def rows(c):
    page(c, FULL, 1.95)
    for k, (x, t) in enumerate(ROWS):
        n, y, d = round(steps(x)), 4.05 - 1.35 * k, 0.108
        words(c, 0.2, y, t, "right")
        x0 = 3.15
        for j in range(n + 1):
            p = (x0 + d * j, y)
            if j in (0, n):
                c.circle(p, 0.13, fill="white", color=ROSE, width=1.5)
            else:
                c.circle(p, 0.036, fill=POS, color=None)
        words(c, x0 + d * n + 0.25 if k < 2 else x0 + d * n / 2, y if k < 2 else y - 0.42, f"{n} steps", "right" if k < 2 else "center", colour=INK2)
    note(c, 13.45, 0.2, "each small dot is one place for sodium")
