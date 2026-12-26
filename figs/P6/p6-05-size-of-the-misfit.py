"""P6, Chapter 5, fig:stp-misfit. Computed less measured, in percent, for oxygen and carbon dioxide."""

from _p6_05 import DOUBT, ENERGY, FULL, GREY, SEEN_CO2, SEEN_O2, SMALL, TEX, WAY, graph, heat_of_co2, heat_of_o2, page, rect, words

from chb.figlib import figure


@figure("p6-05-size-of-the-misfit", size=(FULL, 2.7), kind="graph",
        alt="Two panels with a grey band from minus 0.15 to plus 0.15 percent. Oxygen: minus 0.11, 0.00 and minus 0.07. Carbon "
            "dioxide: plus 0.03, plus 0.05, minus 0.03 and minus 0.01. All seven points lie in the band.")
def f(c):
    page(c, FULL, 2.7)
    band = 100 * DOUBT
    for x0, x1, name, seen, fn, color, want in (
            (1.8, 6.9, "O2", SEEN_O2, heat_of_o2, WAY, (-0.11, 0.0, -0.07)),
            (8.0, 13.1, "CO2", SEEN_CO2, lambda t: sum(heat_of_co2(t)), ENERGY, (0.03, 0.05, -0.03, -0.01))):
        g = graph(c, (x0, 1.25, x1, 5.7), (230, 375), (-0.22, 0.22), [250, 300, 350], [-0.2, -0.1, 0, 0.1, 0.2] if x0 < 5 else [],
                  "$T$ / K", r"misfit / \%" if x0 < 5 else "")
        rect(c, *g(230, -band), *g(375, band), color=None, fill=GREY, k=0.82, width=0.0)
        c.segment(g(230, 0), g(375, 0), color=GREY, width=0.8)
        for (t, v), w in zip(seen, want):
            d = 100 * (fn(t) / v - 1)
            assert abs(d - w) < 0.0055, (t, d)
            c.circle(g(t, d), 0.1, color=color, fill=color, width=0.8)
            s = "0.00" if abs(w) < 0.005 else f"{w:+.2f}".replace("-", "−")
            words(c, g(t, d)[0], g(t, d)[1] + (-0.32 if w == -0.03 else 0.32), s, size=SMALL, color=color)
        words(c, (x0 + x1) / 2, 6.35, TEX[name], color=color)
    words(c, *g(303, 0.125), r"the doubt of the authors, 0.15 \%", size=SMALL, color=GREY)
