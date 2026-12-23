"""P3, Chapter 5, fig:low-ladder. The entropy of w free choices for each molecule, and the measured rests."""

import math

from _p3_05 import ENTROPY, MATTER, R, dot, page, physics, top, words

from chb.figlib import FULL, figure

STEPS = ((1, "1"), (1.5, r"\frac{3}{2}"), (2, "2"), (3, "3"), (4, "4"))
MARKS = (("ice", 3.4, 0.0), ("carbon monoxide", 4.6, 0.0), ("ring with Cl and Br", 5.7, -0.12), ("laughing gas", 6.0, 0.2))


@figure("p3-05-r-ln-w-ladder", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A ladder with steps at 0, 3.37, 5.76, 9.13 and 11.53 J/(mol K), for 1, 3/2, 2, 3 and 4 choices. Marks on the right show ice at 3.4, carbon monoxide at 4.6, the ring with chlorine and bromine "
            "at 5.7 and laughing gas at 6.")
def ladder(c):
    page(c, FULL, 3.3)
    f = physics.Frame(c, (0, 1), (0, 12.4), box=(1.0, 0.6, 13.0, 7.5))
    f.axes("", "", "", "", xticks=(), yticks=(0, 2, 4, 6, 8, 10, 12), over=(0, 0.25))
    want = (0, 3.37, 5.76, 9.13, 11.53)
    for (w, name), v in zip(STEPS, want):
        y = R * math.log(w)
        assert abs(y - v) < 0.006, (w, y)
        p = f(0, y)
        c.segment((1.6, p[1]), (6.4, p[1]), color=ENTROPY, width=2.2)
        words(c, 4.0, p[1] + 0.33, rf"$w = {name}$ \strut", ENTROPY)
        words(c, 6.55, p[1] + (0 if v else 0.25), f"{v:.2f}" if v else "0", ENTROPY, pos="right")
    for x in (1.6, 6.4):
        c.segment((x, f(0, 0)[1]), (x, f(0, R * math.log(4))[1]), color=ENTROPY, width=0.9)
    for name, v, d in MARKS:
        y = f(0, v)[1]
        dot(c, (9.0, y), MATTER, 0.09)
        words(c, 9.25, y + d, f"{name}, {v:g}", MATTER, pos="right")
    words(c, 9.0, f(0, 7.3)[1], "measured", MATTER)
    top(c, 7.95, r"$R\ln w$ \strut in J/(mol K)")
