"""O3, Chapter 14: classical pair and bridge."""

from _o3_14_draw import FULL, page, ion, lines, words, figure


@figure("o3-14-classical-pair-and-bridge", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Three drawings of the ion. Left, C6 is bonded to C1 and the plus sign is on C2. In the middle, C6 is bonded to "
            "C2 and the plus sign is on C1. On the right, C6 stands over the middle, with dotted lines to C1 and C2.")
def classical_pair_and_bridge(c):
    page(c, FULL, 2.5)
    for x, kind, a, d in ((2.3, "left", "C6 on C1", "plus sign on C2"), (6.8, "right", "C6 on C2", "plus sign on C1"), (11.2, "bridge", "C6 over the middle", "bonded a little to both")):
        ion(c, kind, (x, 3.75), 1.05)
        lines(c, x, 0.75, [a, d])
    words(c, 4.55, 3.4, "⇌")
