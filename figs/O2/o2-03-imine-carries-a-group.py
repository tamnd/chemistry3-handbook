"""O2, Chapter 3, fig:imi-carries. Pyridoxal phosphate takes the amino group of an amino acid by an imine, a move of its double bond, and water."""
# the drawings follow the records pyridoxal-phosphate and pyridoxamine-phosphate; the two imines stand between them

from _o2_03 import FILL, FULL, IN, OUT, ce, figure, general, mark, page, record, sign, tint, words

H = 3.6
B = 0.53
RING = "[CH3:1][C:2]1=[N:3][CH:4]=[C:5]([CH2:6][O:7][P:8](=[O:9])([O-:10])[O-:11])[C:12]({})=[C:15]1[OH:16]"
PLACES = {n + 1: tuple(p) for n, p in enumerate(record("pyridoxal-phosphate").xy)}
assert PLACES[13] == tuple(record("pyridoxamine-phosphate").xy[12])
PLACES[14] = (PLACES[13][0] - 0.866, PLACES[13][1] + 0.5)
u = PLACES[14]
ACID = {20: (u[0], u[1] + 1), 21: (u[0] + 0.866, u[1] + 1.5), 22: (u[0] + 1.732, u[1] + 1), 23: (u[0] + 0.866, u[1] + 2.5), 24: (u[0] - 0.866, u[1] + 1.5)}


def coenzyme(c, group, x, y, places=None, **kw):
    """The ring of the coenzyme with the atom 5 of its ring at (x, y)."""
    return general(c, RING.format(group), x, y, xy=PLACES | (places or {}), names={24: "R"}, bond=B, anchor=5, **kw)


@figure("o2-03-imine-carries-a-group", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four drawings, with a ring that has a phosphate group in each. First, the ring with an aldehyde group, and an amino acid beside it. They give "
            "the second: an imine with the double bond at the side of the ring. In the third the double bond is on the other side of nitrogen, at the "
            "carbon atom of the amino acid. Water gives the fourth: the ring with a CH2-NH2 group, and a keto acid.")
def carries(c):
    page(c, FULL, H)
    top, low = 6.15, 1.62
    # the aldehyde and the amino acid
    d, at = coenzyme(c, "[CH:13]=[O:14]", 1.8, top)
    mark(c, at(14), OUT, 0.2)
    words(c, 1.9, top - 1.2, "pyridoxal phosphate")
    words(c, 4.15, top + 0.7, "$+$")
    AA = {14: (0, 0), 20: (0, 1), 21: (0.866, 1.5), 22: (1.732, 1), 23: (0.866, 2.5), 24: (-0.866, 1.5)}
    d, at = general(c, "[NH2:14][CH:20]([CH3:24])[C:21](=[O:23])[O-:22]", 5.0, top + 0.3, xy=AA, names={24: "R"}, bond=B, anchor=14, h={14: "right"})
    mark(c, at(14), IN, 0.2)
    words(c, 5.2, top - 0.35, "amino acid")
    sign(c, 7.2, top + 0.7, "->", 1.0)
    words(c, 7.2, top + 0.35, "$-$ " + ce("H2O"), OUT)
    # the first imine
    for x, y, group, a, b in ((10.4, top, "[CH:13]=[N:14][CH:20]([CH3:24])[C:21](=[O:23])[O-:22]", 13, 14),
                              (1.8, low, "[CH2:13][N:14]=[C:20]([CH3:24])[C:21](=[O:23])[O-:22]", 14, 20)):
        d, at = coenzyme(c, group, x, y, ACID)
        c.segment(tuple(at(a)), tuple(at(b)), color=tint(IN, 0.68), width=11, layer=FILL)
    words(c, 9.3, top - 1.2, "the double bond is here,", pos="right")
    words(c, 9.3, top - 1.6, "and then it moves over", pos="right")
    c.path([(8.7, top - 0.75), (8.7, 4.5), (4.8, 4.5), (4.8, low + 2.2)], color="muted", width=1.0, arrow="->")
    words(c, 6.6, 4.8, "one proton leaves, one comes", "muted")
    # the amine and the keto acid
    sign(c, 5.2, low + 0.7, "->", 1.0)
    words(c, 5.2, low + 1.1, "$+$ " + ce("H2O"), OUT)
    d, at = coenzyme(c, "[CH2:13][NH2:14]", 8.0, low, h={14: "left"})
    mark(c, at(14), IN, 0.2)
    words(c, 8.1, low - 1.2, "pyridoxamine phosphate")
    words(c, 10.5, low + 0.7, "$+$")
    KA = {14: (0, 0), 20: (0, 1), 21: (0.866, 1.5), 22: (1.732, 1), 23: (0.866, 2.5), 24: (-0.866, 1.5)}
    d, at = general(c, "[O:14]=[C:20]([CH3:24])[C:21](=[O:23])[O-:22]", 11.8, low + 0.3, xy=KA, names={24: "R"}, bond=B, anchor=14)
    mark(c, at(14), OUT, 0.2)
    words(c, 12.0, low - 0.35, "keto acid")
