"""P6, Chapter 11, fig:rdf-heat. g(r) of the model of argon at five temperatures (simulated)."""

from _p6_11 import ENERGY, FACTOR, FULL, MANY, MODEL, STATE, STORE, WAY, graph, one, page, through, top, words

from chb.figlib import figure


@figure("p6-11-heat-the-liquid", size=(FULL, 2.9), kind="graph",
        alt="Five curves against the distance from 0.3 to 1.2 nanometres. All have the first peak near 0.38, with a height of "
            "2.86 at 100 kelvin, then 2.67, 2.48, 2.29 and 2.14 at 140 kelvin. The valley behind it gets less deep and the "
            "second hill lower as the liquid gets warmer.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.1, 1.35, 11.2, 6.8), (0.3, 1.2), (0, 3), (0.4, 0.6, 0.8, 1.0, 1.2), (0, 1, 2, 3), "distance $r$ / nm", "$g(r)$")
    hues = (WAY, FACTOR, STORE, MANY, ENERGY)
    heights = []
    for T, color, dash, y in zip((100, 110, 120, 130, 140), hues, ("solid", "dashed", "solid", "dashed", "solid"), (6.2, 5.6, 5.0, 4.4, 3.8)):
        g = MODEL[f"liquid-{T}"]
        through(c, f, [q for q in g if q[0] > 0.3], color=color, width=1.8 if dash == "solid" else 1.4, dash=dash)
        heights.append(round(top(g, 0.3, 0.5)[1], 2))
        rho = STATE[f"liquid-{T}"]["atoms_per_nm3"]
        c.segment((6.4, y), (7.4, y), color=color, width=1.8 if dash == "solid" else 1.4, dash=dash)
        words(c, 7.6, y, f"{T} K:  {rho:.1f} atoms / nm³", pos="right", color=color)
    assert heights == [2.86, 2.67, 2.48, 2.29, 2.14]
    one(c, f)
