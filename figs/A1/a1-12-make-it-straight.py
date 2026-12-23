"""A1, Chapter 12, fig:elc-make-straight. From the pH to a line in three steps."""

from _a1_12 import ANALYTE, PRODUCT, RIGHT, STRUT, TITRANT, dot, math, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

END, PK = 20.0, 4.76
VS = (5, 10, 15)
RATIO = [(END - v) / v for v in VS]
PHS = [PK - math.log10(r) for r in RATIO]
assert [f"{p:.2f}" for p in PHS] == ["4.28", "4.76", "5.24"] and [round(v * r) for v, r in zip(VS, RATIO, strict=True)] == [15, 10, 5]


@figure("a1-12-make-it-straight", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Three small graphs with bars at 5, 10 and 15 mL. First the pH: 4.28, 4.76, 5.24. Then the ratio of acid to its base: 3, 1 and a third, on a bent curve. Then the ratio times the volume: "
            "15, 10, 5, on a straight line that meets the axis at 20 mL.")
def straight(c):
    page(c, FULL, 2.7)
    w, gap, low, top = 3.35, 1.35, 1.35, 5.1
    parts = (("what the meter says", "the pH", PHS, ("4.28", "4.76", "5.24"), (3.6, 6.0), lambda v: PK - math.log10((END - v) / v), (3.1, 18.5), ANALYTE),
             ("undo the logarithm", "HA for each $\\mathrm{A^-}$", RATIO, ("3", "1", r"$\frac{1}{3}$"), (0, 5), lambda v: (END - v) / v, (3.4, 20), PRODUCT),
             ("multiply by the mL", "the acid that is left", [15, 10, 5], ("15", "10", "5"), (0, 20), lambda v: END - v, (0, 20), RIGHT))
    for k, (head, name, ys, words, span, g, dom, ink) in enumerate(parts):
        x0 = 0.35 + k * (w + gap)
        f = ph.Frame(c, (0, 23), span, box=(x0, low, x0 + w, top))
        c.segment((x0, low), (x0 + w, low), color="ink", width=1.0)
        c.segment((x0, low), (x0, top), color="ink", width=1.0)
        c.path(f.fn(g, *dom), color=ink, width=1.4, dash="solid" if k == 2 else "dashed")
        for v, y, s in zip(VS, ys, words, strict=True):
            (x, a), b = f(v, y), low
            c.polygon([(x - 0.2, b), (x + 0.2, b), (x + 0.2, a), (x - 0.2, a)], fill=tint(ink, 0.72), color=ink, width=0.8)
            dot(c, x, a, ink, 0.09)
            c.text((x, a), s, pos="above left" if k == 0 else "above right", gap=4)
            c.text((x, low - 0.3), f"{v}", size="footnotesize")
        c.text((x0 + w / 2, 6.35), STRUT + head)
        c.text((x0 + w / 2, 5.7), STRUT + name, color=ink)
        c.text((x0 + w, 0.4), STRUT + "mL of base", pos="left", gap=0, color="mutedtext")
        if k:
            c.arrow((x0 - 1.05, 3.2), (x0 - 0.3, 3.2), color="ink", width=1.5)
    c.text((x0 + 3.35 * 20 / 23, low - 0.3), "20", size="footnotesize", color=TITRANT)
    c.circle(f(20, 0), 0.15, n=24, color=TITRANT, width=1.5)
