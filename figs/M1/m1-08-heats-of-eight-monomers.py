"""M1, Chapter 8, fig:cei-heats. The heat of growth of eight monomers, from the table of 1950."""

from _m1_08 import FULL, HEAT, ONE, TWO, W, dot, drops, figure, graph, heats, page, words

ISO = next(kj for name, kj, states in heats() if name == "isobutene" and states == "liquid to liquid")
ROWS = [("α-methylstyrene", HEAT["alpha-methylstyrene"]), ("2-methylpropene", [ISO]), ("methyl methacrylate", HEAT["methyl methacrylate"]),
        ("1,1-dichloroethene", HEAT["1.1-dichloroethene"]), ("propene", HEAT["propene"]), ("styrene", HEAT["styrene"][-1:]),
        ("methyl acrylate", HEAT["methyl acrylate"]), ("vinyl acetate", HEAT["vinyl acetate"])]
assert [v[0] for _, v in ROWS] == [36.8, 52.7, 54.4, 60.2, 69.0, 69.9, 78.2, 89.1]


@figure("m1-08-heats-of-eight-monomers", size=(FULL, 3.0), kind="graph",
        alt="Eight monomers in rows with a mark for the heat of growth. From the top: alpha-methylstyrene 36.8 and 42.3, 2-methylpropene 52.7, methyl methacrylate 54.4, 1,1-dichloroethene 60.2, propene 69.0, styrene 69.9, methyl acrylate 78.2, vinyl acetate 89.1. A dashed line stands at 83.")
def f(c):
    page(c, FULL, 3.0)
    box = (3.7, 1.1, W - 0.9, 7.0)
    g = graph(c, (30, 95), (0, 8.4), box, [30, 40, 50, 60, 70, 80, 90], [], "heat that is given off, kJ/mol")
    drops(c, g(83, 0), g(83, 8.4), "ink")
    words(c, *(g(83, 8.4) + (0, 0.3)), "the guess, 83", "ink")
    for k, (name, v) in enumerate(ROWS):
        y = 7.5 - k
        crowded = k < 4
        words(c, 3.5, g(30, y)[1], name, pos="left")
        c.segment(g(30, y), g(v[-1], y), color="muted", width=0.7)
        for t in v:
            dot(c, g(t, y), "open" if crowded else "full", TWO if crowded else ONE, 0.11)
        if name == "methyl acrylate":                       # its number would stand on the dashed line
            words(c, g(v[-1], y)[0] - 0.05, g(30, y)[1] + 0.33, f"{v[-1]:.1f}")
        else:
            words(c, g(v[-1], y)[0] + 0.25, g(30, y)[1], " and ".join(f"{t:.1f}" for t in v), "ink", "right")
