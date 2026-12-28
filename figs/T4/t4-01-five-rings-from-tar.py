"""T4, Chapter 1, Section 1. Five substances of the chapter, with their boiling points."""

from _t4_01 import FULL, MASS, NITROGEN, OXYGEN, arrow, figure, page, panel, ring, rings, words

H = 1.95


@figure("t4-01-five-rings-from-tar", size=(FULL, H), kind="structure",
        alt="Four structures under the title taken out of the tar: toluene, a ring with C H 3, boiling point 111; naphthalene, two joined rings, 218; phenol, a ring with O H, 182; benzene, a bare ring, 80. An arrow leads from benzene to a fifth structure under the title made in the works: aniline, a ring with N H 2, 184.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 10.05, 4.85, "taken out of the tar")
    panel(c, 11.05, 0.1, 13.35, 4.85, "made from it")
    y = 2.35
    ring(c, 1.35, y, 0.55, groups=[(0, r"$\mathrm{CH_3}$")])
    rings(c, 3.95, y, 2, 0.55)
    ring(c, 6.45, y, 0.55, groups=[(0, r"$\mathrm{OH}$")], group=OXYGEN)
    ring(c, 8.85, y, 0.55)
    ring(c, 12.2, y, 0.55, groups=[(0, r"$\mathrm{NH_2}$")], group=NITROGEN)
    for x, name, t in ((1.35, "toluene", 111), (3.95, "naphthalene", 218), (6.45, "phenol", 182), (8.85, "benzene", 80), (12.2, "aniline", 184)):
        words(c, x, 0.95, [name, f"{t} °C"])
    arrow(c, [(9.6, y), (11.5, y)], colour=MASS, width=1.6)
