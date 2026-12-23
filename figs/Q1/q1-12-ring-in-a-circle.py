"""Q1, Chapter 12, fig:huc-ring-in-a-circle. The hexagon in the circle, and the levels at the height of its corners."""

from _q1_12 import BACK, FULL, MARK, POTENTIAL, corners, fill, levels, np, num, page, ring, solve, sticks, tint

from chb.figlib import figure


@figure("q1-12-ring-in-a-circle", size=(FULL, 2.9), kind="drawing",
        alt="Left, a circle with a hexagon that stands on one corner. From each corner a dashed line goes to the right to a level. The levels are alpha plus 2 beta "
            "once at the bottom, alpha plus beta twice, alpha minus beta twice and alpha minus 2 beta once at the top. Six electrons fill the lower three.")
def circle(c):
    page(c, FULL, 2.9)
    at, s = (3.6, 3.68), 1.55
    c.circle(at, 2 * s, color=POTENTIAL, width=1.2, fill=tint(POTENTIAL, 0.94), layer=BACK)
    p = corners(6, 2 * s, at)
    sticks(c, p, ring(6), width=1.8)
    c.point(at, r=1.6)
    x, _ = solve(6, ring(6))
    assert np.allclose(sorted((at[1] - q[1]) / s for q in p), sorted(x)) and fill(x, 6).sum() == 6
    c.segment(at, p[0], color="muted", width=0.8)
    c.label((at[0], at[1] - s), r"2|\beta|", pos="right", gap=3)
    for q in p:
        c.circle(q, 0.09, color=None, fill=POTENTIAL, layer=MARK)
    for v in (2, 1, -1, -2):
        a = max(q[0] for q in p if abs(at[1] - s * v - q[1]) < 1e-6)
        c.segment((a + 0.15, at[1] - s * v), (8.9, at[1] - s * v), color=POTENTIAL, width=0.7, dash="dashed", layer=BACK)
    c.segment((at[0] - 2 * s - 0.2, at[1]), (12.6, at[1]), color="muted", width=0.7, dash="dashed", layer=BACK)
    c.label((12.65, at[1]), r"\alpha", pos="right", gap=2)
    names = {2: r"\alpha + 2\beta", 1: r"\alpha + \beta", -1: r"\alpha - \beta", -2: r"\alpha - 2\beta"}
    levels(c, 10.0, at[1], s, x, 6, w=0.8, gap=0.25, h=0.52, names=lambda v: names[round(v)])
    assert num(1.0) == "1"
