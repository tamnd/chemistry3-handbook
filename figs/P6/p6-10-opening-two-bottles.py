"""P6, Chapter 10, fig:vir-opening. Two bottles with the same pressure and temperature, and what is in them."""

from _p6_10 import ENERGY, FULL, GREY, R, STORE, WAY, arrow, bottle, disc, gauge, graph, measured, page, places, rows, words

from chb.figlib import figure


@figure("p6-10-opening-two-bottles", size=(FULL, 2.6), kind="drawing",
        alt="Two bottles with round shoulders, each with a gauge that shows 1 bar and with the words 150 kelvin. One holds "
            "neon as light discs, the other argon as full discs. Beside them stands an upright scale from 0.800 to 0.808 "
            "mole. The gas law is a line at 0.8018, neon is a dot just under it at 0.8015, and argon is a dot high over it at "
            "0.8074, 0.22 gram more.")
def fig(c):
    page(c, FULL, 2.6)
    one = {r["gas"] + r["T_K"]: 1e4 / float(r["V_cm3_mol"]) for r in rows("single.csv")}
    neon, argon, law = one["Ne150"], one["Ar150"], 10 / (R * 1.5)
    assert (f"{neon:.4f}", f"{argon:.4f}", f"{law:.4f}") == ("0.8015", "0.8074", "0.8018") and f"{39.95 * (argon - law):.2f}" == "0.22"
    for x, name, seed, light in ((0.5, "neon", 3, True), (3.9, "argon", 5, False)):
        m, top = bottle(c, x, 1.0, 2.5, 3.7, fill=STORE)
        gauge(c, m, top + 0.55, 0.5, 0.25, "1 bar")
        for p in places(seed, 28, x + 0.25, 1.25, x + 2.25, 4.25, 0.36):
            disc(c, *p, r=0.1 if light else 0.13, color=ENERGY if light else WAY, light=light)
        words(c, m, 0.55, f"{name}, 150 K")
    f = graph(c, (9.0, 0.9, 9.6, 5.3), (0, 1), (0.8, 0.808), (), (0.8, 0.802, 0.804, 0.806, 0.808), "", "")
    words(c, 7.6, 5.95, "amount in 10 litres / mol", pos="right")
    c.segment(f(0, law), f(2.4, law), color=GREY, width=1.2, dash="dashed")
    words(c, 10.6, f(0, law)[1] + 0.02, "gas law: 0.8018", pos="right", color=GREY)
    measured(c, [f(0.5, neon), f(0.5, argon)], r=0.1)
    words(c, 9.75, f(0, neon)[1] - 0.42, "neon: 0.8015", pos="right")
    words(c, 9.75, f(0, argon)[1] - 0.1, "argon: 0.8074", pos="right")
    arrow(c, f(2.0, law + 0.0003), f(2.0, argon - 0.0009), color=WAY, width=1.4)
    words(c, 10.4, f(0, 0.8045)[1], "0.22 g more", pos="right", color=WAY)
