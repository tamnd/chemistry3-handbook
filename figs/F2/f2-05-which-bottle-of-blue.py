"""F2, Chapter 5, fig:mak-bottle-of-blue. Two bottles with the name copper(II) sulfate: the crystals with water and the dry salt."""

from _f2_05 import PUSH, STEEL, heap, tint
from _f2_label import pictures

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

BLUE, WHITE = "#2F78C4", "#C9CDD2"
DRY = 63.546 + 32.06 + 4 * 15.999
WET = DRY + 5 * 18.015
assert round(DRY, 1) == 159.6 and round(WET, 1) == 249.7 and round(WET / DRY, 2) == 1.56


def bottle(c, x, colour, formula, mass, codes, word):
    """A wide jar with a powder in it and a label."""
    c.path([(x - 2.7, 0.15), (x + 2.7, 0.15), (x + 2.7, 5.9), (x - 2.7, 5.9)], closed=True, color=None, fill=tint(colour, 0.35))
    c.path([(x - 1.9, 8.0), (x - 1.9, 7.4), (x - 2.8, 6.7), (x - 2.8, 0), (x + 2.8, 0), (x + 2.8, 6.7), (x + 1.9, 7.4), (x + 1.9, 8.0)], width=1.1)
    c.rounded_rect(x - 2.15, 7.9, x + 2.15, 9.0, 0.15, fill=tint(STEEL, 0.4), width=0.8)
    c.rounded_rect(x - 2.5, 0.7, x + 2.5, 5.5, 0.12, fill="white", color=STEEL, width=0.7)
    c.text((x, 4.9), "copper(II) sulfate", size="footnotesize", gap=0)
    c.text((x, 3.95), formula, gap=0)
    c.text((x, 3.1), mass, size="footnotesize", gap=0)
    n = len(codes)
    pictures(c, x - (n * 1.1 + (n - 1) * 0.12) / 2, 2.05, 0.55, codes)
    c.text((x, 1.08), word, size="footnotesize", gap=0)


@figure("f2-05-which-bottle-of-blue", size=(FULL, 2.9), kind="drawing",
        alt="Two bottles. The label of the left one says copper(II) sulfate, CuSO4 times 5 H2O, 249.7 grams per mole, Danger, and in it are blue crystals. The label of the right one says "
            "copper(II) sulfate, CuSO4, 159.6 grams per mole, Warning, and the powder is white. Between them two heaps: 2.497 grams of the crystals hold as much copper as 1.596 grams of the powder.")
def two_bottles(c):
    c.view(-13.2, 13.2, -0.8, 9.6)
    bottle(c, -9.4, BLUE, r"$\mathrm{CuSO_4 \cdot 5\,H_2O}$", "249.7 g/mol", ["GHS05", "GHS07", "GHS09"], "Danger")
    bottle(c, 9.4, WHITE, r"$\mathrm{CuSO_4}$", "159.6 g/mol", ["GHS07", "GHS09"], "Warning")
    for x, m, colour in ((-3.0, 2.497, BLUE), (3.0, 1.596, WHITE)):
        w = 3.6 * (m / 2.497) ** (1 / 3)
        c.segment((x - 2.3, 2.6), (x + 2.3, 2.6), color="muted", width=0.9)
        heap(c, x, 2.6, w, 0.36 * w, colour)
        c.text((x, 2.4), f"{m:.3f} g", pos="below")
    c.text((0, 5.8), "the same copper", pos="above", gap=0)
    c.text((0, 3.2), "=", size="large", gap=0)
    c.text((0, 0.55), "0.0100 mol each", pos="below", color=PUSH, gap=0)
