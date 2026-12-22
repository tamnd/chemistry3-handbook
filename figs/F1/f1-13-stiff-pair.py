"""F1, Chapter 13, fig:num-stiff-pair. The radical of a stiff pair: forward steps of 0.025 s, and backward steps of 1 s."""

from _f1_13 import PLUS, ROOT, pair_backward, pair_exact, pair_forward

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-13-stiff-pair", size=(FULL, 3.0), kind="graph",
        alt="Two plots of the radical, in thousandths of the start of A. Left, the first 0.2 seconds: the true curve rises to 1 and stays there, and the points of forward steps of 0.025 seconds "
            "swing around it, further out each time. Right, 20 seconds: the true curve falls slowly from 1 to 0.14, and the points of backward steps of 1 second lie on it.")
def stiff_pair(c):
    f = ph.Frame(c, (0, 0.2), (-12, 12), box=(0, 0, 8.6, 6.8))
    f.axes("t", r"\mathrm{R,\ in\ thousandths}", "s", "", xticks=(0, 0.05, 0.1, 0.15, 0.2), xticklabels=["0", "0.05", "0.10", "0.15", "0.20"], yticks=(-10, -5, 0, 5, 10), over=0.2)
    c.path([f(0, 0), f(0.2, 0)], width=0.8)
    c.curve(f.fn(lambda t: 1000 * pair_exact(t)[1]), color="ink", width=1.9)
    pts = [f(0.025 * i, 1000 * s[1]) for i, s in enumerate(pair_forward(0.025, 6))]
    c.path(pts, color=PLUS, width=1.4)
    c.points(pts, color=PLUS, r=2.8)
    c.text(f(0.004, 8.6), "forward, 0.025 s", pos="right", gap=0, color=PLUS)
    g = ph.Frame(c, (0, 20), (0, 1.2), box=(11.4, 0, 19.4, 6.8))
    g.axes("t", r"\mathrm{R,\ in\ thousandths}", "s", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.5, 1), over=0.2)
    c.curve(g.fn(lambda t: 1000 * pair_exact(t)[1], 0, 20, n=4000), color="ink", width=1.9)
    c.points([g(i, 1000 * s[1]) for i, s in enumerate(pair_backward(1.0, 20)) if i], color=ROOT, r=2.8)
    c.text(g(5.2, 0.72), "backward, 1 s", pos="right", gap=6, color=ROOT)
    c.view(-1.0, 21.4, -0.8, 7.7)
