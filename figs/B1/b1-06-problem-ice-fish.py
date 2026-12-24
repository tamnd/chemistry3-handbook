"""B1, Chapter 6, fig:hbn-ice-fish. The share of their load that three carriers give away between 13 and 3 kPa (invented pressures)."""

from _b1 import page
from _b1_06 import BLOOD, HILL, MYO, P50, STORE, load, words
from chb.figlib import FULL, figure, tint

H = 1.9
HIGH, LOW = 13.0, 3.0
GIVES = [("dissolved gas", 1 - LOW / HIGH, 1.0, "#1D4ED8"), ("one firm seat", load(HIGH, MYO, 1) - load(LOW, MYO, 1), load(HIGH, MYO, 1), STORE), ("red blood", load(HIGH, P50, HILL) - load(LOW, P50, HILL), load(HIGH, P50, HILL), BLOOD)]
assert [round(100 * g) for _, g, _, _ in GIVES] == [77, 7, 58]


@figure("b1-06-problem-ice-fish", size=(FULL, H), kind="graph",
        alt="Three bars of what a carrier takes up at 13 kilopascals, with the part that it gives away at 3 kilopascals filled. Dissolved gas gives 77 of 100, a firm seat 7 of 98, red blood 58 of 97.")
def f(c):
    page(c, FULL, H)
    x0, k = 3.4, 6.6
    for i, (name, given, full, colour) in enumerate(GIVES):
        y = 3.7 - 1.2 * i
        words(c, (x0 - 0.2, y), name, "left", colour)
        c.polygon([(x0, y - 0.25), (x0 + k * full, y - 0.25), (x0 + k * full, y + 0.25), (x0, y + 0.25)], fill=tint(colour, 0.85), color=colour, width=0.8)
        c.polygon([(x0, y - 0.25), (x0 + k * given, y - 0.25), (x0 + k * given, y + 0.25), (x0, y + 0.25)], fill=colour, color=colour, width=0.8)
        words(c, (x0 + k * full, y), f"gives {100 * given:.0f} of {100 * full:.0f}", "right", "ink", gap=5)
    words(c, (x0, 0.55), "filled: given away; pale: kept", "right")
