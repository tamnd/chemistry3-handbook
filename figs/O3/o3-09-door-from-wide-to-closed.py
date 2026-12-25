"""O3, Chapter 9, fig:cuh-door-wide-to-closed. The ratio at the end against the constant of the door."""

from _o3_09 import A_INK, B_INK, PA, PB, at_the_end, computed, graph, math, model, page, say, shares

from chb.figlib import FULL, figure


@figure("o3-09-door-from-wide-to-closed", size=(FULL, 2.7), kind="graph",
        alt="A graph on powers of ten. The ratio P B to P A at the end against the constant of the door from 0.0001 to 100,000 per second. "
            "On the left it is flat at 0.1, the ratio of the shares. Between it rises through 1.1 at a door of 1 and 5.3 at a door of 10. "
            "On the right it is flat at 10, where the passes decide.")
def views(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.6, 1.35, 12.4, 5.7), (-4, 5), (-1.35, 1.35), r"constant of the door $k_\mathrm{d}$, $\mathrm{s^{-1}}$", PB + " : " + PA + " at the end", range(-4, 6), (-1, 0, 1),
              [r"10^{-4}", r"10^{-3}", "0.01", "0.1", "1", "10", "100", "1000", r"10^4", r"10^5"], ["0.1", "1", "10"])
    f.curve(lambda d: math.log10(at_the_end(10 ** d)), -4, 5, color="accent", width=1.8)
    for d in (1, 10, 100):
        p = f(math.log10(d), math.log10(at_the_end(d)))
        computed(c, *p, r=0.09)
        say(c, p[0] + 0.2, p[1] - 0.2, f"{at_the_end(d):.1f}", pos="right")
    for d, name, ink in ((0.1, "exit A", A_INK), (10, "exit B", B_INK)):
        x = f(math.log10(d), 0)[0]
        c.segment((x, f(0, -1.35)[1]), (x, f(0, 1.35)[1]), color=ink, width=1.0, dash="dashed")
        say(c, x - 0.12, f(0, 1.17)[1], name, pos="left", color=ink)
    say(c, f(-3.9, 0)[0], f(0, -0.72)[1], "the shares decide: 0.1", pos="right", color="accent")
    say(c, f(4.9, 0)[0], f(0, 1.17)[1], "the passes decide: 10", pos="left", color="accent")
    model(c, 13.3, 0.25)
