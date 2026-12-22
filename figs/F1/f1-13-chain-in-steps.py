"""F1, Chapter 13, fig:num-chain-in-steps. The chain A to B to C of Section 7.4: steps of 2 minutes and the formula."""

from _f1_13 import MINUS, PLUS, ROOT, chain, chain_exact

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEPS = chain(2.0, 15)
assert all(abs(sum(s) - 1) < 1e-12 for s in STEPS)
assert [f"{v:.3f}" for v in STEPS[4]] == ["0.410", "0.339", "0.251"] and [f"{v:.3f}" for v in chain_exact(8)] == ["0.449", "0.296", "0.254"]


@figure("f1-13-chain-in-steps", size=(FULL, 3.1), kind="graph",
        alt="The shares of A, B and C against the time from 0 to 30 minutes. Curves from the formula: A falls from 1, B rises to 0.30 near 8 minutes and falls, C rises. "
            "Points from steps of 2 minutes lie near the curves. The points of A lie a little below their curve and the first points of B too high. A row of small points at the height 1 is the sum of the three.")
def chain_in_steps(c):
    f = ph.Frame(c, (0, 30), (0, 1.08), box=(0, 0, 14, 7.6))
    f.axes("t", r"\mathrm{share}", "min", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.2)
    for j, col, (x, y, name) in ((0, PLUS, (3.2, 0.82, "A")), (1, MINUS, (5.0, 0.40, "B")), (2, ROOT, (21.0, 0.64, "C"))):
        c.curve(f.fn(lambda t, j=j: chain_exact(t)[j]), color=col, width=1.5)
        c.text(f(x, y), name, pos="center", color=col)
        c.points([f(2 * i, s[j]) for i, s in enumerate(STEPS)], color=col, r=2.6)
    c.points([f(2 * i, sum(s)) for i, s in enumerate(STEPS)], color="muted", r=1.8)
    c.text(f(30, 1), "A + B + C", pos="right", gap=8, color="muted")
    c.view(-1.0, 17.2, -0.8, 8.4)
