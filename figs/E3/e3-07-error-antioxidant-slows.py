"""E3, Chapter 7, fig:oil-error-slower. The wrong and the right picture of twice as much antioxidant."""

from _e3_07 import FULL, GREY, GUARD, WRONG, cross, figure, graph, hook, knee, page, words


@figure("e3-07-error-antioxidant-slows", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs with the same grey curve of an oil with one part of antioxidant. Left, crossed out, the curve for two parts "
            "leaves zero at once and rises half as steeply. Right, with a hook, the curve for two parts has the same slope and a "
            "lag twice as long.")
def slows(c):
    page(c, FULL, 2.6)
    for k in range(2):
        f = graph(c, (0, 10), (0, 10), (0.9 + 6.7 * k, 0.95, 6.0 + 6.7 * k, 5.5), [], [], "time", "hydroperoxide", down=0.5, grid=False)
        xs = [t / 20 for t in range(201)]
        for g, color, dash in ((lambda t: knee(t, 3, 0.05, 2.2, 0.12), GREY, "solid"), ((lambda t: 0.75 * t) if k == 0 else (lambda t: knee(t, 6, 0.05, 2.2, 0.12)), WRONG if k == 0 else GUARD, "solid")):
            ys = [g(t) for t in xs]
            n = sum(y <= 9.3 for y in ys)
            f.trace(xs[:n], ys[:n], color, 2.0, dash)
        words(c, *f.P((4.3, 8.0)), "once", color="mutedtext")
        words(c, *(f.P((8.3, 4.3)) if k == 0 else f.P((9.7, 3.6))), "twice", color=WRONG if k == 0 else GUARD)
    cross(c, 5.8, 6.0, 0.25)
    hook(c, 12.5, 6.0, 0.27)
