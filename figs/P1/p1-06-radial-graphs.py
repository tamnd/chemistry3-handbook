"""P1, Chapter 6, fig:orb-radial-graphs. The dots in shells of 1 pm for the orbitals of hydrogen with n = 1 to 3."""

from _p1_06 import SHADE
from _p1_06d import RING, inside, peaks, shell

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOUR = {1: SHADE, 2: "#1D4ED8", 3: "#0F6868"}
assert max(shell(3, 0, r) for r in range(1, 1300)) < 20 < max(shell(2, 0, r) for r in range(1, 1300)) < 40
assert [peaks(3, 0)[-1], peaks(3, 1)[-1], peaks(3, 2)[-1]] == [692, 635, 476]
assert shell(1, 0, 17) < 42.5 and shell(1, 0, 122) < 42.5 and round(shell(1, 0, 52.918)) == 102
assert round(100 * inside(2, 1, 52.918), 2) == 0.37 and round(100 * inside(2, 0, 52.918), 1) == 3.4


@figure("p1-06-radial-graphs", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Two graphs of the number of dots in a shell against the distance from 0 to 1200 picometres. On the left 1s has "
            "one narrow hill at 53 that is too high for the graph, 2s a low hill at 40 and a high one at 277, and 3s two low hills and a broad high one at "
            "692. On the right 2p has one hill at 212, 3p a low hill at 159 and a high one at 635, and 3d one hill at 476.")
def radial(c):
    for x0, title, curves in ((0.0, "the s orbitals", ((1, 0, 112, 39.6, "1s, up to 102", "right"), (2, 0, 330, 25, "2s", "above right"), (3, 0, 760, 18.5, "3s", "above right"))),
                              (7.1, "p and d", ((2, 1, 212, 35.6, "2p", "right"), (3, 1, 735, 17.8, "3p", "above right"),
                                                (3, 2, 420, 20.4, "3d", "above right")))):
        f = ph.Frame(c, (0, 1200), (0, 42), box=(x0, 0, x0 + 5.9, 4.6))
        f.axes("", "", xticks=(0, 200, 400, 600, 800, 1000, 1200), yticks=(0, 10, 20, 30, 40))
        for n, l, x, y, name, pos in curves:
            k = (lambda n, l: lambda r: shell(n, l, r))(n, l)
            for a, b in ((0, 17), (122, 1200)) if n == 1 else ((0, 1200),):        # the hill of 1s leaves the graph
                f.curve(k, a, b, color=COLOUR[n], width=1.6, dash="dashed" if l == 2 else "solid")
            c.text(f(x + 25, y), name, pos="right" if pos == "right" else "above right", gap=2, color=COLOUR[n])
        c.text((x0 + 5.9, 4.45), title, pos="left", gap=0, size="footnotesize")
        c.text((x0 + 2.95, -0.45), "distance from the nucleus in pm", pos="below", gap=3, size="footnotesize")
    c.text((0, 4.75), "dots in a shell of 1 pm, of 10,000", pos="above right", gap=3, size="footnotesize")
