"""O3, Chapter 5, fig:hid-many-runs. Three runs on a logarithmic scale; six runs as six points on a line through zero."""

from _o3 import POINT, STRUT
from _o3_05 import INKS, graph, lg, math, model, page

from chb.figlib import FULL, figure


@figure("o3-05-many-runs-one-line", size=(FULL, 2.3), kind="graph",
        alt="Two graphs. Left: three falling straight lines on a logarithmic scale for 0.040, 0.080 and 0.120 mol per litre of B. Right: six points on a line through zero with the slope 0.040.")
def views(c):
    page(c, FULL, 2.3)
    k2, a0, bs = 0.040, 1.0, (0.020, 0.040, 0.060, 0.080, 0.100, 0.120)
    f = graph(c, (1.25, 1.35, 5.9, 4.75), (0, 600), (-1.4, 0), "time, s", "part of A that is left", (0, 200, 400, 600),
              (-1.301, -1, lg(0.2), lg(0.5), 0), None, ["0.05", "0.1", "0.2", "0.5", "1"])
    for b, colour, dash in ((0.040, INKS[0], "solid"), (0.080, INKS[1], "dashed"), (0.120, INKS[2], "dash dot")):
        end = min(600, 1.4 * math.log(10) / (k2 * b))
        f.curve(([0, end], [lg(a0), -k2 * b * end / math.log(10)]), color=colour, dash=dash, width=1.4)
    c.text((6.0, f(0, -0.17)[1]), STRUT + "with B at", pos="right", gap=0, color="mutedtext")
    for b, colour in ((0.040, INKS[0]), (0.080, INKS[1]), (0.120, INKS[2])):
        c.text((6.05, f(0, -k2 * b * 600 / math.log(10))[1]), STRUT + f"{b:.3f}", pos="right", gap=0, color=colour)
    g = graph(c, (8.4, 1.35, 12.8, 4.75), (0, 0.12), (0, 5), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, in $10^{-3}\,\mathrm{s^{-1}}$",
              (0, 0.04, 0.08, 0.12), range(6), ["0", "0.04", "0.08", "0.12"], grid=False)
    g.curve(([0, 0.12], [0, 4.8]), color="ink", width=1.2)
    for b in bs:
        ink = {0.040: INKS[0], 0.080: INKS[1], 0.120: INKS[2]}.get(b, POINT)
        c.circle(tuple(g(b, 1e3 * k2 * b)), 0.095, fill=ink, color=ink, width=0.9)
    c.text(tuple(g(0.071, 0.95)), STRUT + r"slope $k_2$ = 0.040", pos="center")
    c.text(tuple(g(0.071, 0.4)), STRUT + "L/(mol s)", pos="center")
    model(c, 13.3, 0.2)
