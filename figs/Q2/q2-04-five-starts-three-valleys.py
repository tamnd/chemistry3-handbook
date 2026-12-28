"""Q2, Chapter 4, fig:min-five-starts. Five walks that learn, and their ends in three valleys. The moving twin is interactive/five-starts-three-valleys."""
from _q2_04 import FULL, LEFT, MB, MIDDLE, RIGHT, STRUT, figure, land, np, page, track

STARTS = (((-1.0, 0.8), "A", LEFT), ((0, 1.5), "B", LEFT), ((-0.75, 0.55), "C", MIDDLE), ((0.5, 0.5), "D", RIGHT), ((1.0, 1.0), "E", RIGHT))
ENDS = {LEFT: (-0.5582, 1.4417), MIDDLE: (-0.0500, 0.4667), RIGHT: (0.6235, 0.0280)}


@figure("q2-04-five-starts-three-valleys", size=(FULL, 3.6), kind="graph",
        alt="The map of the test surface with five walks. The walks from A and B, drawn blue, end in the left valley. The walk from C, brown, ends in the middle valley, although C lies beside A. The walks from D and E, green, end in the right valley.")
def chart(c):
    page(c, FULL, 3.6)
    f = land(c, (-1.7, 1.3), (-0.4, 2.1), (1.1, 0.75, 13.2, 8.95), xticks=(-1.5, -1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1, 1.5, 2))
    for (at, name, color), n in zip(STARTS, (9, 7, 10, 15, 14), strict=True):
        path = MB.learned(*at)[0]
        assert len(path) - 1 == n and np.hypot(*np.subtract(path[-1], ENDS[color])) < 0.01
        track(c, f, path, color, width=1.7, r=1.7)
        c.text(f(*at) + (-0.28, 0.05), STRUT + name, gap=0, halo=True)
    for color, (at, words) in zip(ENDS, (((0.62, -0.42), "A, B"), ((0.45, 0.42), "C"), ((0.0, -0.45), "D, E")), strict=True):
        p = f(*ENDS[color])
        c.point(p, color=color, r=4.0)
        c.text(p + at, STRUT + words, color=color, gap=0, halo=True)
