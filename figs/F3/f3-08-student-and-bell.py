"""F3, Chapter 8, fig:two-student-and-bell. The chance beyond 2 and beyond 3 for few and for many degrees of freedom."""

from math import erfc, sqrt

from _f3_08 import GAP, p_of_t, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = [("3 free", 3), ("9 free", 9), ("the bell", None)]
VALUES = [(w, [1000 * (erfc(t / sqrt(2)) if n is None else p_of_t(t, n)) for t in (2, 3)]) for w, n in ROWS]
assert [[f"{v:.0f}" for v in vs] for _, vs in VALUES] == [["139", "58"], ["77", "15"], ["46", "3"]]


@figure("f3-08-student-and-bell", size=(WIDE, 1.7), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two sets of three bars. Beyond 2: 139 cases in 1000 with three free distances, 77 with nine, 46 for the bell. "
            "Beyond 3: 58, 15 and 3.")
def student_and_bell(cs):
    for k, c in enumerate(cs):
        f = ph.Frame(c, (-52, 175), (0, 3))
        for j, (words, vs) in enumerate(VALUES):
            y = 2.5 - j
            c.polygon([f(0, y - 0.3), f(vs[k], y - 0.3), f(vs[k], y + 0.3), f(0, y + 0.3)], fill=tint(GAP, 0.2 + 0.3 * j), color=GAP, width=0.4)
            c.text(f(0, y), words, pos="left")
            c.text(f(vs[k], y), f"{vs[k]:.0f}", pos="right")
        c.path([f(0, 0), f(0, 3)], width=0.8)
        c.caption = ("beyond 2", "beyond 3")[k]
