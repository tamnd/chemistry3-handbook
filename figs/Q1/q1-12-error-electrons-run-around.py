"""Q1, Chapter 12, fig:huc-error-run-around. The wrong picture of a track, and the lowest function of the ring."""

from _q1_12 import BACK, CARBON, FULL, KINETIC, MARK, SQUARE, TOTAL, atoms, cloud, corners, lines, math, np, page, ring, sticks, tint

from chb.figlib import figure


@figure("q1-12-error-electrons-run-around", size=(FULL, 2.4), kind="drawing",
        alt="Left, crossed out with a red line, a hexagon with a circular track inside and six dots with arrows that chase each other. Right, a hexagon with a violet band of one tone all around it and "
            "equal discs at the six atoms, without arrows.")
def run(c):
    page(c, FULL, 2.4)
    s = 1.55
    left, right = (3.4, 3.7), (10.1, 3.7)
    sticks(c, corners(6, s, left), ring(6), width=1.8)
    c.circle(left, 0.95, color="muted", width=0.9)
    for k in range(6):
        a = math.radians(60 * k)
        t = np.linspace(a, a + math.radians(38), 12)
        c.path(np.stack([left[0] + 0.95 * np.cos(t), left[1] + 0.95 * np.sin(t)], axis=1), color=TOTAL, width=1.3, arrow="->")
        c.circle((left[0] + 0.95 * math.cos(a), left[1] + 0.95 * math.sin(a)), 0.1, color=None, fill=TOTAL, layer=MARK)
    c.segment((left[0] - 1.9, left[1] - 1.75), (left[0] + 1.9, left[1] + 1.75), color=KINETIC, width=2.4, layer=MARK)
    _, f, _, _, q, p = cloud(6, ring(6), 6)
    assert np.allclose(f[:, 0] ** 2, 1 / 6) and np.allclose(q, 1) and np.allclose(list(p.values()), 2 / 3)
    c.circle(right, s + 0.42, color=SQUARE, width=0.9, fill=tint(SQUARE, 0.7), layer=BACK)
    c.circle(right, s - 0.5, color=SQUARE, width=0.9, fill="white", layer=BACK)
    pts = corners(6, s, right)
    sticks(c, pts, ring(6), width=1.8)
    atoms(c, pts, 0.13, CARBON)
    lines(c, left[0], 1.0, "a track: wrong", color=KINETIC)
    lines(c, right[0], 1.0, "a cloud: the same at each atom")
