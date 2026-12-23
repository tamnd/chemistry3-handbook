"""Q1, Chapter 13, fig:scf-function-of-the-error. The function F0(t), its law for large t, and the values of the chapter."""
from _q1_13 import FULL, SQUARE, frame, hf, math, page

from chb.figlib import figure


@figure("q1-13-function-of-the-error", size=(FULL, 2.7), kind="graph",
        alt="The curve F zero of t from 1 at t equal to 0 down to 0.31 at t equal to 8. Five points are marked: 1 at 0, 0.8556 at 0.5, 0.7468 at 1, 0.5981 at 2 and 0.4410 at 4. "
            "A dashed curve for large t comes from above and lies on the full one from about 3 on.")
def f0(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 8), (0, 1.2), (1.0, 1.05, 12.2, 6.1))
    f.axes("t", "", xticks=range(9), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.25)
    c.label((1.25, 6.5), "F_0(t)", pos="right", gap=0)
    f.curve(lambda t: math.sqrt(math.pi / t) / 2, math.pi / 4 / 1.44, 8, color="muted", width=1.3, dash="dashed")
    f.curve(hf.f0, 0, 8, color=SQUARE, width=1.8)
    for t, y in ((0, 1), (0.5, 0.8556), (1, 0.7468), (2, 0.5981), (4, 0.4410)):
        assert abs(hf.f0(t) - y) < 6e-5
        f.point(t, y, color=SQUARE, r=2.3)
        if t == 0.5:
            c.path([f(1.72, 0.93), f(t, y) + (0.12, 0.03)], color="muted", width=0.6)
            c.text(f(1.72, 0.93), "0.8556", pos="right", size="footnotesize", tick=True)
        elif t:
            c.text(f(t, y), f"{y:.4f}", pos="below left", gap=3, size="footnotesize", tick=True)
    c.label(f(1.05, 1.07), r"\tfrac12\sqrt{\pi/t}", pos="right", color="muted", gap=0)
