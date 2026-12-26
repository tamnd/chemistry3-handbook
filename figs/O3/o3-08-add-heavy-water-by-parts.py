"""O3, Chapter 8, fig:kie-parts. A model: the rate in mixtures of light and heavy water for one, two and three equal protons."""

from _o3_08 import GREY, HEAVY, LIGHT, by_parts, curve, figure, graph, model, page, say
W, H = 4.77, 2.95


@figure("o3-08-add-heavy-water-by-parts", size=(W, H), aspect="auto", kind="graph",
        alt="A model. The rate falls from 1 in light water to 0.34 in heavy water. For one proton the line is straight. For two it hangs down in the "
            "middle, and for three a little more. At one half the values are 0.67, 0.62 and 0.61.")
def parts(c):
    page(c, W, H)
    f = graph(c, (1.0, 1.1, 11.6, 6.6), (0, 1), (0.2, 1.05), "share $n$ of heavy water", "$k_n/k_0$", [0, 0.25, 0.5, 0.75, 1], [0.2, 0.4, 0.6, 0.8, 1],
              yd=1, xl=["$0$", "$0.25$", "$0.5$", "$0.75$", "$1$"])
    for m, dash, ink in ((1, "solid", LIGHT), (2, "dashed", "accent"), (3, "dash dot", HEAVY)):
        curve(c, f, lambda n, m=m: by_parts(n, m), 0, 1, ink, 1.4, dash)
        y = 6.0 - 0.5 * (m - 1)
        c.segment((6.6, y), (7.6, y), color=ink, width=1.4, dash=dash)
        say(c, 7.75, y, ("one proton: 0.67", "two protons: 0.62", "three protons: 0.61")[m - 1], pos="right")
    c.segment(tuple(f(0.5, 0.2)), tuple(f(0.5, by_parts(0.5, 1))), color=GREY, width=0.8, dash="dotted")
    model(c, 11.5, 7.05)
