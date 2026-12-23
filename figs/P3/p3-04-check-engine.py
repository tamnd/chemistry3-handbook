"""P3, Chapter 4, fig:one-check-engine. An engine with one amount missing."""

from _p3_04 import bath, machine, page

from chb.figlib import WIDE, figure

H = 1.95
assert 1 - 300 / 600 == 0.5


@figure("p3-04-check-engine", size=(WIDE, H), kind="drawing",
        alt="An engine between a hot bath of 600 kelvin and a cold bath of 300 kelvin. 1000 joules enter from the hot bath, 300 joules leave as work. The heat to the cold bath "
            "has a question mark.")
def check(c):
    page(c, WIDE, H)
    bath(c, 1.0, 9.4, 4.45, "hot bath, 600 K", True)
    bath(c, 1.0, 9.4, 0.45, "cold bath, 300 K", False)
    machine(c, 4.6, 2.45, 4.14, 0.76, qh=1000, qc=-500, w=-300, full=1000, r=0.62, broad=0.32, reach=2.2, tight=True, names=("$1000$ J", "? J", "$300$ J"), words="engine")
