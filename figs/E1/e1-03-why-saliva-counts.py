"""E1, Chapter 3, fig:tee-saliva. Three jobs of saliva: it washes, it takes up acid, and it brings ions."""

from _e1 import page, tint
from _e1_03 import ENAMEL, STRUT, WATER, block, ion

from chb.figlib import FULL, figure


@figure("e1-03-why-saliva-counts", size=(FULL, 2.15), kind="drawing",
        alt="Three pictures of saliva over enamel. In the first an arrow carries sugar and acid away. In the second a hydrogen carbonate ion takes a hydrogen ion, and water "
            "and carbon dioxide come out. In the third calcium and phosphate ions go down to the enamel.")
def saliva(c):
    page(c, FULL, 2.15)
    for k, (title, below) in enumerate((("1  it washes", "less sugar, less acid"), ("2  it takes up acid", "the pH comes back"), ("3  it brings ions", "the mineral comes back"))):
        x = 0.2 + 4.45 * k
        block(c, x, 0.75, x + 4.15, 1.5, "enamel")
        block(c, x, 1.5, x + 4.15, 4.6, "", WATER, 0.88)
        c.text((x + 0.05, 5.05), STRUT + title, pos="right", gap=0)
        c.text((x + 2.07, 0.35), STRUT + below)
    for p in ((0.9, 2.2), (1.7, 3.0), (2.2, 2.0), (1.1, 3.7)):
        c.path([(p[0] + 0.14 * a, p[1] + 0.14 * b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color="#B45309", width=0.8, fill=tint("#B45309", 0.6))
    ion(c, (1.55, 2.35), "H")
    ion(c, (2.35, 3.7), "H")
    c.arrow((2.6, 2.7), (4.1, 3.9), color=WATER, width=2.4)
    ion(c, (5.45, 3.9), "H")
    c.circle((7.2, 3.9), 0.52, color=ENAMEL, fill=tint(ENAMEL, 0.78), width=0.8)
    c.label((7.2, 3.9), r"\mathrm{HCO_3^-}", pos="center", size="footnotesize", tick=True)
    c.arrow((5.75, 3.9), (6.6, 3.9), width=1.0)
    c.arrow((6.7, 3.25), (6.7, 2.7), width=1.0)
    c.label((6.7, 2.3), r"\mathrm{H_2O + CO_2}", pos="center")
    for p, kind, d in (((10.0, 3.7), "Ca", 1.2), ((11.2, 3.3), "PO4", 0.7), ((12.4, 3.8), "Ca", 1.3)):
        ion(c, p, kind)
        c.arrow((p[0], p[1] - 0.45), (p[0], p[1] - 0.45 - d), width=1.0)
