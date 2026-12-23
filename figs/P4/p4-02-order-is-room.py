"""P4, Chapter 2, fig:fad-order-is-room. The order as the share of the empty places, against the concentration."""

from _p4_02 import USED, WIDE, frame, page

from chb.figlib import figure


@figure("p4-02-order-is-room", size=(WIDE, 2.2), kind="graph",
        alt="The order against the concentration in units of K_M, from 0 to 20. The curve starts at 1, is at one half where the concentration "
            "is K_M, and creeps down to 0.05 at 19 times K_M.")
def room(c):
    page(c, WIDE, 2.2)
    f = frame(c, (0, 20), (0, 1), (1.2, 0.9, 10.1, 4.95))
    f.axes("c/K_\\mathrm{M}", "n", xticks=(0, 1, 5, 10, 15, 20), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.25)
    f.curve(lambda x: 1 / (1 + x), 0, 20, color=USED, width=1.6)
    c.helper(f(0, 0.5), f(1, 0.5))
    c.helper(f(1, 0), f(1, 0.5))
    c.point(f(1, 0.5), color=USED, r=2.3)
    c.text(f(1, 0.5), "half of the places are empty", pos="above right", gap=3)
    c.point(f(19, 0.05), color=USED, r=2.3)
    c.text(f(19, 0.05), "1 place in 20 is empty", pos="above left", gap=5)
