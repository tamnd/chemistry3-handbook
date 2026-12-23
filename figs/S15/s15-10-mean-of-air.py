"""S15, Chapter 10, fig:lit-mean-of-air. What each gas adds to one mole of air."""

from _s15 import MARK, page
from _s15_10 import F, MASS, words

from chb.figlib import FULL, figure, tint

AIRPARTS = (("N2", 0.78, MASS["N2"], "#2952CC"), ("O2", 0.21, MASS["O2"], "#B3261E"), ("Ar", 0.01, MASS["Ar"], "#7C3AED"))
assert [f"{p * m:.2f}" for _, p, m, _ in AIRPARTS] == ["21.86", "6.72", "0.40"] and round(sum(p * m for _, p, m, _ in AIRPARTS), 1) == 29.0


@figure("s15-10-mean-of-air", size=(0.95 * FULL, 1.7), kind="drawing",
        alt="One long bar for the 29.0 g of one mole of air. Nitrogen adds 21.86 g, oxygen adds 6.72 g, and argon adds 0.40 g. Under each part stands its sum.")
def draw(c):
    page(c, 0.95 * FULL, 1.7)
    x, k = 0.5, 11.7 / sum(p * m for _, p, m, _ in AIRPARTS)
    for g, p, m, col in AIRPARTS:
        w = p * m * k
        c.rounded_rect(x, 2.0, x + w, 3.1, 0.02, width=0.9, fill=tint(col, 0.7))
        if w > 1:
            words(c, x + w / 2, 2.76, [F[g], f"{p * m:.2f} g"])
            words(c, x + w / 2, 1.55, f"{p:.2f} × {m:.2f} g")
        else:
            c.segment((x + w / 2, 3.15), (x + w / 2 - 0.3, 3.5), width=0.7)
            words(c, x + w / 2 - 0.35, 3.75, "Ar: 0.40 g", pos="left", gap=0)
            c.segment((x + w / 2, 1.95), (x + w / 2, 1.1), width=0.7)
            words(c, x + w, 0.85, f"{p:.2f} × {m:.2f} g", pos="left", gap=0)
        x += w
    words(c, 0.5, 3.75, "one mole of air: 29.0 g", pos="right", gap=0, color=MARK)
