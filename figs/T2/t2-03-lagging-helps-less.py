"""T2, Chapter 3, fig:cdc-lagging-helps-less. The loss of 1 m of a pipe against the thickness of the foam."""

from _t2_03 import FULL, HEAT, MARK, figure, graph, page, pipe, says, ten, words


@figure("t2-03-lagging-helps-less", size=(FULL, 2.9), kind="graph",
        alt="A curve of the loss of a pipe against the thickness of the foam. It starts at 188 watts with no foam, has 65 at 1 centimetre, 43 at 2, 24 at 5, "
            "17 at 10 and 12 at 20 centimetres.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.4, 12.8, 6.2), (0, 20), (0, 200), [0, 5, 10, 15, 20], [0, 50, 100, 150, 200], "thickness of the foam in cm", "loss of 1 m of pipe in W")
    c.path([g(x / 10, pipe(x / 1000)) for x in range(201)], color=HEAT, width=2.0)
    for d, dx, dy in ((0, 0.35, 2), (1, 0.35, 9), (2, 0.35, 10), (5, 0.1, 15), (10, 0, 15), (20, -0.4, 15)):
        c.circle(g(d, pipe(d / 100)), 0.1, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        words(c, *g(d + dx, pipe(d / 100) + dy), f"{pipe(d / 100):.0f}", pos="right" if d < 5 else "center", colour=HEAT)
    # the saving of the first centimetre and of the ten centimetres from 10 to 20
    words(c, *g(5.3, 125), [f"The first centimetre saves {round(pipe(0)) - round(pipe(0.01))} W.", f"The last ten save {round(pipe(0.1)) - round(pipe(0.2))} W together."], pos="right")
    says(c, 13.2, 0.25, "computed")
