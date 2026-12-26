"""I2, Chapter 8, fig:mlo-beside. A p cloud of fluoride along the bond and one beside it, and four of them round xy."""

from _i2_08 import DISC, FLAT, INSIDE, beside, egg, page, scene
from chb.figlib import FULL, figure


@figure("i2-08-beside-the-bond", size=(FULL, 2.6), aspect="auto", kind="orbital",
        alt="Left: a fluoride ion with a p cloud that points at the metal, words: along the bond, sigma. Middle: a fluoride with a p cloud that stands upright to the bond, "
            "words: beside the bond, pi. Right: the clover leaf xy from above with four fluorides on the axes; each has a p cloud beside the bond whose plus half meets the "
            "plus lobe and whose minus half meets the minus lobe.")
def beside_the_bond(c):
    page(c, FULL, 2.6)
    for y, way, words, name in ((4.75, (1, 0), "along the bond", "sigma"), (1.9, (0, 1), "beside the bond", "pi")):
        m, f = (0.75, y), (3.3, y)
        c.segment(m, f, color="muted", width=1.0)
        for e in (1, -1):
            egg(c, f, (e * way[0], e * way[1]), 1.0, e * (-1 if name == "sigma" else 1) > 0, INSIDE)
        c.circle(f, 0.09, fill=INSIDE, color=INSIDE)
        c.circle(m, 0.32, fill=DISC, width=1.1)
        c.label(m, r"\mathrm{M}", pos="center", gap=0, size="footnotesize")
        c.label((f[0] + 0.3, y + (0.75 if name == "sigma" else 0.0)), r"\mathrm{F^-}", pos="right", gap=0, color=INSIDE)
        c.text((2.3, y - 1.35), r"\strut " + words + rf": $\{name}$", gap=0)
    scene(c, (9.6, 3.55), 1.5, "xy", None, pis=beside("xy"), reach=1.45, r=0.42, **FLAT)
    c.text((9.6, 0.35), r"\strut four such clouds round $\mathrm{d}_{xy}$, seen from above", gap=0)
