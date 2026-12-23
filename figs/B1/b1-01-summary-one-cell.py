"""B1, Chapter 1, fig:cel-summary. The model bacterium on one card."""

from _b1 import STRUT, page
from _b1_01 import ACROSS, COUNT, ball, crossing, frame, rod
from _b1_numbers import CELL, NA, PH_CELL, copies

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

assert abs(COUNT["water"] / 2.3e10 - 1) < 0.02 and abs(COUNT["protein"] / 3.0e6 - 1) < 0.01 and round(COUNT["each"], -2) == 7800
assert round(copies(10 ** -PH_CELL, CELL["inside"] * 1e-15)) == 34 and abs(1e9 / NA / 1e-15 - 1.7) < 0.05 and round(crossing(1), 3) == 0.017
ROWS = [("molecules of water", "23 billion"), ("ions of potassium", "110 million"), ("proteins", "3.0 million"), ("water for each protein", "7800"),
        ("free protons, pH 7.2", "34"), ("a single molecule", "1.7 nmol/L")]


@figure("b1-01-summary-one-cell", size=(FULL, 2.4), kind="drawing",
        alt="A card. Left, a rod, 2 µm long and 1 µm wide, with its volume of 1 fL and its mass of 1 pg. Below it two round proteins, 6.7 nm from middle to middle, and the time to cross the cell by chance, 0.017 seconds. Right, a table: 23 billion molecules of water, 110 million ions of potassium, 3.0 million proteins, 7800 molecules of water for each protein, 34 free protons, 1.7 nmol/L for one molecule.")
def f(c):
    page(c, FULL, 2.4)
    frame(c, 0.05, 0.05, 13.36, 5.98, fill="#FAFBFC", color="light", layer=BACK)
    x, y = 2.2, 4.45
    rod(c, x, y, 3.2, 1.6, "#EEF5FB", "ink", width=1.2)
    c.text((x, y + 0.22), STRUT + "1 fL")
    c.text((x, y - 0.25), STRUT + "1 pg")
    c.arrow((x - 1.6, y - 1.05), (x + 1.6, y - 1.05), both=True)
    c.text((x, y - 1.05), STRUT + "2 µm", pos="below", gap=2)
    c.arrow((x + 1.85, y - 0.8), (x + 1.85, y + 0.8), both=True)
    c.text((x + 2.0, y), STRUT + "1 µm", pos="right", gap=0)
    s, low = 0.21, 1.75
    left, right = (x - 6.7 * s / 2, low), (x + 6.7 * s / 2, low)
    for p in (left, right):
        ball(c, *p, ACROSS / 2 * s)
        c.circle(p, 0.05, fill="ink", color=None)
        c.segment(p, (p[0], low - 0.62), color="muted", width=0.7, dash="dashed")
    c.arrow((left[0], low - 0.6), (right[0], low - 0.6), both=True)
    c.text((x, low - 0.6), STRUT + "6.7 nm", pos="below", gap=2)
    c.text((x + 1.6, low + 0.2), STRUT + "across the cell", pos="right", gap=0)
    c.text((x + 1.6, low - 0.25), STRUT + "in 0.017 s", pos="right", gap=0)
    for k, (words, number) in enumerate(ROWS):
        h = 5.45 - 0.9 * k
        c.text((7.0, h), STRUT + words, pos="right", gap=0)
        c.text((13.1, h), STRUT + number, pos="left", gap=0)
        if k:
            c.segment((7.0, h + 0.45), (13.1, h + 0.45), color="light", width=0.7)
