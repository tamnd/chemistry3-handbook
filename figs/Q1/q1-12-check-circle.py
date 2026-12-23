"""Q1, Chapter 12, fig:huc-check-circle. A pentagon on one corner in a circle of radius 2, with a scale for x."""

from _q1_12 import BACK, MARK, POTENTIAL, corners, np, page, ring, solve, sticks, tint

from chb.figlib import figure


@figure("q1-12-check-circle", size=(4.2, 2.75), kind="drawing",
        alt="A circle with a pentagon that stands on one corner. At the left a scale for x goes from 2 at the bottom to minus 2 at the top, with thin lines at each "
            "half. Two corners stand a little below the middle, and two near minus 1.6.")
def pentagon(c):
    page(c, 4.2, 2.75)
    at, s = (6.0, 3.45), 1.5
    c.circle(at, 2 * s, color=POTENTIAL, width=1.2, fill=tint(POTENTIAL, 0.94), layer=BACK)
    for k in range(-4, 5):
        y = at[1] - s * k / 2
        c.segment((2.0, y), (9.3, y), color="muted" if k == 0 else "light", width=0.8 if k % 2 == 0 else 0.5, layer=BACK)
        if k % 2 == 0:
            c.label((1.95, y), str(k // 2).replace("-", "{-}"), pos="left", gap=3, size="footnotesize", tick=True)
    c.arrow((2.0, at[1] + 2 * s + 0.1), (2.0, at[1] - 2 * s - 0.2))
    c.label((1.1, at[1]), "x", pos="left")
    c.label((9.35, at[1]), r"\alpha", pos="right", gap=2)
    p = corners(5, 2 * s, at)
    sticks(c, p, ring(5), width=1.8)
    for q in p:
        c.circle(q, 0.1, color=None, fill=POTENTIAL, layer=MARK)
    assert np.allclose(sorted((at[1] - q[1]) / s for q in p), sorted(solve(5, ring(5))[0]))
