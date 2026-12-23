"""P4, Chapter 3, fig:hon-free-the-end. The still picture of interactive/free-the-end: the first 10 minutes of run 26."""

from _p4_03 import BACK, FORWARD, FULL, GONE26, START, T26, USED, bar, fit, frame, gone, page

from chb.figlib import figure

T = 10
M = T26 <= T
FREE = fit(gone, T26[M], GONE26[M], (330, 340, 0.09))
HELD = fit(gone, T26[M], GONE26[M], (START, 340, 0.09), hold=(0,))
assert f"{FREE.b[2]:.3f} {FREE.u[2]:.4f} {FREE.b[0]:.0f}" == "0.088 0.0025 341" and f"{HELD.b[2]:.3f}" == "0.092"


@figure("p4-03-free-the-end", size=(FULL, 2.4), kind="graph",
        alt="Left, the dots of run 26 up to minute 10 are filled, the later ones pale. A curve with a free end levels off at 341 mmHg, above the end of "
            "the paper, 331.3. Right, two bars for k: a free end gives 0.088 with a wide bar, a held end 0.092 with a short one.")
def free(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 40), (0, 360), (1.1, 0.95, 6.6, 5.3))
    f.axes("t", "x", "min", "mmHg", xticks=(0, 10, 20, 30, 40), yticks=(0, 100, 200, 300), over=0.2)
    c.segment(f(0, START), f(40, START), color=FORWARD, width=0.8, dash="dashed")
    f.curve(lambda t: float(gone(t, *FREE.b)), 0.2, 39.5, color=BACK)
    for t, y, now in zip(T26, GONE26, M, strict=True):
        c.point(f(t, y), color=USED if now else "muted", r=1.8 if now else 1.0)
    c.helper(f(T, 0), f(T, 340))
    g = frame(c, (0.083, 0.097), (0, 2), (8.3, 0.95, 12.2, 4.2))
    g.axes("k", "", "1/min", xticks=(0.085, 0.090, 0.095), yticks=(), over=0.2, xticklabels=("0.085", "0.090", "0.095"))
    bar(c, g, FREE.b[2], 1.35, FREE.u[2], color=BACK, width=1.4)
    bar(c, g, HELD.b[2], 0.45, HELD.u[-1], color=FORWARD, width=1.4)
    c.text(g(0.0835, 1.72), "end free", pos="right", gap=0, color=BACK)
    c.text(g(0.0835, 0.82), "end held at 331.3", pos="right", gap=0, color=FORWARD)
