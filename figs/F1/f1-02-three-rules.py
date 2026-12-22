"""F1, Chapter 2, fig:lgs-three-rules. The rules for a product, a quotient and a power, as lengths on the ruler."""

from _f1_02 import BLUE, GREEN, RED, VIOLET, lg

from chb.figlib import FULL, figure, tint

LONG = 15.0


def bar(c, a, b, y, words, colour, dash="solid"):
    """A bar from the place a to the place b of one step."""
    c.polygon([(LONG * a, y), (LONG * b, y), (LONG * b, y + 0.75), (LONG * a, y + 0.75)], fill=tint(colour, 0.78), color=colour,
              width=0.9, dash=dash)
    c.label((LONG * (a + b) / 2, y + 0.375), words, pos="center", color=colour)


@figure("f1-02-three-rules", size=(FULL, 2.5), kind="graph",
        alt="Three rows of bars above a ruler from 1 to 10. In the first the length of 2, 0.30, and the length of 3, 0.48, together reach "
            "to 6, at 0.78. In the second the length of 2 is taken away from the length of 10, and what is left, 0.70, ends at 5. "
            "In the third the length of 2 stands three times and reaches to 8, at 0.90.")
def three_rules(c):
    rows = ((6.6, r"\log_{10}(2 \times 3)", 6), (4.2, r"\log_{10}\frac{10}{2}", 5), (1.8, r"\log_{10} 2^3", 8))
    for (y, words, end), name in zip(rows, ("(a)", "(b)", "(c)"), strict=True):
        c.text((-4.9, y + 0.375), name, pos="right", gap=0)
        c.label((-3.7, y + 0.375), words, pos="right", gap=0)
        c.segment((LONG * lg(end), y - 0.1), (LONG * lg(end), 0.05), color=RED, width=0.8, dash="dashed", layer=0)
    bar(c, 0, lg(2), 6.6, "0.30", BLUE)
    bar(c, lg(2), lg(6), 6.6, "0.48", VIOLET)
    bar(c, 0, 1, 4.65, "1.00", GREEN)
    bar(c, lg(5), 1, 3.8, "-0.30", BLUE)
    bar(c, 0, lg(5), 3.8, "0.70", GREEN)
    for i in range(3):
        bar(c, i * lg(2), (i + 1) * lg(2), 1.8, "0.30", BLUE)
    assert abs(3 * lg(2) - lg(8)) < 1e-12 and round(lg(5), 2) == 0.70 and round(lg(6), 2) == 0.78
    c.segment((0, 0), (LONG, 0), color=GREEN, width=1.1)
    for k in range(1, 11):
        c.tick((LONG * lg(k), 0), (0, 1), length=6, color=GREEN, width=0.9)
        c.label((LONG * lg(k), 0), str(k), pos="below", gap=4, color=RED if k in (5, 6, 8) else "ink")
