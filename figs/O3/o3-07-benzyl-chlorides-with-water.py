"""O3, Chapter 7, fig:ham-benzyl-water. Seven benzyl chlorides with water at 60 °C, with and without para methyl in the fit."""

from _o3_07 import BENZYL, FULL, META, OUT, PARA, POINT, RATE_NAME, SIGMA_NAME, dot, figure, fit, graph, line, name, page, relative, say

ROWS = relative(BENZYL, 0)
ALL = fit([(s, v) for *_, s, v in ROWS])
SIX = fit([(s, v) for p, g, s, v in ROWS if (p, g) != ("p", "CH3")])
assert round(ALL[0], 1) == -2.0 and round(SIX[0], 1) == -1.5


@figure("o3-07-benzyl-chlorides-with-water", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph against sigma for seven benzyl chlorides with water. The points fall from para CH3 at 0.94, far above the others, to "
            "para CN at minus 0.90. A solid line through all seven has the slope minus 2.0. A dashed line without para CH3 has minus 1.5 and "
            "passes near the other six.")
def benzyl_water(c):
    page(c, FULL, 3.1)
    f = graph(c, (1.5, 1.1, 13.0, 7.05), (-0.3, 0.7), (-1.2, 1.2), SIGMA_NAME, RATE_NAME, [-0.2, 0, 0.2, 0.4, 0.6], [-1, 0, 1], yd=0)
    line(c, f, ALL[0], ALL[2], -0.27, 0.67)
    line(c, f, SIX[0], SIX[2], -0.27, 0.67, OUT, dash="dashed")
    where = {("m", "CH3"): "below left", ("p", "Br"): "above right", ("m", "Br"): "below left", ("m", "CN"): "below left", ("p", "CN"): "above right",
             ("", "H"): "below"}
    for p, g, s, v in ROWS:
        dot(c, f, s, v, name(p, g), where.get((p, g), "right"), PARA if p == "p" else META if p else POINT, gap=5)
    say(c, 7.6, 6.45, "all seven points, $-2.0 \\pm 0.3$", "accent", "right")
    c.segment((6.7, 6.45), (7.4, 6.45), color="accent", width=1.4)
    say(c, 7.6, 5.9, r"without \textit{p}-$\mathrm{CH_3}$, $-1.5 \pm 0.1$", OUT, "right")
    c.segment((6.7, 5.9), (7.4, 5.9), color=OUT, width=1.4, dash="dashed")
