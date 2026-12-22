"""P1, Chapter 9, fig:bon-cubes-that-close. The sum of pulls and pushes in a crystal: over cubes, and over balls."""

from _p1_09 import CUBES, MARK, PUSH, shells

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-09-cubes-that-close", size=(FULL, 2.5), panels=2, share=False, kind="graph",
        alt="Two graphs of the sum against the size of the piece of crystal. Left, for cubes with shares of the outer "
            "ions: 1.456 for one step, then 1.752, 1.747, 1.748, and from there on a level line at 1.7476. Right, for "
            "balls of whole ions: the sum jumps up and down between about minus 9 and plus 13 and does not settle.")
def cubes_that_close(a, b):
    for c in (a, b):
        c.aspect = "auto"
    f = ph.Frame(a, (0, 10), (1.4, 1.8), box=(0, 0, 5.2, 4.2))
    f.axes("n", "", "", "", xticks=range(0, 11, 2), yticks=(1.4, 1.5, 1.6, 1.7, 1.8), grid=False)
    a.path([f(0, 1.7476), f(10, 1.7476)], color="muted", width=0.8, dash="dashed")
    a.path([f(*p) for p in CUBES.items()], color=MARK, width=1.0)
    for p in CUBES.items():
        a.point(f(*p), r=2.0, color=MARK)
    a.text(f(10, 1.7476), "1.7476", pos="below left", gap=5)
    a.caption = "cubes with neutral walls"
    g = ph.Frame(b, (0, 8), (-10, 15), box=(0, 0, 5.2, 4.2))
    g.axes("r/d", "", "", "", xticks=range(0, 9, 2), yticks=(-10, -5, 0, 5, 10, 15), grid=False)
    b.path([g(0, 1.7476), g(8, 1.7476)], color="muted", width=0.8, dash="dashed")
    b.path([g(*p) for p in shells(8)], color=PUSH, width=0.8)
    for p in shells(8):
        b.point(g(*p), r=1.5, color=PUSH)
    b.caption = "balls of whole ions"
