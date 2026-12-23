"""P3, Chapter 8, fig:fug-four-gases. phi of nitrogen, hydrogen, ammonia and carbon dioxide at 723 K from measured volumes."""

from _p3_08 import COL, TEX, dot, line, measured, page, physics, words

from chb.figlib import FULL, figure

T = 723.15


@figure("p3-08-phi-of-four-gases", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="phi of four gases at 723 K from 0 to 1000 bar. Nitrogen climbs to 1.57 and hydrogen to 1.31. Carbon dioxide stays near 1 up to 200 bar and reaches 1.22. Ammonia sinks "
            "slowly to 0.85. At 300 bar the points are at 1.14 for nitrogen, 1.09 for hydrogen, 1.02 for carbon dioxide and 0.92 for ammonia.")
def four(c):
    page(c, FULL, 3.1)
    f = physics.Frame(c, (0, 1000), (0.7, 1.6), box=(1.1, 1.1, 11.5, 6.9))
    f.axes("", "", "", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0.8, 1.0, 1.2, 1.4, 1.6), yticklabels=["0.8", "1.0", "1.2", "1.4", "1.6"])
    c.segment(tuple(f(0, 1)), tuple(f(1000, 1)), color="ink", width=1.0, dash="dashed")
    c.segment(tuple(f(300, 0.7)), tuple(f(300, 1.6)), color="muted", width=0.8, dash="dashed")
    want = {"N2": (1.14, 1.57), "H2": (1.09, 1.31), "CO2": (1.02, 1.22), "NH3": (0.92, 0.85)}
    for g, (at, end) in want.items():
        rows = [(p, q) for p, _, q in measured(g, T)]
        d = dict(rows)
        assert (round(d[300], 2), round(d[1000], 2)) == (at, end), (g, d[300], d[1000])
        line(c, f, rows, COL[g], 2.0)
        dot(c, f(300, d[300]), COL[g], 0.09)
        words(c, 11.65, f(0, d[1000])[1], TEX[g], COL[g], pos="right")
    words(c, f(300, 0)[0] + 0.12, 6.65, "300 bar", "mutedtext", pos="right")
    words(c, 0.1, 7.4, r"$\phi$", "mutedtext", pos="right")
    words(c, 6.3, 0.35, "pressure in bar")
