"""O3, Chapter 4, fig:sup-idle-anion. A small anion and a large one on one scale. The places of the large one are computed here: four flat rings with
fluorine atoms round a boron atom, with usual lengths."""

from _o3_04 import RICH, ball, body, charge, cluster, math, np, page, words

from chb.figlib import FULL, figure

H = 3.3
RING = "c{0}c(F)c(F)c(F)c(F)c{0}F"


def large():
    out = [np.zeros(3)]
    for u in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        u = np.array(u) / math.sqrt(3)
        a = np.cross(u, (0, 0, 1))
        a /= np.linalg.norm(a)
        b = np.cross(u, a)
        w = math.cos(math.radians(40)) * a + math.sin(math.radians(40)) * b
        middle = (1.65 + 1.39) * u
        for k in range(6):
            d = math.cos(math.pi + k * math.pi / 3) * u + math.sin(math.pi + k * math.pi / 3) * w
            out.append(middle + 1.39 * d)
            if k:
                out.append(middle + (1.39 + 1.34) * d)
    return body("[B-](" + ")(".join(RING.format(n) for n in (1, 2, 3)) + ")" + RING.format(4), out)


@figure("o3-04-why-an-anion-that-does-nothing", size=(FULL, H), kind="molecule-3d",
        alt="On the left one small ball, a fluoride ion, with a minus. On the right, on the same scale, an ion with a boron atom in the middle and four rings that carry twenty "
            "fluorine atoms. It has one minus as well.")
def two(c):
    page(c, FULL, H)
    s = 0.56
    cluster(c, [ball("F-")], (2.2, 4.6), s)
    charge(c, 2.65, 5.0)
    words(c, 2.2, 1.0, "fluoride: one atom")
    words(c, 2.2, 0.5, "has the whole minus", RICH)
    cluster(c, [large()], (9.0, 4.75), s, 8, 8)
    charge(c, 12.6, 7.3, r=0.2, width=1.3)
    words(c, 9.0, 1.0, "45 atoms, 20 of them fluorine:")
    words(c, 9.0, 0.5, "each has a small share of one minus", RICH)
