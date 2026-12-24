"""B1, Chapter 6, fig:hbn-field. One seat with a half pressure of 3.55 kPa between the lung and a muscle."""

from _b1 import page
from _b1_06 import LAZY, LUNG, P50, REST, STORE, WORK, curve, dot, frame, load, words
from chb.figlib import FULL, figure

H = 2.6
assert [round(load(p, P50, 1), 2) for p in (LUNG, REST, WORK)] == [0.79, 0.60, 0.43]


@figure("b1-06-field-saturation", size=(FULL, H), kind="graph",
        alt="A graph of the share of taken seats against the pressure of oxygen in kilopascals, for one seat with a half pressure of 3.55 kilopascals. The curve is bent from the start. Dots stand at 2.7 kilopascals with 0.43, at 5.3 with 0.60 and at 13.3 with 0.79. Beside the graph the deliveries: 0.19 at rest and 0.36 in hard work.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 8.6, 4.7)
    curve(c, f, P50, 1, STORE)
    for p, name, pos in ((WORK, "hard work", "below right"), (REST, "rest", "below right"), (LUNG, "lung", "above left")):
        y = load(p, P50, 1)
        c.helper(f(p, y), f(14.6, y))
        dot(c, f(p, y), STORE, 0.09)
        words(c, f(p, y), f"{name}, {y:.2f}", pos, "ink", halo=True)
    a = f(0, 0.5)[1]
    c.helper(f(0, 0.5), f(P50, 0.5))
    c.helper(f(P50, 0.5), f(P50, 0))
    c.label((f(P50, 0)[0] + 0.05, a - 1.95), "p_{50}", pos="right", color=LAZY)
    top = f(0, load(LUNG, P50, 1))[1]
    for x, p, name in ((10.75, REST, "at rest"), (12.2, WORK, "hard work")):
        y = load(p, P50, 1)
        c.arrow((x, top), (x, f(0, y)[1]), color=STORE, width=1.8)
        words(c, (x, f(0, y)[1]), f"{load(LUNG, P50, 1) - y:.2f}", "below", STORE, gap=4)
        words(c, (x, top), name, "above")
