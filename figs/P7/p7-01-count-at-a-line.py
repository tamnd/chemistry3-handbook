"""P7, Chapter 1, fig:mob-count-at-a-line. What crosses one line in the wire and one line in the liquid."""

from _p7 import ANION, CATION, COPPER, ELECTRON, STRUT, ZINC, electron, ion, page, plate, tint

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
ELECTRONS, PLUS, MINUS = 10, 6, 4
assert ELECTRONS == PLUS + MINUS


@figure("p7-01-count-at-a-line", size=(FULL, 2.7), kind="particles",
        alt="Two pipes, one above the other, between a zinc side on the left and a copper side on the right, each with a "
            "dashed line across it. Above, the wire: ten electrons with arrows to the right. Below, the liquid: six plus "
            "ions with arrows to the right and four minus ions with arrows to the left. Both counts give ten.")
def count(c):
    page(c, FULL, 2.7)
    x0, x1, m = 1.2, 10.2, 5.7
    for y0, y1, tone in ((4.75, 5.85, tint("#57606B", 0.8)), (0.7, 3.5, tint("#1F6FB8", 0.88))):
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tone, layer=BACK)
        c.segment((x0, y0), (x1, y0), color="muted", width=0.6)
        c.segment((x0, y1), (x1, y1), color="muted", width=0.6)
        c.segment((m, y0 - 0.25), (m, y1 + 0.25), dash="dashed", width=1.0)
    plate(c, x0 - 0.4, 0.4, x0, 6.1, ZINC)
    plate(c, x1, 0.4, x1 + 0.4, 6.1, COPPER)
    c.text((x0 - 0.2, 6.1), STRUT + "zinc", pos="above", gap=1)
    c.text((x1 + 0.2, 6.1), STRUT + "copper", pos="above", gap=1)
    for k in range(ELECTRONS):
        x = m - 0.62 - 0.78 * (k % 5) if k < 5 else m + 0.4 + 0.78 * (k % 5)
        y = 5.52 if k % 2 else 5.08
        electron(c, x, y, 0.14)
        c.arrow((x + 0.18, y), (x + 0.56, y), color=ELECTRON, width=0.9)
    plus = ((4.55, 3.1), (2.6, 2.75), (6.5, 2.75), (8.6, 3.1), (4.2, 1.85), (7.6, 1.95))
    minus = ((6.75, 1.4), (3.4, 1.15), (9.3, 1.1), (5.15, 1.05))
    assert (len(plus), len(minus)) == (PLUS, MINUS)
    for x, y in plus:
        ion(c, x, y, 1, 0.2)
        c.arrow((x + 0.25, y), (x + 0.95, y), color=CATION, width=1.0)
    for x, y in minus:
        ion(c, x, y, -1, 0.2)
        c.arrow((x - 0.25, y), (x - 0.95, y), color=ANION, width=1.0)
    for y, words in ((5.3, "10 electrons"), (2.7, "6 plus to the right"), (2.1, "4 minus to the left"), (1.5, "together 10")):
        c.text((x1 + 0.55, y), STRUT + words, pos="right", gap=0)
    c.text((x0 + 0.1, 4.68), STRUT + "wire", pos="below right", gap=0)
    c.text((x0 + 0.1, 3.58), STRUT + "liquid", pos="above right", gap=0)
