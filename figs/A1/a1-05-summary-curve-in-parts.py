"""A1, Chapter 5, fig:abt-summary. The curve in four parts, each with its crowd and its question."""

from _a1_05 import ANALYTE, FLASK, STRUT, TITRANT, acid, dot, draw, graph, hydroxide, ion, page, ph_at, places, volume, way

from chb.figlib import FULL, figure

PARTS = ((0.0, 16, 0, "how strong is it?"), (12.5, 8, 0, "which constant?"), (25.0, 0, 0, "how much was there?"), (35.0, 0, 5, "how much too much?"))


@figure("a1-05-summary-curve-in-parts", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A titration curve with four marked points and a box with a crowd over each: at 0 mL all circles are full, at 12.5 mL half of them, at 25 mL all are open, at 35 mL all are open with dark dots between them. "
            "The questions are: how strong is it, which constant, how much was there, how much too much.")
def parts(c):
    page(c, FULL, 3.6)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 5.15), range(0, 41, 5), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), ANALYTE, 2.4)
    for k, (v, full, free, words) in enumerate(PARTS):
        x = 1.75 + 3.32 * k
        c.rounded_rect(x - 1.45, 6.75, x + 1.45, 8.95, 0.1, color="#9AA3AF", width=0.8)
        for i, q in enumerate(places(16 + free, (x - 1.4, 6.8, x + 1.4, 8.9), 0.17, seed=40 + k)):
            if i < free:
                hydroxide(c, q, 0.08)
            elif i < free + full:
                acid(c, q, 0.14)
            else:
                ion(c, q, 0.14)
        c.text((x, 6.35), STRUT + words, color=TITRANT)
        p = f(v, ph_at(v, FLASK))
        c.arrow((x + (0.0 if k else 0.5), 6.05), (p[0] + (0.12 if x > p[0] else -0.12), p[1] + 0.22), color=TITRANT, width=0.9)
        dot(c, p, TITRANT, 0.13)
