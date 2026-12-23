"""A1, Chapter 5, fig:abt-five-strengths. Five acids of the same concentration with the same base."""

from _a1_05 import ANALYTE, STRONG, STRUT, TITRANT, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

WEAK = (3.0, 5.0, 7.0, 9.0)
assert max(ph_at(30, [((k,), 0.1)]) for k in WEAK) - ph_at(30, [(STRONG, 0.1)]) < 0.01


@figure("a1-05-five-strengths", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Five titration curves with the same end at 25 mL. The strong acid begins at pH 1 and has a very high cliff. The acids with constants 3, 5, 7 and 9 begin higher, "
            "and their cliffs get lower. For 9 there is no steep part. After 25 mL all curves are one.")
def strengths(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.6), range(0, 41, 5), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, [(STRONG, 0.1)]), 0, 40), TITRANT, 2.4)
    for k in WEAK:
        draw(c, f, way(lambda p, k=k: volume(p, [((k,), 0.1)]), 0, 40), ANALYTE, 1.9)
        c.text(f(9.5, ph_at(9.5, [((k,), 0.1)]) + 0.75), STRUT + rf"$\mathrm{{p}}K_\mathrm{{a}} = {k:.0f}$", color=ANALYTE)
    c.text(f(12.5, 0.65), STRUT + "strong acid", color=TITRANT)
    c.text(f(33, 11.1), STRUT + "extra base only")
