"""A3, Chapter 1, fig:ins-roof. The model detector of the chapter (_a3_01.bent): a straight part, a bend and a roof."""

from _a3 import ANALYTE, DISTURB, model, page
from _a3_01 import bent, plot
from chb.figlib import FULL, figure


@figure("a3-01-straight-part-and-roof", size=(FULL, 2.6), kind="graph",
        alt="A curve of the reading against the concentration from 0 to 60 milligrams in a litre. Up to about 20 it is straight, then it bends, and from about 40 it is "
            "nearly level at 1.2. A dashed line shows how the straight part would go on. A small triangle marks the slope, 0.04 for each milligram in a litre. A model.")
def roof(c):
    page(c, FULL, 2.6)
    f = plot(c, (1.4, 1.35, 12.6, 5.55), (0, 60), (0, 1.5), (0, 10, 20, 30, 40, 50, 60), (0, 0.5, 1, 1.5), "concentration, mg/L", "reading")
    for a, b, words, ink in ((0, 20, "straight part", "#E7F2EE"), (20, 40, "bend", "#FBF1E4"), (40, 60, "roof", "#F6E6E9")):
        p, q = f(a, 0), f(b, 1.5)
        c.polygon([tuple(p), (q[0], p[1]), tuple(q), (p[0], q[1])], fill=ink, color=ink, width=0.1, layer=0)
        c.text(((p[0] + q[0]) / 2, p[1] + 0.35), words)
    f.curve(lambda x: 0.02 + 0.04 * x, 20, 36.5, color="muted", width=1.1, dash="dashed")
    f.curve(bent, 0, 60, color=ANALYTE, width=1.9)
    c.path([tuple(f(8, bent(8))), tuple(f(16, bent(8))), tuple(f(16, bent(16)))], color=DISTURB, width=1.1)
    c.text(tuple(f(12, bent(8) - 0.1)), r"$\Delta c$", color=DISTURB)
    c.text(tuple(f(16.3, 0.5)), r"$\Delta y$", pos="right", gap=1, color=DISTURB)
    model(c, 13.3, 6.3)
