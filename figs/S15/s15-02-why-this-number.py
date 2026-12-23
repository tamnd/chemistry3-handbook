"""S15, Chapter 2, fig:doz-why-this-number. The mass of one atom in u and of one mole in g have the same digits."""

from _s15 import MARK, STRUT, page, pocket_scale
from _s15_02 import N_A, STEEL, sci

from chb.figlib import FULL, figure, tint

U = 1.66053907e-24                                  # g, constants
for m in (12.0, 55.85):
    assert abs(m * U * N_A / m - 1) < 1e-6


@figure("s15-02-why-this-number", size=(FULL, 2.4), kind="drawing",
        alt="Two rows. First row: one atom of carbon-12 has 12 u, and a mole of these atoms on a scale shows 12.0 g. Second row: one atom of iron has 55.85 u, and a mole of iron atoms on a scale "
            "shows 55.85 g. Between them an arrow with times 6.02 times ten to the 23.")
def same(c):
    page(c, FULL, 2.4)
    c.text((2.3, 5.7), STRUT + "one atom", pos="center", color=MARK)
    c.text((10.9, 5.7), STRUT + "one mole of atoms", pos="center", color=MARK)
    for y, name, u, g, colour in ((3.15, "carbon-12", "12 u", "12.00 g", "ink"), (0.3, "iron", "55.85 u", "55.85 g", STEEL)):
        c.circle((0.95, y + 1.1), 0.5, width=0.9, fill=tint(colour, 0.35))
        c.text((1.75, y + 1.4), STRUT + name, pos="right", gap=0)
        c.text((1.75, y + 0.8), STRUT + u, pos="right", gap=0, size="large")
        c.arrow((4.3, y + 1.1), (8.3, y + 1.1), color=MARK, width=1.0)
        c.label((6.3, y + 1.1), r"\times\ " + sci(N_A), pos="above", gap=0.1, color=MARK)
        top = pocket_scale(c, 10.9, y, g, w=3.4)
        if name == "iron":
            c.rounded_rect(10.35, top, 11.45, top + 1.1, 0.05, width=0.9, fill=tint(STEEL, 0.45))
        else:
            c.path([(10.0, top), (10.4, top + 0.45), (10.8, top + 0.72), (11.1, top + 0.68), (11.5, top + 0.36), (11.8, top)], closed=True, width=0.7, fill=tint("ink", 0.25))
