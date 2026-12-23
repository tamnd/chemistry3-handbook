"""A1, Chapter 5, fig:abt-second-slope. Six readings near the end, their slope, and the slope of the slope."""

from _a1_05 import ANALYTE, FLASK, INDICATOR, PRODUCT, STRUT, TITRANT, dot, draw, graph, page, ph_at

from chb.figlib import FULL, figure

VS = [24.75 + 0.1 * k for k in range(6)]
PHS = [round(ph_at(v, FLASK), 2) for v in VS]         # as they are written down
ONE = [((a + b) / 2, (q - p) / 0.1) for a, b, p, q in zip(VS, VS[1:], PHS, PHS[1:], strict=False)]
TWO = [((a + b) / 2, (q - p) / 0.1) for (a, p), (b, q) in zip(ONE, ONE[1:], strict=False)]
assert [f"{p:.2f}" for p in PHS] == ["6.75", "6.98", "7.45", "10.00", "10.48", "10.70"]
assert [f"{s:.1f}" for _, s in ONE] == ["2.3", "4.7", "25.5", "4.8", "2.2"], ONE
assert [round(s) for _, s in TWO] == [24, 208, -207, -26], TWO


@figure("a1-05-slope-and-second-slope", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Three graphs one over the other from 24.7 to 25.3 mL. The pH climbs from 6.75 to 10.70. The slope has its peak of 25.5 between 24.95 and 25.05 mL. "
            "The slope of the slope goes from 208 at 24.95 mL to minus 207 at 25.05 mL and crosses zero at 25.00 mL.")
def slopes(c):
    page(c, FULL, 3.6)
    xt = [24.7 + 0.1 * k for k in range(7)]
    rows = ((6.85, 8.35, (6, 12), (6, 9, 12), "pH", ANALYTE, list(zip(VS, PHS, strict=True))),
            (4.1, 5.55, (0, 30), (0, 15, 30), "slope, per mL", INDICATOR, ONE),
            (1.15, 2.75, (-250, 250), (-200, 0, 200), "slope of the slope, per mL²", PRODUCT, TWO))
    for k, (y0, y1, yr, yt, name, colour, pts) in enumerate(rows):
        f = graph(c, (24.7, 25.3), yr, (1.4, y0, 13.0, y1), xt, yt, x="volume of base in mL" if k == 2 else "", y=name, xl=[f"{v:.1f}" for v in xt])
        c.segment(f(25, yr[0]), f(25, yr[1]), color=TITRANT, width=1.1, dash="dashed")
        if k == 2:
            c.segment(f(24.7, 0), f(25.3, 0), width=0.9)
        draw(c, f, pts, colour, 1.5)
        for q in pts:
            dot(c, f(*q), colour, 0.11)
