"""P6, Chapter 5, fig:stp-turning-heat. The heat capacity of a turning line from the full sum."""

from _p6_05 import FULL, GREY, MANY, SMALL, graph, page, rotor, words

from chb.figlib import figure


@figure("p6-05-heat-of-turning", size=(FULL, 2.9), kind="graph",
        alt="The heat capacity is nearly zero up to 0.15 of the characteristic temperature, rises steeply, has 1.10 R at 0.81, "
            "falls to 1.01 at 2 and comes to 1 from above. A dashed line marks one R.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.3, 12.9, 6.6), (0, 3), (0, 1.3), [0, 0.5, 1, 1.5, 2, 2.5, 3], [0, 0.5, 1], r"$T/\theta_\mathrm{r}$",
              r"$C_\mathrm{rot}\,/\,R$")
    c.segment(g(0, 1), g(3, 1), color=GREY, width=0.9, dash="dashed")
    g.curve(lambda x: rotor(x)[2], 0.02, 3, color=MANY, width=1.8)
    best = max((rotor(i / 1000)[2], i / 1000) for i in range(700, 900))
    assert abs(best[1] - 0.807) < 0.002 and abs(best[0] - 1.098) < 5e-4
    for x, dx, dy, s, pos in ((0.2, 0.05, 0.08, "0.014 at 0.2", "right"), (0.5, 0.05, -0.02, "0.79 at 0.5", "right"),
                              (best[1], 0.0, 0.09, "1.10 at 0.81", "center")):
        v = rotor(x)[2]
        c.circle(g(x, v), 0.09, color=MANY, fill=MANY, width=0.8)
        words(c, *g(x + dx, v + dy), s, pos=pos, size=SMALL)
    words(c, *g(2.6, 1.09), "from above", size=SMALL, color=GREY)
    words(c, *g(2.9, 0.92), "one $R$", size=SMALL, color=GREY, pos="left")
