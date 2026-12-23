"""A2, Chapter 5, fig:ifr-stiffer-by-oxygen. The lone pair of an oxygen atom between a C=O and a benzene ring, and the notes of three neighbours."""

from _a2_05 import FULL, INFRARED, WIDTH, benzene, formula, page, text

from chb.figlib import figure

H = 3.2
R, U = 0.866, 0.95


@figure("a2-05-stiffer-by-oxygen", size=(FULL, H), kind="structure",
        alt="An oxygen atom stands between a C=O at the left and a benzene ring at the right. Two bent arrows go from its lone pair, one to each side. Below, an axis with three marks: a chain at 1715, an oxygen with a chain at 1735, and an oxygen with a ring from 1770 to 1780.")
def stiffer(c):
    page(c, FULL, H)
    x, y = 6.7, 5.55
    formula(c, (x, y), [(0, 0, "O", 0.22), (-R, -0.5), (-2 * R, 0), (R, -0.5)], [(0, 1), (1, 2), (0, 3)], unit=U)
    formula(c, (x, y), [(-R, -0.5), (-R, -1.5, "O", 0.22)], [(0, 1, 2)], unit=U, color=INFRARED, width=1.8)
    benzene(c, (x + 2 * R * U, y - U), unit=U)
    for d in (-0.09, 0.09):
        c.circle((x + d, y + 0.3), 0.045, n=20, color=None, fill="ink")
    for s in (-1, 1):
        c.path([(x + s * (0.18 + 0.62 * t), y + 0.38 + 1.35 * t * (1 - t) - 0.5 * t * t) for t in (k / 24 for k in range(25))], color="ink", width=1.1, arrow="->")
    text(c, x - 1.05, y + 0.72, "to the C=O", pos="left", size="small")
    text(c, x + 1.05, y + 0.72, "to the ring", pos="right", size="small")
    at = lambda v: 0.6 + (1790 - v) / 90 * (WIDTH - 1.2)
    line = 2.0
    c.segment((at(1790), line), (at(1700), line), width=0.7)
    for v in (1780, 1760, 1740, 1720, 1700):
        c.tick((at(v), line), (0, 1), length=5)
        text(c, at(v), line, str(v), pos="below", gap=4)
    text(c, WIDTH / 2, 0.72, "wavenumber of the C=O in cm$^{-1}$", size="small")
    for v, words in ((1715, "a chain"), (1735, "O with a chain"), (1775, "O with a ring")):
        text(c, at(v), line + 0.55, words, size="small", color=INFRARED)
    for v in (1715, 1735):
        c.circle((at(v), line), 0.09, n=30, color=INFRARED, fill=INFRARED)
    c.segment((at(1780), line), (at(1770), line), color=INFRARED, width=4.5)
