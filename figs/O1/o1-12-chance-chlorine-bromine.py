"""O1, Chapter 12, fig:rad-chance. The place of the halogen in propane: by chance, with chlorine and with bromine."""

from _o1_12 import KIND, SHARES, page, tint, words

from chb.figlib import FULL, figure

H = 2.1


def inside(halogen):
    return next(float(r["percent"]) for r in SHARES if (r["alkane"], r["halogen"], r["place"], r["reference"]) == ("propane", halogen, "secondary", "reusch2023"))


@figure("o1-12-chance-chlorine-bromine", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three bars of 100 percent for propane. By chance: 75 percent outside, 25 percent inside. With chlorine: 45 outside, 55 inside. With "
            "bromine: 3 outside, 97 inside.")
def chance(c):
    page(c, FULL, H)
    x0, k = 2.6, 0.103
    for i, (name, v) in enumerate((("by chance", 25.0), ("chlorine", inside("chlorine")), ("bromine", inside("bromine")))):
        y, m = 3.85 - 1.05 * i, x0 + k * (100 - v)
        for a, b, kind, share in ((x0, m, "primary", 100 - v), (m, x0 + 100 * k, "secondary", v)):
            c.polygon([(a, y - 0.34), (b, y - 0.34), (b, y + 0.34), (a, y + 0.34)], fill=tint(KIND[kind], 0.6), color="ink", width=0.7)
            if share > 10:
                words(c, (a + b) / 2, y, "%.0f" % share)
        words(c, x0 - 0.25, y, name, pos="left")
        if v > 90:
            words(c, x0 + k * 1.5, y - 0.6, "%.0f" % (100 - v))
    words(c, x0, 4.75, "outside: on an end carbon", KIND["primary"], pos="right")
    words(c, x0 + 100 * k, 4.75, "inside: on the middle carbon", KIND["secondary"], pos="left")
    words(c, x0 + 50 * k, 0.45, "share of the product in percent")
