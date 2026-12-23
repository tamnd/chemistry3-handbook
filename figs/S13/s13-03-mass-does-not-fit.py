"""S13, Chapter 3, fig:zed-mass-does-not-fit. The charge and the mass of four nuclei, both counted in protons."""

from _s13 import NEUTRON, PROTON, page

from chb.figlib import FULL, figure, tint


@figure("s13-03-mass-does-not-fit", size=(FULL, 2.2), kind="graph",
        alt=("Pairs of bars for four elements. Hydrogen: charge 1, mass 1. Helium: charge 2, mass 4. Carbon: charge 6, mass 12. "
             "Oxygen: charge 8, mass 16. Only for hydrogen are the two bars equal."))
def bars(c):
    page(c, FULL, 2.2)
    k = 0.235
    c.segment((0.5, 1.0), (9.9, 1.0), color="ink", width=0.9)
    for i, (name, z, a) in enumerate((("hydrogen", 1, 1), ("helium", 2, 4), ("carbon", 6, 12), ("oxygen", 8, 16))):
        x = 1.6 + 2.35 * i
        for dx, v, colour in ((-0.42, z, PROTON), (0.42, a, NEUTRON)):
            c.path([(x + dx - 0.34, 1.0), (x + dx + 0.34, 1.0), (x + dx + 0.34, 1.0 + k * v), (x + dx - 0.34, 1.0 + k * v)], closed=True, color=colour,
                   width=0.8, fill=tint(colour, 0.35 if dx < 0 else 0.7))
            c.label((x + dx, 1.0 + k * v), str(v), pos="above", size="footnotesize", gap=1.5, tick=True)
        c.text((x, 0.55), name, pos="center")
    for y, colour, share, words in ((3.6, PROTON, 0.35, "the charge"), (2.6, NEUTRON, 0.7, "the mass")):
        c.rounded_rect(10.3, y - 0.2, 10.8, y + 0.2, 0.03, color=colour, width=0.8, fill=tint(colour, share))
        c.text((10.95, y), words, pos="right", gap=0, size="footnotesize")
