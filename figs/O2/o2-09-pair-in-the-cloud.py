"""O2, Chapter 9, fig:bnz-pair-in-the-cloud. Pyrrole from above and from the side, with the lone pair of the nitrogen atom."""

from _o2_09 import PAIR, dots, edge_ring, out, page, sticks, words

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-09-pair-in-the-cloud", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Left, pyrrole from above. The nitrogen atom has a hydrogen atom outside, and its lone pair is drawn as two dots inside the ring. Right, the ring from the side with five upright p "
            "orbitals. The one of the nitrogen atom is in another colour and holds the lone pair. The hydrogen atom lies in the plane of the ring.")
def cloud(c):
    page(c, FULL, H)
    x, y = 2.9, 3.15
    p = sticks(c, x, y, 5, (1, 3), letters={0: "N"}, bondlength=1.15, start=0, width=1.5, colours={0: PAIR})
    out(c, p[0], (x, y), "H", 0.65, cut=0.22)
    dots(c, p[0], (x, y), -0.36)
    for k in range(1, 5):
        out(c, p[k], (x, y), "H", 0.45, "muted")
    x = 9.0
    r = edge_ring(c, x, y, 5, 1.75, 18, 1.35, 0.62, first=PAIR)
    q = r[0]
    c.path([(q[0] + 0.1, q[1]), (q[0] + 0.95, q[1])], color="ink", width=1.6)
    words(c, q[0] + 1.2, q[1], r"$\mathrm{H}$")
    for s in (0.09, -0.09):
        c.circle((q[0] + s, q[1] + 0.95), 0.05, n=20, fill=PAIR, color=None)
    words(c, 2.9, 0.4, "from above")
    words(c, 9.0, 0.4, "from the side")
    words(c, q[0] + 0.45, q[1] + 1.2, "in the cloud", PAIR, "right")
