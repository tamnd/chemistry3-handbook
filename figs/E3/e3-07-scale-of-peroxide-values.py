"""E3, Chapter 7, fig:oil-scale. A scale of peroxide values with a few marks."""

from _e3_07 import BACK, FAT, FULL, GREY, GUARD, RAD, dot, figure, graph, lines, oil, page, tint, words


@figure("e3-07-scale-of-peroxide-values", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A line from 0 to 70 meq per kilogram. A green band goes from 0 to 10 for a fresh oil and a yellow band from 30 to 40 "
            "for the first rancid taste. A mark at 20 is the limit for extra virgin olive oil. Points mark a crude cottonseed oil "
            "at 59 and a sunflower oil in the light at 44.")
def scale(c):
    page(c, FULL, 2.1)
    f = graph(c, (0, 70), (0, 1), (0.7, 2.2, 12.8, 2.75), [0, 10, 20, 30, 40, 50, 60, 70], [], "peroxide value in meq/kg", grid=False)
    for a, b, color in ((0, 10, GUARD), (30, 40, FAT)):
        p, q = f.P((a, 0)), f.P((b, 1))
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(color, 0.6), color=None, layer=BACK)
    words(c, f.P((5, 0))[0], 3.15, "fresh")
    lines(c, f.P((35, 0))[0], 3.35, ("many notice", "the taste"))
    x = f.P((20, 0))[0]
    c.segment((x, 2.2), (x, 3.0), color=RAD, width=1.8)
    lines(c, x, 3.75, ("EU limit,", "extra virgin", "olive oil"))
    for v, top, rows in ((44, 4.1, ("sunflower oil", "in the light")), (59.31, 3.35, ("crude", "cottonseed oil"))):
        x = f.P((v, 0))[0]
        dot(c, (x, 2.47))
        if top > 4:
            c.segment((x, 2.6), (x, 3.75), color=GREY, width=0.7)
        lines(c, x, top + 0.1, rows)
