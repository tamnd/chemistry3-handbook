"""B1, Chapter 6, fig:hbn-acid. The curve of blood at pH 7.6, 7.4 and 7.2 with the coefficient 0.48 (Boning 2023)."""

from _b1 import page
from _b1_06 import HILL, LUNG, P50, REST, curve, dot, frame, load, words
from chb.figlib import FULL, figure

H = 2.75
HALF = {ph: P50 * 10 ** (-0.48 * (ph - 7.4)) for ph in (7.6, 7.4, 7.2)}
INK = {7.6: "#1D4ED8", 7.4: "#6B7280", 7.2: "#BE123C"}
assert round(HALF[7.2], 2) in (4.42, 4.43) and [round(load(REST, HALF[p]), 2) for p in (7.6, 7.4, 7.2)] == [0.84, 0.75, 0.62]
assert round(load(LUNG, HALF[7.2]), 2) == 0.95


@figure("b1-06-acid-moves-the-curve", size=(FULL, H), kind="graph",
        alt="A graph of the share of taken seats against the pressure of oxygen in kilopascals. Three S curves side by side for pH 7.6, 7.4 and 7.2, from left to right. At 5.3 kilopascals they have 0.84, 0.75 and 0.62. At 13.3 kilopascals they are close together near 0.97.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 9.0, 5.1)
    for ph, half in HALF.items():
        curve(c, f, half, HILL, INK[ph], width=1.9)
    c.helper(f(REST, 0), f(REST, 1.0))
    c.helper(f(LUNG, 0), f(LUNG, 1.0))
    words(c, f(REST, 1), "at rest", "above", "ink")
    words(c, f(LUNG, 1), "lung", "above", "ink")
    for p in (REST, LUNG):
        for ph, half in HALF.items():
            dot(c, f(p, load(p, half)), INK[ph])
    words(c, (11.55, 4.5), "pH", "center", "ink")
    words(c, (12.7, 4.5), "at rest", "center", "ink")
    for k, (ph, half) in enumerate(HALF.items()):
        y = 3.8 - 0.65 * k
        c.segment((10.7, y), (11.1, y), color=INK[ph], width=1.9)
        words(c, (11.55, y), str(ph), "center", INK[ph])
        words(c, (12.7, y), f"{load(REST, half):.2f}", "center", INK[ph])
    a = f(P50, 0.2)
    c.arrow((f(4.3, 0)[0], a[1]), (f(6.2, 0)[0], a[1]), color=INK[7.2], width=1.2)
    words(c, (f(6.2, 0)[0], a[1]), "more acid", "right", INK[7.2], halo=True)
