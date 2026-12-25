"""M1, Chapter 13, fig:hrd-share-from-density. The share of crystals of polyethylene against its density, with the two samples of SRM 1475."""

from _m1_13 import CRYSTAL, ONE, dot, graph, page, share, words

from chb.figlib import FULL, figure


assert [round(100 * share(r, 0.855, 1.000)) for r in (0.954, 0.978)] == [72, 87]


@figure("m1-13-share-from-density", size=(FULL, 2.8), kind="graph",
        alt="The share of crystals from 0 to 100 percent against the density from 0.855 to 1.000 grams per cubic centimetre. The line rises and is nearly straight. Circles at 0.954 with 72 percent and "
            "at 0.978 with 87 percent.")
def density(c):
    page(c, FULL, 2.8)
    f = graph(c, (0.855, 1.0), (0, 100), (1.3, 1.3, 13.0, 6.2), [0.86, 0.88, 0.90, 0.92, 0.94, 0.96, 0.98, 1.0], [0, 25, 50, 75, 100], "density, g/cm³", "share of crystals, percent",
              xl=["0.86", "0.88", "0.90", "0.92", "0.94", "0.96", "0.98", "1.00"], down=0.95)
    f.curve(lambda r: 100 * share(r, 0.855, 1.0), 0.855, 1.0, color=CRYSTAL, width=1.8, n=200)
    for r, t in ((0.954, "as it came"), (0.978, "cooled slowly")):
        p = f(r, 100 * share(r, 0.855, 1.0))
        c.segment(p, (p[0], f(0.855, 0)[1]), color="muted", width=0.8, dash="dashed")
        dot(c, p, "circle", ONE, r=0.12)
        words(c, p[0] - 0.25, p[1] + 0.25, f"{t}: {round(100 * share(r, 0.855, 1.0))}", ONE, "left")
