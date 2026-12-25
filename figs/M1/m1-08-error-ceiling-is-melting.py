"""M1, Chapter 8, fig:cei-error-melting. Softening or melting, and the ceiling, for three plastics."""

from _m1_08 import CEILING, FULL, GLASS, HOT, MELTING, ONE, W, dot, figure, graph, page, words

ROWS = (("polystyrene", GLASS["PS"][0], "soft", CEILING["styrene"]), ("acrylic glass", GLASS["PMMA"][0], "soft", CEILING["methyl methacrylate"]),
        ("polyethylene", MELTING["HDPE"][0], "melts", CEILING["ethene"]))
assert [(a, b) for _, a, _, b in ROWS] == [(95, 395), (105, 198), (132, 610)]


@figure("m1-08-error-ceiling-is-melting", size=(FULL, 2.1), kind="graph",
        alt="Three rows on one scale of temperature. Polystyrene gets soft at 95 and its monomer has the ceiling 395 degrees Celsius. Acrylic glass: soft at 105, ceiling 198. Polyethylene: melts at 132, ceiling 610.")
def f(c):
    page(c, FULL, 2.1)
    g = graph(c, (0, 700), (0, 3), (2.7, 1.15, W - 0.5, 5.0), list(range(0, 701, 100)), [], "temperature, °C")
    for k, (name, a, how, b) in enumerate(ROWS):
        y = 2.4 - 0.93 * k
        words(c, 2.5, g(0, y)[1], name, pos="left")
        c.segment(g(a, y), g(b, y), color="muted", width=0.8, dash="dashed")
        dot(c, g(a, y), "square", ONE, 0.1)
        dot(c, g(b, y), "open", HOT, 0.12)
        side = 0.4 if b < 300 else 0                         # the two marks of acrylic glass are close
        words(c, *(g(a, y) + (-side, 0.38)), f"{how}, {a}", ONE)
        words(c, *(g(b, y) + (side, 0.38)), f"ceiling, {b}", HOT)
