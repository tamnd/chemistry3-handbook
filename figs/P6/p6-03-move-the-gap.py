"""P6, Chapter 3, fig:prt-move-the-gap. Sum, energy and heat capacity for three gaps, the still picture of the moving figure."""

from _p6_03 import FACTOR, FULL, MANY, SMALL, WAY, graph, mole, page, words

from chb.figlib import figure


@figure("p6-03-move-the-gap", size=(FULL, 2.7), kind="graph",
        alt="Three graphs against the temperature from 0 to 400 K, each with three curves for the gaps 0.5, 1 and "
            "2 kJ/mol. The sum climbs from one towards two. The energy climbs towards half the gap. The heat "
            "capacity has a hump of the same height each time, at 25, 50 and 100 K.")
def f(c):
    page(c, FULL, 2.7)
    gaps = ((500, WAY, "solid", "0.5"), (1000, FACTOR, "dashed", "1"), (2000, MANY, "dotted", "2"))
    for i, (name, k, yr, yt) in enumerate((("sum $q$", 0, (0.9, 2.02), (1, 2)), ("energy / (J/mol)", 2, (0, 800), (0, 250, 500)),
                                           ("heat cap. / (J/(K mol))", 3, (0, 4.1), (0, 2, 3.65)))):
        x = 1.05 + 4.45 * i
        f = graph(c, (x, 1.35, x + 3.2, 5.6), (0, 400), yr, (0, 200, 400), yt, "", name, grid=True)
        for gap, color, dash, _ in gaps:
            f.curve(lambda t: mole(t, gap)[k] if t > gap / 200 else (1 if k == 0 else 0), 0, 400, color=color, width=1.4, dash=dash)
            if k == 3:
                top = max(range(5, 200), key=lambda t: mole(t, gap)[3])
                assert abs(top - 0.0501 * gap) < 1.1 and abs(mole(top, gap)[3] - 3.65) < 0.006
        words(c, x + 1.6, 0.68, "$T$ / K")
    for j, (_, color, dash, s) in enumerate(gaps):
        x = 1.3 + 4.0 * j
        c.segment((x, 0.25), (x + 0.9, 0.25), color=color, width=1.4, dash=dash)
        words(c, x + 1.05, 0.25, f"gap {s} kJ/mol", pos="right", color=color, size=SMALL)
