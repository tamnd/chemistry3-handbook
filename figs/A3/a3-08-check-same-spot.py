"""A3, Chapter 8, fig:ppr-check-same. Three pairs of values with bars."""

from _a3_08 import FIRST, SECOND, page, plot, spot, words

from chb.figlib import FULL, figure

H = 2.6
ROWS = (("A", 0.42, 0.46, 0.02), ("B", 0.42, 0.50, 0.02), ("C", 0.42, 0.50, 0.03))


@figure("a3-08-check-same-spot", size=(FULL, H), kind="graph",
        alt="Three rows on a ruler of R_f from 0.36 to 0.56. Row A: 0.42 and 0.46, each with a standard deviation of 0.02. Row B: 0.42 and 0.50, each with 0.02. "
            "Row C: 0.42 and 0.50, each with 0.03.")
def pairs(c):
    page(c, FULL, H)
    f = plot(c, (3.0, 1.35, 12.8, 5.9), (0.36, 0.56), (0, 3), (0.36, 0.40, 0.44, 0.48, 0.52, 0.56), (), r"$R_\mathrm{f}$")
    for k, (name, a, b, s) in enumerate(ROWS):
        y = 2.5 - k
        for v, ink, off in ((a, FIRST, 0.15), (b, SECOND, -0.15)):
            p, q = spot(f, v - s, y + off), spot(f, v + s, y + off)
            c.segment(p, q, color=ink, width=1.6)
            for e in (p, q):
                c.segment((e[0], e[1] - 0.12), (e[0], e[1] + 0.12), color=ink, width=1.4)
            c.circle(spot(f, v, y + off), 0.12, fill=ink if ink == FIRST else "white", color=ink, width=1.4)
        z = spot(f, 0.36, y)[1]
        words(c, 0.4, z + 0.22, f"{name}: {a:.2f} and {b:.2f}", pos="right")
        words(c, 0.4, z - 0.22, f"each ± {s:.2f}", "mutedtext", "right")
