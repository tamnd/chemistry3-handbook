"""B1, Chapter 6, fig:hbn-warm-muscle. Blood at 37 and at 40 °C with the coefficient 0.024 for each degree (Boning 2023)."""

from _b1 import page
from _b1_06 import HILL, P50, REST, curve, frame, load, words
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

H = 2.5
WARM = P50 * 10 ** (0.024 * 3)
assert round(WARM, 2) == 4.19 and round(load(REST, WARM), 2) == 0.65


@figure("b1-06-check-warm-muscle", size=(FULL, H), kind="graph",
        alt="A graph with a fine grid: the share of taken seats against the pressure of oxygen in kilopascals. Two S curves, A on the left and B on the right. At 5.3 kilopascals a dashed line cuts A at 0.75 and B at 0.65. At 13.3 kilopascals both are near 0.97.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 10.8, 4.6, xticks=range(15))
    for k in range(1, 10):
        c.segment(f(0, k / 10), f(14, k / 10), color="light", width=0.5, layer=BACK)
    c.helper(f(REST, 0), f(REST, 1.03))
    words(c, f(REST, 1.03), "5.3 kPa", "above", "ink")
    curve(c, f, P50, HILL, "#1D4ED8")
    curve(c, f, WARM, HILL, "#B45309")
    words(c, f(3.2, 0.45), "A", "above left", "#1D4ED8")
    words(c, f(4.5, 0.53), "B", "below right", "#B45309")
