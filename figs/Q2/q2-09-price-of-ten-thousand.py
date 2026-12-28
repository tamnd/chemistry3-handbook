"""Q2, Chapter 9, fig:spr-price. The time for one energy with its slopes against the number of atoms."""

from _q2_09 import FIELD, FULL, GREY, HYBRID, SMALL, XTB, computed, field, graph, line_fit, log10, page, words

from chb.figlib import figure


@figure("q2-09-price-of-ten-thousand", size=(FULL, 3.2), kind="graph",
        alt="Both axes in powers of ten: the time for one energy in seconds against the number of atoms, for chains of carbon atoms. The points of "
            "B3LYP go from 7 seconds for 5 atoms to 166 seconds for 26. Those of GFN2-xTB go from 0.06 to 1.7 seconds, and those of MMFF94 stay "
            "below 0.02 seconds up to 770 atoms. Dashed lines go on to 10,000 atoms: about a year, some hours, and some seconds.")
def fig(c):
    page(c, FULL, 3.2)
    f = graph(c, (1.7, 1.5, 9.4, 6.9), (0.5, 4.2), (-5, 9), (), (), "number of atoms", "time for one energy / s")
    for x, a in ((1, "10"), (2, "100"), (3, "1000"), (4, "10,000")):
        words(c, f(x, 0)[0], 1.22, a, size=SMALL)
        c.segment(f(x, -5), f(x, 9), color=GREY, width=0.4)
    for y in (-4, -2, 0, 2, 4, 6, 8):
        words(c, 1.55, f(1, y)[1], f"$10^{{{y}}}$" if y else "1", pos="left", size=SMALL)
        c.segment(f(0.5, y), f(4.2, y), color=GREY, width=0.4)
    for name, hue, least, slope, ends, label in (("B3LYP/def2-SVP", HYBRID, 5, 2.0, (2e7, 4e7), "about a year"),
                                                 ("GFN2-xTB", XTB, 50, 2.2, (5e3, 2e4), "some hours"),
                                                 ("MMFF94", FIELD, 50, 1.9, (1.5, 4), "some seconds")):
        p = [(log10(float(r["atoms"])), log10(float(r["seconds_one_thread"]))) for r in field("times") if r["method"] == name]
        q = [a for a in p if a[0] >= log10(least) - 1e-9]
        k, b = line_fit(q)
        assert abs(k - slope) < 0.06 and ends[0] < 10 ** (4 * k + b) < ends[1], (name, k, 10 ** (4 * k + b))
        last = max(a[0] for a in p)
        c.segment(f(q[0][0], k * q[0][0] + b), f(last, k * last + b), color=hue, width=1.4)
        c.path([f(last, k * last + b), f(4, 4 * k + b)], color=hue, width=1.2, dash="dashed")
        computed(c, [f(*a) for a in p], color=hue)
        y = f(4, 4 * k + b)[1]
        words(c, 9.7, y + 0.24, name, pos="right", color=hue)
        words(c, 9.7, y - 0.24, label, pos="right", color=hue)
