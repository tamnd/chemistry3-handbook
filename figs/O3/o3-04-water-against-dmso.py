"""O3, Chapter 4, fig:sup-water-dmso. The eleven acids of the table, with the number in DMSO against the number in water."""

from _o3_04 import DMSO, GREY, POOR, RICH, page, pka, words

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

H = 3.4
# name, words, colour, place of the words from the point
ACIDS = (("methanol", "methanol", RICH, (-0.15, -0.05), "left"), ("ethanol", "ethanol", RICH, (0.15, 0.1), "right"),
         ("trifluoroethanol", "trifluoroethanol", RICH, (-0.15, 0.1), "left"), ("phenol", "phenol", RICH, (-0.15, 0.1), "left"),
         ("acetic acid", "acetic acid", RICH, (-0.1, 0.27), "center"), ("benzoic acid", "benzoic acid", RICH, (-0.15, 0.0), "left"),
         ("4-nitrophenol", "4-nitrophenol", DMSO, (0.15, 0.2), "right"), ("benzenethiol", "benzenethiol", DMSO, (0.3, -0.33), "left"),
         ("cyclopentadiene", "cyclopentadiene", DMSO, (-0.15, 0.0), "left"), ("ammonium ion", "ammonium ion", POOR, (0.12, -0.52), "right"),
         ("anilinium ion", "anilinium ion", POOR, (0.17, -0.1), "right"))


@figure("o3-04-water-against-dmso", size=(FULL, H), kind="graph",
        alt="Eleven points: pKa in DMSO against pKa in water, with a thin line of equal numbers. Methanol, ethanol and trifluoroethanol stand 11 to 14 units above the line, "
            "phenol, acetic acid and benzoic acid 7 to 8, 4-nitrophenol, benzenethiol and cyclopentadiene 3 to 4, and the two cations on the line.")
def points(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 20), (0, 32), box=(1.4, 1.1, 12.6, 7.9))
    f.axes("", "", xticks=range(0, 21, 4), yticks=range(0, 33, 8), grid=True)
    words(c, 7.0, 0.3, r"$\mathrm{p}K_\mathrm{a}$ in water")
    words(c, 1.5, 8.3, r"$\mathrm{p}K_\mathrm{a}$(DMSO)", pos="right")
    f.curve(lambda x: x, 0, 20, color=GREY, width=0.8)
    words(c, *f.pts([18.6], [16.0])[0], "equal", GREY)
    for name, text, ink, (dx, dy), pos in ACIDS:
        x, y = f.pts([pka(name)], [pka(name, "dmso")])[0]
        c.circle((x, y), 0.08, fill=ink, color=ink, width=0.6)
        words(c, x + dx, y + dy, text, ink, pos)
    x, y = f.pts([pka("methanol")], [pka("methanol")])[0]
    _, top = f.pts([pka("methanol")], [pka("methanol", "dmso")])[0]
    c.arrow((x, y + 0.05), (x, top - 0.14), color=RICH, width=1.0, dash="dashed")
    words(c, x - 0.12, f.pts([0], [25.5])[0][1], "13.5 units", RICH, "left")
