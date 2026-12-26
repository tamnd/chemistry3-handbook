"""O3, Chapter 7, fig:ham-problem-curved. The eight model chlorides, meta filled and para open."""

from _o3_07 import EIGHT, FULL, META, PARA, RATE_NAME, SIGMA_NAME, dot, figure, graph, model, name, page, sigma


@figure("o3-07-problem-curved-plot", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A model with eight points against sigma. Filled, meta: CH3 minus 0.07 and 0.25, OCH3 0.12 and minus 0.20, Cl 0.37 and minus 1.17, "
            "NO2 0.71 and minus 2.03. Open, para: OCH3 minus 0.27 and 2.38, CH3 minus 0.17 and 0.90, Cl 0.23 and minus 0.37, CF3 0.54 and "
            "minus 1.78.")
def curved(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.3, 1.1, 13.0, 6.25), (-0.35, 0.8), (-2.5, 2.8), SIGMA_NAME, RATE_NAME, [-0.2, 0, 0.2, 0.4, 0.6, 0.8], [-2, -1, 0, 1, 2], yd=0)
    for (p, g), v in EIGHT.items():
        dot(c, f, sigma(p, g), v, name(p, g), "above right" if g == "OCH3" else "above" if g == "NO2" else "right", colour=META if p == "m" else PARA, hollow=p == "p", r=0.1, gap=6)
    model(c, 13.0, 6.75)
