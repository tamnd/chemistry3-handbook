"""F4, Chapter 13, fig:wor-natural. Vitamin C of an orange and vitamin C with the code E 300: one drawing and one key."""

from _f4_skel import skeleton
from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
KEY = "CIWBSHSKHKDKBQ-JLAZNSOCSA-N"


@figure("f4-13-additive-or-natural", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Left an orange cut in half, right a packet with the words vitamin C powder and E 300. An arrow goes from each to a skeletal "
            "formula of ascorbic acid. The two formulas are the same. Under both stands one key, " + KEY + ".")
def additive_or_natural(c):
    page(c, FULL, 2.2)
    c.fixed = 1.0
    c.circle((1.55, 3.7), 1.25, n=60, fill="#F59E0B", color="#B45309", width=1.0)
    c.circle((1.55, 3.7), 1.08, n=60, fill="#FEF3C7", color=None)
    from math import cos, pi, sin
    for k in range(9):
        a, b = 2 * pi * (k + 0.07) / 9, 2 * pi * (k + 0.93) / 9
        far = [(1.55 + 1.0 * cos(a + (b - a) * j / 8), 3.7 + 1.0 * sin(a + (b - a) * j / 8)) for j in range(9)]
        m = (a + b) / 2
        c.polygon([(1.55 + 0.14 * cos(m), 3.7 + 0.14 * sin(m)), *far], fill="#FDBA74", color="#F59E0B", width=0.6)
    c.text((1.55, 2.1), STRUT + "an orange")
    x = 10.95
    c.polygon([(x, 2.5), (x + 2.2, 2.5), (x + 2.2, 4.7), (x, 4.7)], fill="white", width=0.8)
    c.polygon([(x, 4.7), (x + 0.12, 4.92), (x + 2.08, 4.92), (x + 2.2, 4.7)], fill=tint(MARK, 0.6), width=0.8)
    c.polygon([(x, 3.95), (x + 2.2, 3.95), (x + 2.2, 4.7), (x, 4.7)], fill=tint(MARK, 0.84), width=0.6)
    c.text((x + 1.1, 4.32), STRUT + "vitamin C")
    c.text((x + 1.1, 3.5), STRUT + "powder")
    c.text((x + 1.1, 2.95), STRUT + r"\textbf{E 300}", color=COUNT)
    c.text((x + 1.1, 2.1), STRUT + "from a factory")
    mol = molecules.structure("structures/ascorbic-acid.yaml")
    for u in (4.8, 8.66):
        skeleton(c, mol, (u, 3.6), 0.5)
    c.arrow((2.9, 3.7), (3.2, 3.7), color="muted")
    c.arrow((10.85, 3.7), (10.5, 3.7), color="muted")
    c.label((6.73, 3.6), "=", pos="center", size="Large", color=MARK)
    for u in (4.8, 8.66):
        c.segment((u, 1.95), (6.73 + (u - 6.73) * 0.6, 1.25), color=MARK, width=1.0)
    c.rounded_rect(3.0, 0.4, 10.46, 1.2, 0.1, fill=tint(MARK, 0.86), color=MARK, width=1.0)
    c.text((6.73, 0.8), STRUT + KEY, color=MARK)
