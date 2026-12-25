"""A3, Chapter 11: misconception counting."""

from _a3_11 import ANALYTE, GREY, INK, METAL, many, page, screen, stick, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-misconception-counting", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="On the left a gate with a counter that shows 12, and guests who walk through it. On the right a balance with two "
            "bowls: ten balls on one side and one on the other, and a pointer that shows the difference. Under it stands that a "
            "hundred against ten gives the same pointer.")
def misconception_counting(c):
    page(c, FULL, 2.7)
    c.path([(1.6, 1.3), (1.6, 4.4), (4.2, 4.4), (4.2, 1.3)], color=INK, width=2.2)
    screen(c, 2.9, 5.1, "12", 1.5, 0.95)
    for x in (0.6, 2.9, 5.2):
        c.circle((x, 2.9), 0.26, fill=ANALYTE, color=ANALYTE, width=0.8)
        c.path([(x, 2.62), (x, 1.9), (x - 0.25, 1.3)], color=ANALYTE, width=1.7)
        c.segment((x, 1.9), (x + 0.25, 1.3), color=ANALYTE, width=1.7)
        c.segment((x - 0.3, 2.3), (x + 0.3, 2.3), color=ANALYTE, width=1.7)
    c.segment((0.2, 1.3), (5.8, 1.3), color=INK, width=1.0)
    words(c, 3.0, 0.6, "a counter: how many?")
    c.segment((6.5, 0.4), (6.5, 6.4), color=METAL, width=0.8)
    c.polygon([(9.75, 1.3), (10.25, 1.3), (10.05, 4.6), (9.95, 4.6)], fill=tint(GREY, 0.7), color=INK, width=1.1)
    c.segment((7.9, 4.1), (12.1, 5.1), color=INK, width=2.0)
    for x, y, n in ((7.9, 4.1, 10), (12.1, 5.1, 1)):
        c.path([(x, y), (x - 0.75, y - 1.3), (x + 0.75, y - 1.3), (x, y)], color=INK, width=0.8)
        c.segment((x - 0.85, y - 1.3), (x + 0.85, y - 1.3), color=INK, width=2.0)
        for k in range(n):
            row, first = next((r, a) for r, a, m in ((0, 0, 4), (1, 4, 3), (2, 7, 2), (3, 9, 1)) if k < a + m)
            m = 4 - row if n > 1 else 1
            c.circle((x + 0.32 * (k - first - (m - 1) / 2), y - 1.12 + 0.28 * row), 0.14, fill=ANALYTE, color="white", width=0.5, layer=3)
    c.segment((9.4, 1.3), (10.6, 1.3), color=INK, width=2.0)
    words(c, 10.0, 0.6, "a stick: which ratio?")
    words(c, 10.0, 6.1, "10 to 1, or 100 to 10: the same", "mutedtext")
