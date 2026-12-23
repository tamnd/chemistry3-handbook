"""S14, Chapter 3, fig:brg-density-closes-the-case. From the box to a cube of 1 mm, and from its mass to the balance."""

from _s14_03 import FILL, SALT, STEEL, STRUT, View, cell, cube, page, tint

from chb.figlib import FULL, figure

U = 1.6605e-24
density = 4 * 58.44 * U / (SALT * 1e-10) ** 3
assert f"{density:.2f}" == "2.16"
assert 1.7e6 < 1e-3 / (SALT * 1e-12) < 1.8e6


@figure("s14-03-density-closes-the-case", size=(FULL, 2.55), kind="crystal",
        alt="On the left the box of salt with an edge of 564 picometres and the count of four pairs. An arrow with the word repeat goes to a grain, a cube of 1 millimetre cut into small boxes. From there an arrow goes to a balance. Under the box stands computed, 2.16 grams for one cubic centimetre. Under the balance stands weighed, 2.17.")
def density_closes(c):
    page(c, FULL, 2.55)
    y = 3.75
    cell(c, View(1.95, y, 0.98, az=24, el=16), r=(0.16, 0.24))
    c.text((1.95, 5.95), STRUT + "one box: 4 pairs")
    c.label((1.75, 2.05), r"564\ \mathrm{pm}", pos="center")
    c.arrow((3.75, y), (5.0, y), color="ink", width=1.5)
    c.text((4.35, y + 0.4), STRUT + "repeat")
    v = View(6.75, y, 1.75, az=24, el=16)
    cube(c, v, (-0.5, -0.5, -0.5), (0.5, 0.5, 0.5), colour="#1D4ED8", fill=tint("#1D4ED8", 0.9), hidden=False)
    for i in range(1, 8):
        t = -0.5 + i / 8
        for a, b in (((t, -0.5, -0.5), (t, -0.5, 0.5)), ((-0.5, -0.5, t), (0.5, -0.5, t)), ((0.5, t, -0.5), (0.5, t, 0.5)), ((0.5, -0.5, t), (0.5, 0.5, t)),
                     ((t, -0.5, 0.5), (t, 0.5, 0.5)), ((-0.5, t, 0.5), (0.5, t, 0.5))):
            c.segment(v(a), v(b), color=tint("#1D4ED8", 0.55), width=0.5)
    c.text((6.75, 5.95), STRUT + "a grain")
    c.label((6.55, 2.05), r"1\ \mathrm{mm}", pos="center")
    c.arrow((8.4, y), (9.4, y), color="ink", width=1.5)
    x = 11.4
    c.rounded_rect(x - 1.35, y - 1.0, x + 1.35, y - 0.15, 0.1, color="ink", width=1.0, fill="light", layer=FILL)
    c.rounded_rect(x - 0.7, y - 0.8, x + 0.7, y - 0.35, 0.05, color="ink", width=0.8, fill=tint("#0D9488", 0.8))
    c.path([(x - 1.1, y + 0.08), (x + 1.1, y + 0.08)], color=STEEL, width=3.0)
    c.segment((x, y - 0.15), (x, y + 0.05), color=STEEL, width=2.4)
    cube(c, View(x, y + 0.55, 0.62, az=24, el=16), (-0.5, -0.5, -0.5), (0.5, 0.5, 0.5), colour="#1D4ED8", fill=tint("#1D4ED8", 0.9), hidden=False)
    c.text((x, 5.95), STRUT + "a balance")
    c.label((2.6, 0.85), r"\text{computed: }2.16\ \mathrm{g/cm^{3}}", pos="center")
    c.label((x - 0.35, 0.85), r"\text{weighed: }2.17\ \mathrm{g/cm^{3}}", pos="center")
    c.path([(5.0, 0.85), (8.6, 0.85)], color="#0D9488", width=1.6, arrow="<->")
    c.text((6.8, 1.2), STRUT + "they agree", color="#0F766E")
