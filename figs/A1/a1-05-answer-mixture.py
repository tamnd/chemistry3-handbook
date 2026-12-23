"""A1, Chapter 5, fig:abt-mixture-answer. The curve of hydrochloric acid with ammonium chloride."""

from _a1_05 import AMMONIUM, ANALYTE, STRONG, STRUT, TITRANT, dot, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

BOTH = [(STRONG, 0.032), (AMMONIUM, 0.048)]
VS = (0, 7.9, 8, 8.1, 14, 20, 25)
assert [f"{ph_at(v, BOTH):.2f}" for v in VS] == ["1.49", "3.52", "5.34", "7.17", "9.25", "10.83", "12.00"], [ph_at(v, BOTH) for v in VS]


@figure("a1-05-answer-mixture", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="The same curve with three marks: the cliff at 8.0 mL, pH 9.25 at 14.0 mL, and the hidden end at 20.0 mL. Arrows show 6.0 mL from the first to the second mark and 6.0 mL from the second to the third.")
def mixture(c):
    page(c, FULL, 2.95)
    f = graph(c, (0, 30), (0, 14), (1.2, 1.15, 13.0, 6.45), range(0, 31, 2), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, BOTH), 0, 30), ANALYTE, 2.2)
    for v, words, side in ((8, "strong acid done", "left"), (14, "half of the ammonium", "above"), (20, "hidden end", "right")):
        p = ph_at(v, BOTH)
        c.segment(f(v, 0), f(v, p), color=TITRANT, width=1.0, dash="dashed")
        dot(c, f(v, p), TITRANT, 0.14)
        c.text(f(v + (0.35 if side == "right" else -0.35 if side == "left" else 0), p + (0.35 if side == "above" else -0.85)), STRUT + words, pos=side, color=TITRANT)
    for a, b in ((8, 14), (14, 20)):
        c.arrow(f(a + 0.1, 1.2), f(b - 0.1, 1.2), color=TITRANT, width=1.1, both=True)
        c.text(f((a + b) / 2, 1.95), STRUT + "6.0 mL", color=TITRANT)
