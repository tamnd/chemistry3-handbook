"""P1, Chapter 5, fig:lin-balmer-puzzle. The four wavelengths that Balmer had from Angstrom, the four fractions that he
found, and an empty row for the reader."""

from _p1_05 import colour

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

B = 364.56                                                             # nm, the base length of Balmer 1885
GIVEN = (656.210, 486.074, 434.01, 410.12)
FRACTIONS = ((9, 5), (4, 3), (25, 21), (9, 8))
for w, (p, q) in zip(GIVEN, FRACTIONS, strict=True):
    assert abs(B * p / q - w) < 0.011, (w, B * p / q)


@figure("p1-05-balmer-puzzle", size=(FULL, 1.75), kind="drawing",
        alt="A table with four columns, one for each line of hydrogen. The first row has the wavelengths 656.210, 486.074, "
            "434.01 and 410.12 nanometres. The second row has the fractions nine fifths, four thirds, twenty-five "
            "twenty-firsts and nine eighths. The third row is empty.")
def balmer_puzzle(c):
    x0, w, rows = 4.6, 2.2, (2.55, 1.45, 0.35)
    for y, words in zip(rows, ("measured by Ångström, in nm", "a fraction of 364.56 nm", "the same, made regular"),
                        strict=True):
        c.text((x0 - 0.3, y), words, pos="left", gap=2)
    for i, (v, (p, q)) in enumerate(zip(GIVEN, FRACTIONS, strict=True)):
        a, x = x0 + i * w, x0 + (i + 0.5) * w
        c.polygon([(a + 0.1, 3.0), (a + w - 0.1, 3.0), (a + w - 0.1, 3.16), (a + 0.1, 3.16)], color=None, fill=colour(v))
        c.text((x, rows[0]), f"{v:.3f}" if i < 2 else f"{v:.2f}", pos="center")
        c.label((x, rows[1]), rf"\frac{{{p}}}{{{q}}}", pos="center")
        c.rounded_rect(a + 0.45, -0.1, a + w - 0.45, 0.8, 0.08, color="muted", width=0.7)
    for y in (2.05, 0.92):
        c.segment((0, y), (x0 + 4 * w, y), color="muted", width=0.4)
