"""F3, Chapter 12, fig:awt-table-changes. An older entry of the table on the interval of today, for five elements. The entries
of 1999 for H, C and Cl are printed in refs/usgsranges2002.yaml, those of 2013 for Ar and Pb in refs/nistisotopes2015.yaml."""

from _f3_12 import MEAN, OTHER, WEIGHT, tint

from chb.figlib import WIDE, figure

OLD = {"H": (1.00794, 0.00007, "1.00794(7)", 1999), "C": (12.0107, 0.0008, "12.0107(8)", 1999),
       "Cl": (35.453, 0.002, "35.453(2)", 1999), "Ar": (39.948, 0.001, "39.948(1)", 2013), "Pb": (207.2, 0.1, "207.2(1)", 2013)}
NOW = {s: tuple(float(v) for v in WEIGHT[s]["interval"]) for s in OLD}
GROWN = {s: (NOW[s][1] - NOW[s][0]) / (2 * OLD[s][1]) for s in OLD}
assert all(NOW[s][0] < v - u and v + u < NOW[s][1] for s, (v, u, _, _) in OLD.items())
assert [f"{GROWN[s]:.1f}" for s in ("H", "C", "Cl", "Pb")] == ["1.9", "1.2", "2.8", "9.0"] and 85 < GROWN["Ar"] < 86


@figure("f3-12-table-changes", size=(WIDE, 2.5), kind="graph",
        alt="Five bars of equal length, one for the interval of today of hydrogen, carbon, chlorine, argon and lead. On each a "
            "short dark block shows the older entry with its plus and minus: half of the bar for hydrogen, most of it for "
            "carbon, a third for chlorine, a thin line for argon and a ninth for lead.")
def table_changes(c):
    x0, long, gap = 3.6, 7.0, 1.05
    for k, (s, (v, u, words, year)) in enumerate(OLD.items()):
        y, (lo, hi) = -gap * k, NOW[s]
        def x(a, lo=lo, hi=hi):
            return x0 + long * (a - lo) / (hi - lo)
        c.polygon([(x0, y - 0.2), (x0 + long, y - 0.2), (x0 + long, y + 0.2), (x0, y + 0.2)], fill=tint(MEAN, 0.8), color=MEAN, width=0.8)
        c.polygon([(x(v - u), y - 0.2), (x(v + u), y - 0.2), (x(v + u), y + 0.2), (x(v - u), y + 0.2)], fill=OTHER, color=OTHER, width=0.8)
        c.text((-0.9, y), s, pos="right", gap=0)
        c.text((0, y), words, pos="right", gap=0, color=OTHER)
        a, b = WEIGHT[s]["interval"]
        c.text((x0 + long + 0.2, y), f"[{a}, {b}]", pos="right", gap=0, color=MEAN)
    c.text((0, 0.65), "older entry", pos="right", gap=0, color=OTHER)
    c.text((x0 + long + 0.2, 0.65), "today", pos="right", gap=0, color=MEAN)
