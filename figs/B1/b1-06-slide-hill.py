"""B1, Chapter 6, fig:hbn-slide-hill. Four Hill numbers with the half pressure of blood. The moving figure is interactive/hill-of-blood."""

from _b1 import page
from _b1_06 import LUNG, P50, WORK, curve, dot, frame, load, words
from chb.figlib import FULL, figure

H = 2.7
KINDS = ((1, "#6B7280"), (2, "#B45309"), (3, "#BE123C"), (4, "#1D4ED8"))
GIVES = [round(100 * (load(LUNG, P50, n) - load(WORK, P50, n))) for n, _ in KINDS]
assert GIVES == [36, 57, 68, 74]


@figure("b1-06-slide-hill", size=(FULL, H), kind="graph",
        alt="A graph of the share of taken seats against the pressure of oxygen in kilopascals. Four curves cross at one half and 3.55 kilopascals. With Hill number 1 the curve is bent from the start. With 2, 3 and 4 it is an S that gets steeper. Beside the graph what 100 seats give between 13.3 and 2.7 kilopascals: 36, 57, 68 and 74.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 8.2, 4.9)
    for n, colour in KINDS:
        curve(c, f, P50, n, colour)
    dot(c, f(P50, 0.5), "ink")
    for p in (WORK, LUNG):
        c.helper(f(p, 0), f(p, 1))
    words(c, f(WORK, 1), "muscle", "above", "ink")
    words(c, f(LUNG, 1), "lung", "above", "ink")
    c.label((10.75, 5.55), r"n_{\mathrm{H}}", pos="center")
    words(c, (12.3, 5.55), "100 give", "center", "ink")
    for k, ((n, colour), g) in enumerate(zip(KINDS, GIVES, strict=True)):
        y = 4.75 - 0.75 * k
        c.segment((9.95, y), (10.4, y), color=colour, width=1.9)
        words(c, (10.75, y), str(n), "center", colour)
        words(c, (12.3, y), str(g), "center", colour)
