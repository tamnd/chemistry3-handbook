"""M1, Chapter 13, fig:hrd-problem-two-bottles. The readings of a scale for two pieces of PET in air and in water."""

from _m1_13 import FILL, page, panel, words

from chb.figlib import FULL, figure


def scale(c, x, y, reading):
    """A small scale with its reading, with the middle of the base at (x, y)."""
    c.polygon([(x - 1.15, y), (x + 1.15, y), (x + 0.95, y + 0.75), (x - 0.95, y + 0.75)], fill="#E2E8F0", color="#475569", width=1.0)
    c.polygon([(x - 0.75, y + 0.13), (x + 0.75, y + 0.13), (x + 0.75, y + 0.6), (x - 0.75, y + 0.6)], fill="#FFFFFF", color="#475569", width=0.8)
    c.text((x, y + 0.365), reading, pos="center", gap=0)
    c.segment((x - 0.95, y + 0.9), (x + 0.95, y + 0.9), color="#475569", width=2.2)


@figure("m1-13-problem-two-bottles", size=(FULL * 0.95, 2.4), kind="apparatus",
        alt="Four scales. Piece A: 8.400 grams in air and 2.290 grams in water. Piece B: 9.800 grams in air and 2.814 grams in water. In water the piece lies in a small basket under the surface.")
def two(c):
    page(c, FULL * 0.95, 2.4)
    for x0, name, air, wet, colour in ((0.3, "A", "8.400 g", "2.290 g", "#DCEBFA"), (6.75, "B", "9.800 g", "2.814 g", "#FFFFFF")):
        panel(c, x0, 0.75, x0 + 5.95, 5.8, k=0.98)
        words(c, x0 + 0.4, 5.4, name)
        a, b = x0 + 1.55, x0 + 4.35
        scale(c, a, 1.1, air)
        c.polygon([(a - 0.5, 2.05), (a + 0.4, 2.05), (a + 0.6, 2.75), (a - 0.3, 2.85)], fill=colour, color="#475569", width=1.1)
        words(c, a, 0.35, "in air")
        c.polygon([(b - 1.0, 2.35), (b + 1.0, 2.35), (b + 1.0, 4.4), (b - 1.0, 4.4)], fill="#DCEBFB", color=None, layer=FILL)
        c.path([(b - 1.0, 4.8), (b - 1.0, 2.35), (b + 1.0, 2.35), (b + 1.0, 4.8)], color="#475569", width=1.1)
        scale(c, b, 1.1, wet)
        c.path([(b - 1.25, 2.0), (b - 1.25, 5.2), (b + 1.25, 5.2), (b + 1.25, 2.0)], color="#475569", width=1.2)
        c.segment((b, 5.2), (b, 3.5), color="#475569", width=1.0)
        c.segment((b - 0.7, 2.7), (b + 0.7, 2.7), color="#475569", width=1.4)
        c.path([(b - 0.7, 2.7), (b, 3.75), (b + 0.7, 2.7)], color="#475569", width=0.9)
        c.polygon([(b - 0.45, 2.75), (b + 0.35, 2.75), (b + 0.45, 3.2), (b - 0.3, 3.25)], fill=colour, color="#475569", width=1.1)
        words(c, b, 0.35, "in water")
