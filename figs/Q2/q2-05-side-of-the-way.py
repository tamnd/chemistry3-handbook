"""Q2, Chapter 5, fig:sad-beside. Two balls that start on the high pass, and the steepest way."""
from _q2_05 import FULL, HIGH, LEFT, LOW, MIDDLE, STRUT, down, figure, height, land, lines, np, num, page, roll


@figure("q2-05-side-of-the-way", size=(FULL, 3.6), kind="graph",
        alt="The map of the test surface with the thin black steepest way. A blue path starts to the left, leaves the line where it bends and swings from wall to wall of the left valley. An orange path starts to the right, runs through the middle valley and past the low pass into the right valley.")
def chart(c):
    page(c, FULL, 3.6)
    f = land(c, (-1.65, 1.2), (-0.35, 1.95), (1.2, 0.95, 11.7, 8.75), xticks=(-1.5, -1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1, 1.5), aside=0.75)
    ends = {}
    for side, color, n in ((1, LEFT, 2150), (-1, MIDDLE, 2000)):
        path = roll(HIGH, side)[:n]
        ends[side] = path
        p = [f(*q) for q in path[::6]]
        c.path(p, color=color, width=2.0)
        c.arrow(p[-6], p[-1], color=color, width=2.0)
        c.path([f(*q) for q in down(HIGH, side)], color="ink", width=1.3)
    way = np.array(down(HIGH, 1))
    far = max(float(np.min(np.hypot(*(way - q).T))) for q in ends[1])
    near = float(np.min(np.hypot(*(ends[-1] - np.array(LOW)).T)))
    assert num(far, 2) == "0.55" and near < 0.25 and ends[-1][-1][0] > 0.4 and num(height(*HIGH) - height(*LOW), 1) == "31.6", (far, near, ends[-1][-1])
    for q, w, d in ((HIGH, "start", (-0.35, -0.4)), (LOW, "low pass", (-0.45, -0.42))):
        c.point(f(*q), color="ink", r=3.0)
        c.text(f(*q) + d, STRUT + w, pos="center" if d[0] < 0 else "right", gap=0, halo=True)
    lines(c, 11.9, 7.8, "black:", "steepest", "way", pos="right")
    lines(c, 11.9, 6.2, "colour:", "the balls", pos="right")
