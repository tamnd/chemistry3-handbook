"""O1, Chapter 8, fig:sub-line. The constant of 2-bromopropane against the amount of base: a line that does not start at zero."""

from _o1_08 import CENTRE, IN, page, table, tint, words

from chb.figlib import FULL, figure

ROW = next(r for r in table("rates-1940", "bromides") if r["bromide"] == "2-bromopropane")
K, K2 = float(ROW["k1_1e-5_per_s"]), float(ROW["k2_1e-5_l_per_mol_s"])
assert round(K / K2, 3) == 0.05 and (K, K2) == (0.237, 4.75)


@figure("o1-08-line-with-an-intercept", size=(FULL, 2.7), kind="graph",
        alt="The constant against the amount of base from 0 to 0.2 mol/L. A straight line starts at 0.237 on the upright axis, not at zero, and rises to 1.19. A level band below "
            "0.237 is the part without the base, and the wedge above it is the part with the base. At 0.05 mol/L both parts are equal.")
def line_with_an_intercept(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 2.4, 9.6, 1.2, 6.1
    X, Y = lambda q: x0 + (x1 - x0) * q / 0.2, lambda k: y0 + (y1 - y0) * k / 1.25
    c.polygon([(X(0), Y(0)), (X(0.2), Y(0)), (X(0.2), Y(K)), (X(0), Y(K))], fill=tint(CENTRE, 0.65), color=None)
    c.polygon([(X(0), Y(K)), (X(0.2), Y(K)), (X(0.2), Y(K + 0.2 * K2))], fill=tint(IN, 0.75), color=None)
    c.segment((x0, y0), (x1 + 0.2, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1 + 0.2), color="ink", width=0.8)
    for q in (0, 0.05, 0.1, 0.15, 0.2):
        c.segment((X(q), y0), (X(q), y0 - 0.1), color="ink", width=0.8)
        c.text((X(q), y0 - 0.4), "$%g$" % q)
    for k in (0, 0.5, 1.0):
        c.segment((x0, Y(k)), (x0 - 0.1, Y(k)), color="ink", width=0.8)
        c.text((x0 - 0.2, Y(k)), "$%g$" % k, pos="left")
    c.path([(X(0), Y(K)), (X(0.2), Y(K + 0.2 * K2))], color="ink", width=1.6)
    c.path([(X(0.05), Y(0)), (X(0.05), Y(2 * K))], color="ink", width=0.8, dash="dashed")
    c.circle((X(0.05), Y(2 * K)), 0.09, fill="ink", color=None)
    c.circle((X(0), Y(K)), 0.09, fill=CENTRE, color=None)
    words(c, x0 - 0.2, Y(K), "0.237", CENTRE, "left")
    words(c, (x0 + x1) / 2, 0.25, "base in mol/L", "mutedtext")
    words(c, 0.3, y1 + 0.45, r"constant in $10^{-5}$ 1/s", "mutedtext", "right")
    words(c, X(0.125), Y(K / 2), "without the base", CENTRE)
    words(c, X(0.15), Y(0.55), "with the base", IN)
    words(c, X(0.05) - 0.15, Y(2 * K) + 0.45, "equal parts", "ink", "left")
    words(c, x1 + 0.3, Y(1.187), "slope 4.75", "ink", "right")
