"""I2, Chapter 2, fig:lig-rings. A metal with rings of four, five, six and seven atoms, in one scale. The first three have the distances and
angles of crystals (1541970, 2200710, 2016055), the last one is made up."""

import math

from _i2_02 import INK, arc_arrow, atom, bond, chelate, letter, metal, page, panel, unit

from chb.figlib import FULL, figure

SCALE = 0.0076
RINGS = (("carbonate", "4", 191.7, 67.2, (131, 131), "O", "Co", r"67$^\circ$"),
         ("ethane-1,2-diamine", "5", 196.8, 85.2, (149, 151, 149), "N", "Co", r"85$^\circ$"),
         ("acetylacetonate", "6", 188.6, 96.7, (127, 139, 139, 127), "O", "Co", r"97$^\circ$"),
         ("butane-1,4-diamine", "7", 200.0, 100.0, (149, 153, 153, 153, 149), "N", "M", "?"))


@figure("i2-02-rings-of-four-to-seven", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Four rings, each with a metal below and a ligand above. Carbonate on cobalt: a ring of four with 67 degrees at the metal. "
            "Ethane-1,2-diamine on cobalt: a ring of five with 85 degrees. Acetylacetonate on cobalt: a ring of six with 97 degrees. "
            "Butane-1,4-diamine: a ring of seven with a question mark at the angle.")
def rings_of_four_to_seven(c):
    page(c, FULL, 2.3)
    x1 = 0.03
    for k, (name, size, d, angle, chain, donor, word, said) in enumerate(RINGS):
        x0, wide = x1 + 0.07, (2.7, 3.25, 4.05, 3.04)[k]
        x1 = x0 + wide
        panel(c, x0, 0.15, x1, 5.7)
        o = (x0 + wide / 2, 1.6)
        ring = [(o[0] - SCALE * y, o[1] + SCALE * x) for x, y in chelate(d, angle, chain)]
        shade = "dashed" if said == "?" else "solid"
        for p in (ring[0], ring[-1]):
            bond(c, o, p, 0.32, 0.24, dash=shade)
        for i, (p, q) in enumerate(zip(ring, ring[1:], strict=False)):
            bond(c, p, q, 0.24 if i == 0 else 0, 0.24 if i == len(ring) - 2 else 0, dash=shade)
        if name == "carbonate":
            top = (ring[1][0], ring[1][1] + SCALE * 122)
            bond(c, ring[1], top, 0, 0.17, order=2)
            letter(c, top, "O", "O")
        if name == "acetylacetonate":
            for i in (1, 3):
                u, v = unit(ring[i], ring[i - 1]), unit(ring[i], ring[i + 1])
                s = SCALE * 150 / math.hypot(u[0] + v[0], u[1] + v[1])
                bond(c, ring[i], (ring[i][0] - s * (u[0] + v[0]), ring[i][1] - s * (u[1] + v[1])))
        for p in (ring[0], ring[-1]):
            atom(c, p, donor, r=0.24)
        metal(c, o, word, r=0.32)
        arc_arrow(c, o, 0.62, 90 - angle / 2, 90 + angle / 2, color_of(said))
        c.text((o[0], o[1] + 0.88), r"\strut " + said, gap=0, size="footnotesize")
        c.text((o[0], 5.35), rf"\strut\textbf{{ring of {size}}}", gap=0)
        c.text((o[0], 0.6), r"\strut " + name, gap=0, size="footnotesize")


def color_of(said):
    return "muted" if said == "?" else INK
