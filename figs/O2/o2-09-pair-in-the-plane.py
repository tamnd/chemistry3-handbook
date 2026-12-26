"""O2, Chapter 9, fig:bnz-pair-in-the-plane. Pyridine from above and from the side, with the lone pair of the nitrogen atom."""

from _o2_09 import PAIR, edge_ring, lying, out, page, sticks, words

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-09-pair-in-the-plane", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Left, pyridine from above. The lone pair of the nitrogen atom is a lobe that points away from the ring, in its plane. Right, the ring from the side with six upright p orbitals. The "
            "lobe with the lone pair lies flat and points to the right.")
def plane(c):
    page(c, FULL, H)
    x, y = 2.9, 3.15
    p = sticks(c, x, y, 6, (0, 2, 4), letters={0: "N"}, bondlength=1.05, start=0, width=1.5, colours={0: PAIR})
    lying(c, p[0][0] + 0.2, y, 1.15, 0.8)
    for k in range(1, 6):
        out(c, p[k], (x, y), "H", 0.45, "muted")
    x = 9.0
    q = edge_ring(c, x, y, 6, 1.55, 18, 1.35, 0.62)
    lying(c, q[0][0] + 0.1, q[0][1], 1.45, 0.8)
    words(c, 2.9, 0.4, "from above")
    words(c, 9.0, 0.4, "from the side")
    words(c, q[0][0] + 1.35, y - 0.75, "in the plane", PAIR)
