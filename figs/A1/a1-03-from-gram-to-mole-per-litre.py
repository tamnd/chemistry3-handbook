"""A1, Chapter 3, fig:std-path. From the mass of the salt over two amounts to the concentration of the base."""

from _a1_03 import BASE, SALT, STRUT, W, page
from _a1_ideas import box, link

from chb.figlib import FULL, figure

G, M, ML = 0.5105, 204.22, 24.87
N = 1000 * G / M
assert round(N, 4) == 2.4998 and round(N / ML, 5) == 0.10051


@figure("a1-03-from-gram-to-mole-per-litre", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="Four boxes from left to right: 0.5105 g of salt, 2.4998 mmol of salt, 2.4998 mmol of hydroxide, 0.10051 mol/L of base. Between them stand the three steps: divide "
            "by the molar mass, one to one, divide by the volume of 24.87 mL.")
def path(c):
    page(c, FULL, 1.75)
    y, xs, w = 2.55, (1.25, 4.9, 8.55, 12.2), 2.35
    texts = (("0.5105 g", "of salt"), ("2.4998 mmol", "of salt"), ("2.4998 mmol", "of hydroxide"), ("0.10051", "mol/L"))
    boxes = [box(c, x, y, w, 1.15, t, colour=i, strong=k in (0, 3)) for k, (x, t, i) in enumerate(zip(xs, texts, (SALT, SALT, BASE, BASE), strict=True))]
    for a, b in zip(boxes, boxes[1:], strict=False):
        link(c, a, b, width=1.6)
    for x, up, down in ((3.07, "divide by", "204.22 g/mol"), (6.72, "one", "to one"), (10.37, "divide by", "24.87 mL")):
        c.text((x, 1.5), STRUT + up, color="mutedtext")
        c.text((x, 1.08), STRUT + down, color="mutedtext")
    c.text((W / 2, 3.9), "$\\mathrm{HC_8H_4O_4^{\\,-} + OH^- \\longrightarrow C_8H_4O_4^{\\,2-} + H_2O}$")
    c.text((1.25, 0.35), STRUT + "the balance", color=SALT)
    c.text((6.72, 0.35), STRUT + "the reaction", color="ink")
    c.text((12.2, 0.35), STRUT + "the label", color=BASE)
