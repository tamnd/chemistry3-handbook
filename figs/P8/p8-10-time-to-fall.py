"""P8, Chapter 10, fig:stl-time-to-fall. The time for 10 cm of water against the size of a grain."""

from _p8_10 import BACK, DAY, GOLD, GRAIN, RHO_W, STRUT, YEAR, Paper, dot, equal, fall, page, says, tint, words

from chb.figlib import figure


@figure("p8-10-time-to-fall", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="Two falling straight lines on paper with steps of ten: the time for 10 cm against the diameter, for quartz and below it for gold. At 10 µm quartz needs 16 minutes, at 1 µm 27 hours, at 100 nm 114 days. Below 100 nm the paper is shaded, because the dance wins there.")
def time_to_fall(c):
    page(c, 5.3, 3.3)
    p = Paper(c, (2.2, 12.9), (1.5, 7.3), (1e-8, 1e-4), (3, 3e9), xlog=True, ylog=True)
    a, b, d, e = p.at(1e-8, 3), p.at(equal(DAY), 3e9), 0, 0
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GRAIN, 0.86), color=None, width=0, layer=BACK)
    p.bottom([1e-8, 1e-7, 1e-6, 1e-5, 1e-4], "diameter", ["10 nm", "100 nm", "1 µm", "10 µm", "100 µm"], grid=True)
    p.left([10, 60, 3600, DAY, YEAR, 100 * YEAR], "time for 10 cm", ["10 s", "1 min", "1 h", "1 day", "1 year", "100 years"], grid=True)
    p.curve(lambda d: 0.1 / fall(d), 1e-8, 1e-4, color=GRAIN, width=2.2)
    p.curve(lambda d: 0.1 / fall(d, 19300 - RHO_W), 1e-8, 1e-4, color=GOLD, width=2.0, dash="dashed")
    for d, n in ((1e-7, "114 days"), (1e-6, "27 h"), (1e-5, "16 min")):
        q = p.at(d, 0.1 / fall(d))
        dot(c, q, "square", GRAIN)
        c.text((q[0] + 0.18, q[1] + 0.25), STRUT + n, pos="right", gap=0)
    c.text((p.at(1.7e-7, 1)[0], 6.45), STRUT + "quartz", pos="right", color=GRAIN, gap=0)
    c.text((p.at(1.2e-7, 1)[0], 4.35), STRUT + "gold", pos="left", color=GOLD, gap=0)
    words(c, 3.55, 2.3, ["here the", "dance wins"], colour="ink")
    says(c, 13.2, 7.95, "computed for still water at 25 °C")
