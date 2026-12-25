"""P6, Chapter 11, fig:rdf-parts. The measured curve of liquid argon and its parts."""

from _p6_11 import ARGON, ARGON_ERROR, BACK, FACTOR, FULL, STORE, graph, one, page, through, tint, words

from chb.figlib import figure


@figure("p6-11-parts-of-the-curve", size=(FULL, 3.0), kind="graph",
        alt="A curve against the distance from 0 to 1.6 nanometres. It is zero up to 0.32, has a peak of 3.13 at 0.364, a "
            "valley of 0.57 at 0.519, a second peak of 1.28 at 0.70, a valley at 0.85 and a third hill at 1.01. From 1.5 on "
            "it stays at one, the dashed line of chance.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.1, 1.35, 11.6, 6.9), (0, 1.6), (0, 3.5), (0, 0.4, 0.8, 1.2, 1.6), (0, 1, 2, 3), "distance $r$ / nm", "$g(r)$")
    band = [(x, v, e) for (x, v), (_, e) in zip(ARGON, ARGON_ERROR) if 0.3 <= x <= 1.6]
    c.path([f(x, v + e) for x, v, e in band] + [f(x, max(0, v - e)) for x, v, e in band[::-1]], closed=True, color=None, fill=tint(STORE, 0.6), layer=BACK)
    through(c, f, ARGON, color=FACTOR, width=1.8)
    one(c, f)
    for x, v, name, dx, dy, pos in ((0.16, 0, "zero", 0, 0.35, "center"), (0.364, 3.13, "first peak", 0.25, 0.1, "right"), (0.519, 0.57, "valley", 0, -0.35, "center"),
                                    (0.699, 1.28, "second peak", 0, 0.35, "center"), (1.012, 1.1, "third", 0, 0.35, "center"), (1.45, 1, "a liquid forgets", -0.2, -0.45, "center")):
        p = f(x, v)
        words(c, p[0] + dx, p[1] + dy, name, pos=pos)
