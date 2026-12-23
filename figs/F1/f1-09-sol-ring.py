"""F1, Chapter 9, fig:eig-sol-ring. The levels of the chain and of the ring of three, with two electrons."""

from _f1_09 import KEEP, num
from _f1_09c import chain, electrons, solve

from chb.figlib import WIDE, figure


@figure("f1-09-sol-ring", size=(WIDE, 2.4), panels=2, kind="drawing",
        alt="Left, the chain: levels at minus 1.414 above, 0 and 1.414 below, two electrons in the lowest. Right, the ring: two levels side by "
            "side at minus 1 and one at 2 far below, with two electrons.")
def sol_ring(*cs):
    for c, ring, words in zip(cs, (False, True), ("a chain", "a ring"), strict=True):
        w = solve(chain(3, ring))[0]
        c.path([(-1.6 if ring else 0.6, 0), (1.6, 0)], color="light", width=0.8, dash="dashed")
        for j, x in enumerate(w):
            q = (0, -0.6, 0.6)[j] if ring else 0
            c.path([(q - 0.45, -x), (q + 0.45, -x)], color=KEEP, width=2.2)
            if not (ring and j == 2):
                c.text((q - 0.6, -x), "0" if abs(x) < 1e-9 else num(x, 0 if ring else 3), pos="left", gap=0)
            electrons(c, q, -x, 2 if j == 0 else 0)
        c.view(-1.9, 1.7, -2.4, 1.8)
        c.caption = words
