"""Q2, Chapter 1, fig:pln-three-shapes. The straight shape of ethanol and the two bent ones, as models and along the C-O bond."""
from _q2_01 import ETHANOL, FORCE, FULL, STRUT, ethanol, figure, lines, math, middle, np, page


@figure("q2-01-one-shape-of-three", size=(FULL, 2.9), kind="molecule-3d",
        alt="Three models of ethanol side by side, and under each one a round drawing that looks along the bond from oxygen to carbon. In the middle, the straight shape: the hydrogen atom of the O-H group points away from the CH3 group. "
            "Left and right, the bent shapes: this hydrogen atom stands beside the CH3 group, once on the left and once on the right. Orange rings mark the hydrogen atom that moves.")
def three(c):
    page(c, FULL, 2.9)
    def which(twist):                     # -1 left, 1 right, 0 straight, for an eye that looks from oxygen to carbon with CH3 on top
        xyz = ethanol(twist)
        away, up, h = xyz[1] - xyz[2], xyz[0] - xyz[1], xyz[8] - xyz[2]
        return round(float(np.cross(away, up) @ h) / 2.0)
    for x, twist, side, words in ((2.2, -120, -1, "bent to the left"), (6.73, 0, 0, "straight"), (11.25, 120, 1, "bent to the right")):
        assert which(twist) == side, (twist, which(twist))
        places = middle(c, ETHANOL, -28, 22, 0.62, (x, 5.7), ethanol(twist))
        c.circle(places[8], 0.21, color=FORCE, width=1.4)
        lines(c, x, 0.4, words)
        # along the bond: oxygen in front, the carbon atom behind it as a ring
        y, r = 2.35, 0.55
        for a, name in ((90, r"CH$_3$"), (210, "H"), (330, "H")):
            d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            c.segment((x, y) + r * d, (x, y) + 0.95 * d, width=1.3)
            c.text((x, y) + (1.2 if a == 90 else 1.12) * d, STRUT + name)
        c.circle((x, y), r, color="ink", fill="white", width=1.2)
        a = {0: 270, -1: 150, 1: 30}[side]
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.segment((x, y), (x, y) + 0.95 * d, color=FORCE, width=1.8)
        c.circle((x, y), 0.09, color=None, fill="#BE123C")
        c.text((x, y) + 1.12 * d, STRUT + "H", color=FORCE)
