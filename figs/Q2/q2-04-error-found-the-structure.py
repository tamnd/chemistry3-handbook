"""Q2, Chapter 4, fig:min-error-structure. Two people with one molecule and two starts. The shapes are turns of the C-O bond of structures/ethanol.yaml."""
from _q2_04 import FULL, INK, STRUT, box, card, figure, lines, math, middle, np, page, pl, structure

ETHANOL = structure("structures/ethanol.yaml")


def ethanol(twist):
    from chb.figlib.models import mo
    xyz = np.array(mo.solid(ETHANOL)[1], float)
    a, o, h = xyz[1], xyz[2], xyz[8]
    k, t = (o - a) / np.linalg.norm(o - a), math.radians(twist)
    v = h - o
    xyz[8] = o + v * math.cos(t) + np.cross(k, v) * math.sin(t) + k * (k @ v) * (1 - math.cos(t))
    return xyz


@figure("q2-04-error-found-the-structure", size=(FULL, 2.6), kind="drawing",
        alt="Two people stand beside two cards. On the left card is ethanol with the hydrogen atom of its O-H group pointing away from the chain, on the right card the same molecule with this atom turned to the side. Both cards say, minimum found. Both people say, I have the structure.")
def drawing(c):
    page(c, FULL, 2.6)
    for x, side, twist in ((0.15, 1, 0), (13.31, -1, -120)):
        a, b = sorted((x + side * 1.75, x + side * 6.35))
        card(c, a, 0.4, b, 4.75, color=INK, width=0.9)
        middle(c, ETHANOL, 20, 12, 0.82, ((a + b) / 2, 3.05), xyz=ethanol(twist))
        c.text(((a + b) / 2, 1.3), STRUT + "minimum found", gap=0)
        c.text(((a + b) / 2, 0.8), STRUT + "all forces are zero", gap=0, color="muted")
        pl.person(c, (x + side * 0.75, 0.4), 2.9, arm=-20 if side > 0 else 200)
        lines(c, x + side * 3.0, 5.7, "“I have the structure.”")
        c.segment((x + side * 1.35, 5.35), (x + side * 0.95, 3.6), color="muted", width=0.8)
