"""P1, Chapter 6, fig:orb-dye-colour-from-a-box. Four dyes with a chain of growing length: the wavelength that each takes up
most strongly (Table 7.1 of lakehead2013) and the one that an electron in a box would take up. The box is the chain between
the two nitrogen atoms and one bond more at each end, with 139 pm for a bond; the electrons are paired, two in each level."""

import math

from _p1_05 import colour
from _p1_06 import HC, NEG, SHADE
from _p1_06b import box

from chb.figlib import FULL, figure

COLOURS = "real"   # the dots have the colour of the light that is taken up

MEASURED = (423, 557, 650, 758)
BOND = 0.139                                       # nm


def computed(n):
    """The wavelength in nm for a dye with n pieces CH=CH more: p = 3 + 2n carbon atoms between the nitrogen atoms."""
    electrons = 6 + 2 * n
    length = electrons * BOND
    top = electrons // 2
    return HC / (box(top + 1, length) - box(top, length))


assert [round(computed(n)) for n in range(4)] == [328, 453, 579, 706]
assert [round(m - computed(n)) for n, m in enumerate(MEASURED)] == [95, 104, 71, 52]


@figure("p1-06-dye-colour-from-a-box", size=(FULL, 2.45), kind="graph",
        alt="Four rows, one for each dye. On the left the chain of carbon atoms between two nitrogen atoms, longer from row "
            "to row, with 6, 8, 10 and 12 electrons. On the right a scale of wavelengths from 300 to 800 nanometres. The "
            "measured dots lie at 423, 557, 650 and 758 and have the colour of that light: violet, green, red and a last "
            "red at the edge of sight. The open circles of the box lie at 328, 453, 579 and 706. Both rows move to longer "
            "waves with the longer chain, and the open circles are always behind.")
def dye_colour(c):
    b, dx, dy = 0.42, 0.42 * math.cos(math.radians(30)), 0.42 * math.sin(math.radians(30))
    x0, x1 = 6.0, 13.0

    def at(w):
        return x0 + (x1 - x0) * (w - 300) / 500

    rows = [4.5 - 1.05 * n for n in range(4)]
    for t in range(300, 801, 100):
        c.segment((at(t), 0.65), (at(t), 5.0), color="#D5D9E0", width=0.5)
        c.text((at(t), 0.65), str(t), pos="below", gap=4, size="footnotesize")
    c.segment((x0, 0.65), (x1, 0.65), color="ink", width=0.7)
    c.text(((x0 + x1) / 2, 0.2), "wavelength in nm", pos="below", gap=3)
    for n, y in enumerate(rows):
        atoms = 5 + 2 * n
        left = 2.15 - dx * (atoms - 1) / 2
        pts = [(left + dx * i, y + (dy if i % 2 else 0) - dy / 2) for i in range(atoms)]
        for i in range(atoms - 1):
            p, q = pts[i], pts[i + 1]
            cut0, cut1 = (0.38 if i == 0 else 0), (0.38 if i == atoms - 2 else 0)
            c.segment((p[0] + (q[0] - p[0]) * cut0, p[1] + (q[1] - p[1]) * cut0),
                      (q[0] - (q[0] - p[0]) * cut1, q[1] - (q[1] - p[1]) * cut1), color="ink", width=1.3)
        for p in (pts[0], pts[-1]):
            c.text(p, "N", pos="center", gap=0, color=NEG)
        c.text((4.05, y), f"{6 + 2 * n} electrons", pos="right", gap=3, size="footnotesize")
        w, m = computed(n), MEASURED[n]
        c.arrow((at(w) + 0.1, y), (at(m) - 0.13, y), color=SHADE, width=0.6)
        c.circle((at(w), y), 0.1, color="ink", width=1.0, fill="white")
        c.circle((at(m), y), 0.13, color="ink", width=0.6, fill=colour(min(m, 735)))
    c.text((at(computed(0)), rows[0]), "box", pos="above", gap=6, size="footnotesize")
    c.text((at(MEASURED[0]), rows[0]), "measured", pos="above", gap=6, size="footnotesize")
