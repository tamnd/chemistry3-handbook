"""O1, Chapter 8, fig:sub-two-reasons. Left: branches at the carbon atom itself (Bateman, Cooper, Hughes and Ingold, 1940). Right: how many times slower than
bromomethane, as the part of the hill and the part of A (Dostrovsky and Hughes, 1946)."""

import math

from _o1_08 import IN, OUT, R, page, table, tint, words

from chb.figlib import FULL, figure

K2 = [float(r["k2_1e-5_l_per_mol_s"]) for r in table("rates-1940", "bromides")[:3]]
ROWS = {r["bromide"]: (float(r["a_l_per_mol_s"]), float(r["e_kcal_per_mol"]) * 4.184e3) for r in table("rates-1946", "arrhenius")}
T = 328.15
A0, E0 = ROWS["bromomethane"]
SPLIT = [(math.exp((e - E0) / (R * T)), A0 / a) for a, e in (ROWS[n] for n in ("bromoethane", "1-bromo-2-methylpropane", "1-bromo-2,2-dimethylpropane"))]
assert [round(K2[0] / K2[1]), round(K2[1] / K2[2])] == [13, 36]
assert [(round(h, 1), round(a, 1)) for h, a in SPLIT[:2]] == [(4.6, 3.4), (73.2, 7.6)]
assert (round(SPLIT[2][0], -3), round(SPLIT[2][1])) == (13000, 313)


@figure("o1-08-two-reasons-for-slow", size=(FULL, 2.6), kind="graph",
        alt="Left: three points on an axis with powers of ten, for bromomethane 0.0214, bromoethane 0.00171 and 2-bromopropane 0.0000475. Right: three pairs "
            "of numbers. Bromoethane: hill 4.6 times, meetings 3.4 times. 1-bromo-2-methylpropane: 73 and 7.6 times. 1-bromo-2,2-dimethylpropane: 13 000 and 313 times.")
def two_reasons(c):
    page(c, FULL, 2.6)
    words(c, 0.2, 6.2, "branches at the carbon atom", "ink", "right")
    x0, x1 = 0.5, 4.9
    X = lambda k: x0 + (x1 - x0) * (math.log10(k) + 5) / 4
    for n in range(-5, 0):
        c.segment((X(10.0 ** n), 1.2), (X(10.0 ** n), 5.4), color=tint("ink", 0.85), width=0.6)
        c.text((X(10.0 ** n), 0.85), "$10^{%d}$" % n)
    words(c, (x0 + x1) / 2, 0.25, r"$k_2$ in L/(mol s)", "mutedtext")
    for y, k, name, say in zip((4.6, 3.2, 1.8), K2, ("bromomethane", "bromoethane", "2-bromopropane"), ("none", "one", "two"), strict=True):
        c.segment((x0, y), (X(k * 1e-5), y), color=IN, width=1.0)
        c.circle((X(k * 1e-5), y), 0.13, fill=IN, color=None)
        c.polygon([(x0 + 0.02, y + 0.17), (x0 + 0.24 * len(name) - 0.1, y + 0.17), (x0 + 0.24 * len(name) - 0.1, y + 0.6), (x0 + 0.02, y + 0.6)], fill="white", color=None)
        words(c, x0 + 0.05, y + 0.38, name + ", " + say, "ink", "right")
    c.segment((5.75, 0.3), (5.75, 6.3), color="light", width=0.8)
    words(c, 6.1, 6.2, "how many times slower than bromomethane", "ink", "right")
    words(c, 6.3, 5.65, "the hill", OUT, "right")
    words(c, 7.9, 5.65, "the meetings", IN, "right")
    z0, z1 = 6.3, 12.9
    Z = lambda f: z0 + (z1 - z0) * math.log10(f) / 7
    for n in range(0, 8):
        c.segment((Z(10.0 ** n), 1.2), (Z(10.0 ** n), 5.4), color=tint("ink", 0.85), width=0.6)
        if n % 2 == 0:
            c.text((Z(10.0 ** n), 0.85), "$10^{%d}$" % n if n else "$1$")
    words(c, (z0 + z1) / 2, 0.25, "times slower", "mutedtext")
    for y, (h, a), name in zip((4.6, 3.2, 1.8), SPLIT, ("bromoethane", "1-bromo-2-methylpropane", "1-bromo-2,2-dimethylpropane"), strict=True):
        for p, q, colour, t in ((1, h, OUT, "hill"), (h, h * a, IN, "meetings")):
            c.polygon([(Z(p), y - 0.22), (Z(q), y - 0.22), (Z(q), y + 0.22), (Z(p), y + 0.22)], fill=colour, color="white", width=0.6)
            num = "%.1f" % (q / p) if q / p < 10 else "%d" % round(q / p) if q / p < 1000 else r"13\,000"
            c.text(((Z(p) + Z(q)) / 2, y), num, color="white")
        c.polygon([(z0 + 0.02, y + 0.26), (z0 + 0.2 * len(name), y + 0.26), (z0 + 0.2 * len(name), y + 0.66), (z0 + 0.02, y + 0.66)], fill="white", color=None)
        words(c, z0 + 0.05, y + 0.46, name, "ink", "right")
