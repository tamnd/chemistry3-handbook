"""B1, Chapter 1, fig:cel-check-hundred. Four rows with copies, volume and concentration. Row C is wrong: 1.7 µmol/L is right."""

from _b1 import STRUT, page
from _b1_numbers import NA

from chb.figlib import FULL, figure

W = 0.9 * FULL
ROWS = [("A", 100, 1, "170 nmol/L", 1.7e-7), ("B", 100, 2000, "0.083 nmol/L", 8.3e-11), ("C", 1000, 1, "17 µmol/L", 1.7e-5),
        ("D", 6_000_000, 1, "10 mmol/L", 1.0e-2)]
for letter, n, v, _, said in ROWS:
    assert (abs(n / NA / (v * 1e-15) / said - 1) < 0.03) == (letter != "C")


@figure("b1-01-check-hundred-copies", size=(W, 1.6), kind="drawing",
        alt="A list with four rows. A: 100 copies, 1 fL, 170 nmol/L. B: 100 copies, 2000 fL, 0.083 nmol/L. C: 1000 copies, 1 fL, 17 µmol/L. D: 6 million copies, 1 fL, 10 mmol/L.")
def f(c):
    page(c, W, 1.6)
    left, right, top = 0.05, 2.54 * W - 0.05, 3.98
    ends = (5.0, 8.0, 11.6)
    for x, words in zip(ends, ("copies", "volume", "concentration"), strict=True):
        c.text((x, top - 0.35), STRUT + words, pos="left", color="mutedtext", gap=0)
    c.segment((left, top - 0.75), (right, top - 0.75), width=1.0)
    for k, (letter, n, v, said, _) in enumerate(ROWS):
        y = top - 1.12 - 0.75 * k
        c.circle((0.55, y), 0.26, fill="#FFFFFF", color="ink", width=0.9)
        c.text((0.55, y), STRUT + letter)
        for x, words in zip(ends, ("6 million" if n > 1e6 else str(n), f"{v} fL", said), strict=True):
            c.text((x, y), STRUT + words, pos="left", gap=0)
        if k < 3:
            c.segment((left, y - 0.375), (right, y - 0.375), color="light", width=0.6)
