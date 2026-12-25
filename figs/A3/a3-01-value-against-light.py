"""A3, Chapter 1, fig:ins-value-light. The value in a file with the rule of sRGB against the share of light (Table A of the volume)."""

from _a3 import ANALYTE, DISTURB, STRUT, page
from _a3_01 import dots, plot, share, value
from chb.figlib import FULL, figure


@figure("a3-01-value-against-light", size=(FULL, 2.6), kind="graph",
        alt="A curve that rises steeply and then bends to the right, above a dashed straight line. Across: the share of light in percent. Up: the value from 0 to "
            "255. Two points are marked: 22 percent has the value 128, and 50 percent has 188.")
def curve(c):
    page(c, FULL, 2.6)
    f = plot(c, (1.5, 1.35, 9.6, 5.55), (0, 100), (0, 255), (0, 25, 50, 75, 100), (0, 50, 100, 150, 200, 255), "share of light, percent", "value in the file")
    f.curve(lambda x: 2.55 * x, 0, 100, color="muted", width=1.1, dash="dashed")
    c.path([tuple(f(100 * (k / 200) ** 2, value((k / 200) ** 2))) for k in range(201)], color=ANALYTE, width=1.8)
    for v in (128, 188):
        s = 100 * share(v)
        c.path([tuple(f(0, v)), tuple(f(s, v)), tuple(f(s, 0))], color=DISTURB, width=0.9, dash="dashed")
        dots(f, [s], [v], colour=DISTURB, r=0.1)
    p = f(100 * share(128), 128)
    c.text((p[0] + 0.25, p[1] - 0.12), r"128: 22\,\%", pos="right", gap=0, color=DISTURB)
    p = f(100 * share(188), 188)
    c.text((p[0] - 0.2, p[1] + 0.3), r"188: 50\,\%", pos="left", gap=0, color=DISTURB)
    c.text((9.85, 5.45), STRUT + "the rule of sRGB", pos="right", gap=0, color=ANALYTE)
    c.text(tuple(f(80, 175)), STRUT + "a straight line", pos="right", gap=8, color="mutedtext")
