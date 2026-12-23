"""P4, Chapter 12, fig:cro-liquids. The limit 8RT/(3 eta) at 25 °C for six liquids, both axes in powers of ten."""

from _p4_12 import WAY, FULL, frame, limit, math, page, tens

from chb.figlib import figure

LIQUIDS = (("hexane", 0.295, "above right"), ("methanol", 0.55, "above right"), ("water", 0.890, "below left"), ("ethanol", 1.07, "above right"),
           ("olive oil", 56, "above right"), ("glycerol", 1400, "above right"))


@figure("p4-12-limit-against-viscosity", size=(FULL, 2.75), kind="graph",
        alt="A straight falling line on two axes with powers of ten. Hexane, methanol, water and ethanol stand close together at the upper left, near ten "
            "to the tenth. Olive oil is two steps lower, and glycerol more than three steps lower.")
def liquids(c):
    page(c, FULL, 2.75)
    f = frame(c, (-1, 4), (6, 11), (1.7, 1.1, 12.7, 6.2))
    x, xl = tens(-1, 4)
    y, yl = tens(6, 11)
    f.axes(r"\eta", r"k_\mathrm{D}", r"mPa\,s", r"L/(mol\,s)", xticks=x, xticklabels=xl, yticks=y, yticklabels=yl)
    f.curve(lambda u: math.log10(limit(1e-3 * 10**u)), -1, 4, color=WAY, width=2.0)
    for name, eta, pos in LIQUIDS:
        f.point(math.log10(eta), math.log10(limit(1e-3 * eta)), color=WAY, r=2.6)
        c.text(tuple(f(math.log10(eta), math.log10(limit(1e-3 * eta)))), name, pos=pos, gap=9 if name == "hexane" else 4)
    assert [f"{limit(1e-3 * e):.1e}" for _, e, _ in LIQUIDS] == ["2.2e+10", "1.2e+10", "7.4e+09", "6.2e+09", "1.2e+08", "4.7e+06"]
