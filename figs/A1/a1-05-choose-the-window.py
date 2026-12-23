"""A1, Chapter 5, fig:abt-choose. A window of two units at three places on the curve of ethanoic acid (still picture of choose-the-window)."""

from _a1_05 import ANALYTE, FLASK, INDICATOR, STRUT, TITRANT, draw, graph, page, volume, way

from chb.figlib import FULL, figure

MIDDLES = (5.0, 7.0, 9.0)
WIDTHS = [(volume(m - 1, FLASK), volume(m + 1, FLASK)) for m in MIDDLES]
assert [f"{b - a:.2f}" for a, b in WIDTHS] == ["19.95", "1.34", "0.06"], WIDTHS


@figure("a1-05-choose-the-window", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The curve of ethanoic acid three times, each with a violet band two units high. With the middle at pH 5 the band is crossed in 19.95 mL, at pH 7 in 1.34 mL, and at pH 9 in 0.06 mL.")
def choose(c):
    page(c, FULL, 2.75)
    for j, (m, (a, b)) in enumerate(zip(MIDDLES, WIDTHS, strict=True)):
        x0 = 0.85 + 4.4 * j
        f = graph(c, (0, 40), (0, 14), (x0, 1.15, x0 + 3.5, 5.05), range(0, 41, 10), range(0, 15, 2), y="")
        c.region([f(0, m - 1), f(40, m - 1), f(40, m + 1), f(0, m + 1)], color=INDICATOR, k=0.8)
        for v in (a, b):
            c.segment(f(v, 0), f(v, m - 1 if v == a else m + 1), color=TITRANT, width=0.9, dash="dashed")
        draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), ANALYTE, 2.0)
        c.text((x0 + 1.75, 6.35), STRUT + f"middle at pH {m:.0f}", color=INDICATOR)
        c.text((x0 + 1.75, 5.75), STRUT + f"it takes {b - a:.2f} mL", color=TITRANT)
    c.text((0.05, 5.5), STRUT + "pH", pos="right", color="mutedtext", gap=0)
