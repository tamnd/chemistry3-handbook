"""B1, Chapter 6, fig:hbn-opening. The load of myoglobin and of blood against the pressure of oxygen (Seiyama 2006, Boning 2023)."""

from _b1 import page
from _b1_06 import BLOOD, LUNG, MYO, STORE, WORK, curve, dot, frame, load, words
from chb.figlib import FILL, FULL, figure

H = 2.65


@figure("b1-06-opening-two-curves", size=(FULL, H), kind="graph",
        alt="A graph of the share of taken seats against the pressure of oxygen in kilopascals. The curve of myoglobin rises at once and stays near 1. The curve of blood is a lying S. In a pale band at 2.7 kilopascals, the muscle, myoglobin has 0.90 and blood 0.32. In a pale band at 13.3, the lung, both are near 1.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 10.0, 4.7)
    for p, name in ((WORK, "a muscle at work"), (LUNG, "the lung")):
        a, b = f(p - 0.35, 0), f(p + 0.35, 1.0)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="#F1E7D8", color=None, layer=FILL)
        words(c, (f(p, 1)[0], f(p, 1)[1]), name, "above", "ink")
    curve(c, f, MYO, 1, STORE)
    curve(c, f)
    for p in (WORK, LUNG):
        dot(c, f(p, load(p, MYO, 1)), STORE)
        dot(c, f(p, load(p)), BLOOD)
    words(c, f(6.0, 0.955), "myoglobin", "above", STORE)
    words(c, f(6.3, 0.74), "blood", "right", BLOOD)
    for x, a, b, colour in ((11.85, load(WORK, MYO, 1), load(LUNG, MYO, 1), STORE), (12.65, load(WORK), load(LUNG), BLOOD)):
        c.arrow((x, f(0, b)[1]), (x, f(0, a)[1]), color=colour, width=1.8)
        c.text((x, f(0, a)[1]), f"{b - a:.2f}", pos="below", color=colour, gap=4)
    words(c, (12.25, f(0, 0.14)[1]), "given away", "center")
