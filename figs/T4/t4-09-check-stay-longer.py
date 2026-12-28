"""T4, Chapter 9, fig:crk-check-stay-longer. A check question: the ethene from one tube against the time, with three ends of the tube."""

from _t4_09 import GOOD, dot, figure, graph, run, words

W, H = 4.77, 2.3
ROWS = run(850, 0.7)
at = lambda t: min(ROWS, key=lambda r: abs(r[0] - t))                                            # noqa: E731
PLACES = {"A": 0.13, "B": max(ROWS, key=lambda r: r[2])[0], "C": 0.52}


@figure("t4-09-check-stay-longer", size=(W, H), aspect="auto", kind="graph",
        alt="A curve of the ethene from one tube against the time. It climbs, has a top and falls slowly. A lies on the climb, B on the top and C on the "
            "falling part.")
def views(c):
    c.view(0, 2.54 * W, 0, 2.54 * H)
    g = graph(c, (1.0, 1.0, 11.6, 5.0), (0, 0.7), (0, 0.9), [], [], "time in the tube", "ethene that comes out", low=0.45)
    c.path([g(r[0], r[2]) for r in ROWS[::20]], color=GOOD, width=2.0)
    for name, t in PLACES.items():
        p = g(t, at(t)[2])
        dot(c, *p, colour=GOOD)
        words(c, p[0] - (0.25 if name == "A" else 0), p[1] + (0.25 if name == "A" else 0.4), name)
