"""F7, Chapter 10, fig:cmb-four-from-one-three. Four orbitals over the whole molecule, and the four bonds made of them."""

from _f7_10 import METHANE, SIGNS, bond_cloud, frame, methane_cloud, page, paint, small_row

from chb.figlib import FULL, figure


@figure("f7-10-four-bonds-from-one-and-three", size=(FULL, 3.35), kind="orbital",
        alt="Two lines of methane. Above: the orbital 2a1 and the three orbitals 1t2, each over the whole molecule. Below: four bonds, each a large plus part from carbon to one hydrogen atom and a small minus part behind the carbon atom. Under each bond stands its mixture: one half of plus plus plus plus, plus plus minus minus, plus minus plus minus, plus minus minus plus.")
def eight(c):
    page(c, FULL, 3.35)
    for k in range(4):
        x = 1.75 + 3.35 * k
        v = (28, 16, 1.05, (x, 7.1))
        paint([*frame(c, v, METHANE), *methane_cloud(c, v, k)])
        c.label((x, 5.45), small_row("T2", 1) if k else small_row("A1", 2), pos="center", size="small")
        v = (28, 16, 1.05, (x, 2.6))
        paint([*frame(c, v, METHANE), *bond_cloud(c, v, k + 1)])
        words = [SIGNS[j][k] for j in range(4)]
        c.label((x, 0.75), r"\tfrac{1}{2}\,(" + r"\,".join("{+}" if s > 0 else "{-}" for s in words) + ")", pos="center", size="small")
    c.segment((0.3, 4.85), (13.2, 4.85), color="light", width=0.9)
    c.text((6.75, 0.2), "the signs for $2\\mathrm{a_1}$ and for $1\\mathrm{t_2}$ along $x$, $y$, $z$", size="small", color="mutedtext")
