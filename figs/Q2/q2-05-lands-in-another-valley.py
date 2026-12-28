"""Q2, Chapter 5, fig:sad-another. The profile that a student drew, and the one that the way down gives."""
from _q2_05 import FULL, HF, HIGH, LOW, MIDDLE, PASS, STRUT, down, figure, frame, height, lines, np, num, page


@figure("q2-05-lands-in-another-valley", size=(FULL, 3.3), kind="energy-profile",
        alt="Two profiles, one above the other. Above, a dashed grey line with a single hill from left to right and the words, left to right in one jump. Below, the computed line with two hills, and between them a third valley, marked middle, at −80.8.")
def chart(c):
    page(c, FULL, 3.3)
    left, right = down(HIGH, 1)[::-1] + down(HIGH, -1)[1:], down(LOW, 1)[::-1] + down(LOW, -1)[1:]
    y = np.array([height(*p) for p in left + right[1:]])
    x = np.linspace(0, 1, len(y))
    k = len(down(HIGH, 1)) - 1
    for y0, drawn in ((4.75, True), (0.45, False)):
        f = frame(c, (-0.02, 1.02), (-165, -25), (4.6, y0, 13.1, y0 + 3.1))
        if drawn:
            t = np.linspace(0, 1, 200)
            m = x[k]
            line = np.where(t < m, y[0] + (y[k] - y[0]) * np.sin(np.pi / 2 * t / m) ** 2, y[-1] + (y[k] - y[-1]) * np.cos(np.pi / 2 * (t - m) / (1 - m)) ** 2)
            c.path(f.pts(t, line), color=HF, width=2.2, dash="dashed")
        else:
            c.path(f.pts(x, y), color="ink", width=2.4)
            j = len(left) - 1
            c.point(f(x[j], y[j]), color=MIDDLE, r=3.2)
            c.text(f(x[j], y[j]) + (0, -0.38), STRUT + "middle, " + num(y[j], 1), gap=0, color=MIDDLE, halo=True)
            q = j + len(down(LOW, 1)) - 1
            assert num(y[q] - y[j], 1) == "8.5" and num(y[k] - y[0], 1) == "106.0"
            c.point(f(x[q], y[q]), color=PASS, r=3.0)
            c.text(f(x[q], y[q]) + (0.1, 0.38), STRUT + "low pass", gap=0, color=PASS, halo=True)
        c.point(f(x[k], y[k]), color=PASS, r=3.0)
        c.text(f(x[k], y[k]) + (0.2, 0.28), STRUT + ("the pass" if drawn else "high pass"), pos="right", gap=0, color=PASS, halo=True)
        for u, v, w in ((0, y[0], "left"), (1, y[-1], "right")):
            c.point(f(u, v), color="ink", r=3.0)
            c.text(f(u, v) + (-0.15 if u else 0.1, -0.38), STRUT + w, pos="center", gap=0, halo=True)
    lines(c, 0.3, 6.8, "what the student", "drew", pos="right")
    lines(c, 0.3, 2.5, "what the way", "down says", pos="right")
    c.segment((0.3, 4.35), (13.1, 4.35), color="light", width=0.8)
