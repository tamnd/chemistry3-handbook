"""P6, Chapter 12, fig:ups-bars. Two amounts of work, their share, and the same shares times the factor."""

from _p6_12 import D_A, ENERGY, FACTOR, FILL, FULL, GREY, MARK, SMALL, WAY, exp, graph, page, rect, upper, words

from chb.figlib import figure


@figure("p6-12-work-as-bars", size=(FULL, 2.7), kind="graph",
        alt="Left: two bars for the work 0 and 1 kT with the shares 0.731 and 0.269, and marks for the free energy at 0.186 and the "
        "mean at 0.269. Right: the same bars times the factor, 0.731 and 0.099, together 0.830.")
def f(c):
    page(c, FULL, 2.7)
    p = upper(1)
    for i, (s, v) in enumerate((("share of the tries", (1 - p, p)), ("share times factor", (1 - p, p * exp(-1))))):
        x = 1.2 + 6.7 * i
        g = graph(c, (x, 1.35, x + 5.2, 5.6), (-0.5, 1.5), (0, 0.95), (0, 1), (0, 0.5), "work in $kT$", s)
        for w in (0, 1):
            (x0, y0), (x1, y1) = g(w - 0.12, 0), g(w + 0.12, v[w])
            color = FACTOR if i else WAY
            if i and w:
                rect(c, x0, y0, x1, g(0, p)[1], color=GREY, width=0.7)
            rect(c, x0, y0, x1, y1, color=color, fill=color, k=0.55, layer=FILL)
            words(c, (x0 + x1) / 2, (g(0, p)[1] if i and w else y1) + 0.27, f"{v[w]:.3f}")
        if i == 0:
            c.segment(g(D_A, 0), g(D_A, 0.62), color=FACTOR, width=1.5, layer=MARK)
            words(c, *g(D_A + 0.03, 0.6), "$\\Delta A$ = 0.186", pos="right", size=SMALL, color=FACTOR)
            c.segment(g(p, 0), g(p, 0.44), color=ENERGY, width=1.5, layer=MARK)
            words(c, *g(p + 0.03, 0.43), "mean 0.269", pos="right", size=SMALL, color=ENERGY)
        else:
            words(c, *g(0.2, 0.62), "together 0.830", pos="right")
            words(c, *g(0.2, 0.52), "$-\\ln 0.830 = 0.186$", pos="right", size=SMALL, color=FACTOR)
