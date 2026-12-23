"""P4, Chapter 15, fig:clo-where-each-stood. The mixtures of both papers on a map with two logarithmic axes."""

from _p4_15 import FULL, HIDDEN, KERR, M0, NEW, OLD, PER, PER19, USED, frame, lines, math, page, peroxide

from chb.figlib import figure


@figure("p4-15-where-each-group-stood",
        size=(FULL, 2.9),
        aspect="auto",
        kind="map",
        alt="A map with the iodine atoms from 3 to 20 millimoles per litre and the peroxide from 3 to 300, both logarithmic. "
        "Slanting lines have one ratio each: 1, 10 and 30. The nine recipes of 2019 are dots at 91 millimoles per litre of "
        "peroxide, with ratios from 7 to 26. Three bars show the ranges of 2025: one at about 120, one that goes up from 33 to "
        "170, and one low bar near a ratio of 1. Two rings for the lab lie at 176 and 35. The dots and the upper bars cover the"
        " same ratios.")
def where_each_group_stood(c):
    page(c, FULL, 2.9)
    f = frame(c, (math.log10(3), math.log10(20)), (math.log10(3), math.log10(300)), (1.6, 1.2, 9.4, 6.4))
    lg = math.log10
    f.axes(
        "[\\mathrm{I}]",
        "[" + PER + "]",
        "",
        "",
        xticks=[lg(v) for v in (3, 5, 10, 20)],
        yticks=[lg(v) for v in (3, 10, 30, 100, 300)],
        xticklabels=["3", "5", "10", "20"],
        yticklabels=["3", "10", "30", "100", "300"],
    )
    c.text((5.5, 0.25), "iodine atoms in all, in mmol/L (peroxide too)", pos="center", color="muted")
    for r in (1, 10, 30):
        a, b = max(3, 3 / r), min(20, 300 / r)
        c.path([f(lg(a), lg(a * r)), f(lg(b), lg(b * r))], color=HIDDEN, width=0.8, dash="dashed")
    for x, r, words in ((15.0, 1, "ratio 1"), (15.0, 10, "10"), (3.6, 30, "30")):
        c.text(f(lg(x), lg(x * r) - 0.1), words, pos="right", gap=3, color=HIDDEN)
    for (x0, y0), (x1, y1) in (((4.0, 120), (12.0, 120)), ((7.0, 33), (7.0, 170)), ((6.1, 6.7), (12.0, 6.7))):
        c.path([f(lg(x0), lg(y0)), f(lg(x1), lg(y1))], color=NEW, width=5.0)
    for r in KERR:
        c.point(f(lg(r[2]), lg(PER19)), color=OLD, r=2.4)
    for v in (3.0, 0.6):
        c.point(f(lg(M0), lg(peroxide(v))), color=USED, hollow=True, r=2.6)
    c.point((10.4, 5.6), color=OLD, r=2.4)
    lines(c, 10.7, 5.6, "2019, nine recipes", "(five amounts", "of iodine)", color=OLD, step=0.5)
    c.path([(10.25, 3.6), (10.55, 3.6)], color=NEW, width=5.0)
    lines(c, 10.7, 3.6, "2025, three ranges", color=NEW, step=0.5)
    c.point((10.4, 2.6), color=USED, hollow=True, r=2.6)
    lines(c, 10.7, 2.6, "your two rows", color=USED, step=0.5)
