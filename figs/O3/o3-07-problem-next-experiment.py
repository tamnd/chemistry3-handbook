"""O3, Chapter 7, fig:ham-problem-next. Seven model points that bend downwards; all guests on the right side are in para."""

from _o3_07 import FULL, META, PARA, POINT, RATE_NAME, SIGMA_NAME, dot, figure, graph, lg, model, name, page, sigma

SEVEN = [("p", "OCH3"), ("p", "CH3"), ("m", "CH3"), ("", "H"), ("p", "Cl"), ("p", "CF3"), ("p", "NO2")]


def rule(x):
    return -lg((10 ** (-1.6 * x) + 0.08 * 10 ** (2.2 * x)) / 1.08)


@figure("o3-07-problem-next-experiment", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A model with seven points against sigma. They rise from para OCH3 over para CH3, meta CH3 and none to para Cl, and then they bend "
            "down over para CF3 to para NO2. Only one of the seven guests, CH3 at minus 0.07, is in meta.")
def next_experiment(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.3, 1.1, 13.0, 5.75), (-0.35, 0.95), (-0.75, 0.6), SIGMA_NAME, RATE_NAME, [-0.2, 0, 0.2, 0.4, 0.6, 0.8], [-0.5, 0, 0.5])
    for p, g in SEVEN:
        s = sigma(p, g)
        dot(c, f, s, rule(s), name(p, g), "right", colour=META if p == "m" else PARA if p else POINT, hollow=p == "p", r=0.1, gap=6)
    model(c, 13.0, 6.2)
