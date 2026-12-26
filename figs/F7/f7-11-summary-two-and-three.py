"""F7, Chapter 11, fig:oct-summary. Two orbitals point at the ligands, and three look between them."""

from _f7_11 import MIRROR, NAME, SIX, TURN, balls, d_cloud, edges, page, paint, small_row, sticks, strength

from chb.figlib import FULL, figure


@figure("f7-11-summary-two-and-three", size=(FULL, 3.2), kind="orbital",
        alt="Two rows of pictures with six ligands round each d orbital. Above stand z squared and x squared minus y squared, whose lobes point at the ligands, with the row eg and the strength 3. Below stand xy, xz and yz, whose lobes point between the ligands, with the row t2g and the strength 0.")
def rows(c):
    page(c, FULL, 3.2)
    for names, y, r, color in ((("z2", "x2"), 6.05, "Eg", MIRROR), (("xy", "xz", "yz"), 2.35, "T2g", TURN)):
        for k, n in enumerate(names):
            x = 5.1 + 2.9 * (k - (len(names) - 1) / 2)
            v = (28, 20, 1.05, (x, y))
            paint(edges(c, v) + sticks(c, v, metal=False) + balls(c, v, r=0.12) + d_cloud(c, v, n, 0.84, size=None))
            c.segment((x - 0.85, y - 1.35), (x + 0.85, y - 1.35), color=color, width=2.6)
            c.label((x, y - 1.75), NAME[n], pos="center", size="small")
        c.label((0.7, y), small_row(r), pos="center", color=color)
        c.label((11.3, y), "s = " + f"{strength(names[0], SIX):.0f}", pos="center", color=color)
