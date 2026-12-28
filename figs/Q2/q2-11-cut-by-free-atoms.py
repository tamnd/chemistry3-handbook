"""Q2, Chapter 11, fig:chg-weights. The shares of the atoms by the rule of Hirshfeld along the CO line of methanol."""

from _q2_11 import BACK, FULL, GREY, HYBRID, LOW, MARK, atoms, graph, np, page, round_atoms, tint, words

from chb.figlib import figure


@figure("q2-11-cut-by-free-atoms", size=(FULL, 2.4), kind="graph",
        alt="Bands from 0 to 1 over the line through carbon and oxygen. The band of carbon fills nearly everything near carbon, the band of oxygen nearly everything near "
            "oxygen. The change between them is a slope and not a step. Hydrogen has a part left and right, away from the two nuclei.")
def fig(c):
    page(c, FULL, 2.4)
    o = 100 * next(p for s, p in atoms("methanol") if s == "O")[0]
    x = np.arange(-150, 301, 3.0)
    p = round_atoms("methanol", np.stack([x / 100, 0 * x, 0 * x], axis=-1))
    p = p / p.sum(axis=0)
    names = [s for s, _ in atoms("methanol")]
    share = {s: sum(p[i] for i, n in enumerate(names) if n == s) for s in "COH"}
    f = graph(c, (1.3, 1.25, 13.1, 5.2), (-150, 300), (0, 1), range(-100, 301, 100), [0, 0.5, 1], "place on the line, pm", "share of the density")
    low = 0 * x
    for s, color, k in (("C", GREY, 0.55), ("O", LOW, 0.6), ("H", HYBRID, 0.88)):
        high = low + share[s]
        c.path([*[f(u, v) for u, v in zip(x, low)], *[f(u, v) for u, v in zip(x[::-1], high[::-1])]], closed=True, color=None, fill=tint(color, k), layer=BACK)
        c.path([f(u, v) for u, v in zip(x, high)], color="ink", width=0.8)
        low = high
    for u, v, s in ((0, 0.45, "carbon"), (o + 15, 0.45, "oxygen"), (-112, 0.9, "hydrogen")):
        words(c, *f(u, v), s)
    for u in (0, o):
        c.circle(f(u, 0), 0.09, color=None, fill="ink", layer=MARK)
    i = int(np.argmin(np.abs(x - 0.55 * o)))
    assert 0.1 < share["O"][i] < 0.9
