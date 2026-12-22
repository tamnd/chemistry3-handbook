"""P1, Chapter 10, fig:lew-thiocyanate-ruler. The two bonds of SCN- in a crystal beside bonds of known order.

CCCBDB (refs/nistgeometry2022): CH3SH, CS2, CH3NH2, HCN, and HNCS for both. The ion: refs/stephens1970.
"""

from _p1_10 import MARK

from chb.figlib import FULL, figure

ROWS = (("S to C", 162.8, (("single", "CH_3SH", 181.8), ("double", "CS_2", 155.4))),
        ("C to N", 115.3, (("single", "CH_3NH_2", 147.1), ("double", "HNCS", 120.7), ("triple", "HCN", 115.6))))


@figure("p1-10-thiocyanate-ruler", size=(FULL, 2.15), kind="graph",
        alt="Two number lines in picometres. Sulfur to carbon: a single bond in CH3SH 181.8, a double bond in CS2 155.4, "
            "the ion 162.8, nearer to the double one. Carbon to nitrogen: single in CH3NH2 147.1, double in HNCS 120.7, "
            "triple in HCN 115.6, the ion 115.3, like a triple one.")
def thiocyanate_ruler(c):
    c.aspect = "auto"
    c.view(103, 190, -0.2, 4.7)
    for y, (name, ion, known) in zip((3.1, 0.8), ROWS, strict=True):
        c.segment((110, y), (186, y), width=0.9)
        for t in range(110, 187, 10):
            c.tick((t, y), color="ink")
            c.text((t, y), str(t), pos="below", size="footnotesize", gap=5)
        c.text((108, y), name, pos="left", gap=0)
        for order, mol, d in known:
            c.point((d, y), color="ink", hollow=True, r=2.4)
            shift = 8.2 if mol == "HNCS" else -7.6 if mol == "HCN" else 0
            c.label((d + shift, y + 0.12), rf"\text{{{order}: }}\mathrm{{{mol}}}", pos="above", gap=3)
        c.point((ion, y), color=MARK, r=2.8)
        c.label((ion, y + 0.85), rf"\mathrm{{SCN^-}}:\, {ion}", pos="above", gap=1, color=MARK)
        c.segment((ion, y + 0.12), (ion, y + 0.85), color=MARK, width=0.8)
