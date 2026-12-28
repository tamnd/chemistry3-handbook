"""Q2, Chapter 12, fig:err-cancel-or-add. The error of a difference against the correlation of two errors."""
from _q2_12 import FULL, HYBRID, INK, STRUT, figure, frame, lines, math, np, num, page


@figure("q2-12-cancel-or-add", size=(FULL, 2.9), kind="graph",
        alt="A curve that falls from 40 kJ/mol at a correlation of minus 1, through 28.3 at 0, to 0 at 1. It falls faster and faster: 20 at 0.5, 8.9 at 0.9 and 2.8 at 0.99.")
def chart(c):
    page(c, FULL, 2.9)
    f = frame(c, (-1, 1.04), (0, 42), (1.4, 1.4, 12.9, 6.9))
    t = (-1, -0.5, 0, 0.5, 1)
    f.axes("", "", xticks=t, xticklabels=[num(v, 1) for v in t], yticks=(0, 10, 20, 30, 40), grid=True, over=0)
    r = np.concatenate([np.linspace(-1, 0.9, 100), 1 - np.geomspace(0.1, 1e-4, 80), [1.0]])
    s = 20 * np.sqrt(2 - 2 * r)
    c.path(f.pts(r, s), color=HYBRID, width=2.0)
    for q, dx, dy in ((0, 0.25, 0.25), (0.5, 0.25, 0.2), (0.9, -0.2, -0.3), (0.99, -0.2, -0.05)):
        v = 20 * math.sqrt(2 - 2 * q)
        c.point(f(q, v), color=INK, r=2.4)
        c.text(f(q, v) + (dx, dy), STRUT + f"{v:.1f}", pos="right" if dx > 0 else "left", gap=0)
    c.path([f(-1, 20), f(1.04, 20)], color="muted", width=1.0, dash="dashed")
    c.text(f(-0.97, 18.2), STRUT + "one error of its own, 20", pos="right", gap=0, color="muted", size="footnotesize")
    lines(c, 7.15, 0.45, "correlation of the two errors")
    lines(c, 1.0, 7.15, "standard deviation of the difference, kJ/mol", pos="right", color="muted", size="footnotesize")
