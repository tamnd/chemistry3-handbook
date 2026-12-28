"""Q2, Chapter 1, fig:pln-known. Blank, standard and unknown on the bench and at the computer."""
from _q2_01 import FILL, FULL, GOOD, HF, HYBRID, STRUT, box, figure, lines, page, tint


@figure("q2-01-known-answer-first", size=(FULL, 2.8), kind="drawing",
        alt="A table with two rows and three columns: blank, standard, unknown. Upper row, on the bench: three test tubes, one clear, one light blue with the label 5.0, one darker with a question mark. "
            "Lower row, at the computer: left against right bent ethanol, must be 0; bent butane, measured 2.8; bent ethanol, question mark. Arrows lead from left to right.")
def known(c):
    page(c, FULL, 2.8)
    xs = (4.0, 7.65, 11.3)
    for x, words, colour in zip(xs, ("blank", "standard", "unknown"), (HF, GOOD, HYBRID), strict=True):
        c.text((x, 6.75), STRUT + words, color=colour)
    lines(c, 0.2, 4.95, "on the bench", pos="right", gap=0)
    lines(c, 0.2, 1.75, "at the computer", pos="right", gap=0)
    for x, k, words in zip(xs, (0.95, 0.75, 0.6), ("0", "5.0 known", "?"), strict=True):
        c.polygon([(x - 0.33, 3.95), (x + 0.33, 3.95), (x + 0.33, 5.3), (x - 0.33, 5.3)], color=None, fill=tint("#1D4ED8", k), layer=FILL)
        c.path([(x - 0.33, 6.2), (x - 0.33, 3.95), (x + 0.33, 3.95), (x + 0.33, 6.2)], color="ink", width=1.3)
        c.text((x, 3.55), STRUT + words)
    for x, words, colour in zip(xs, (("bent left minus", "bent right", "must be 0"), ("butane, bent", "minus straight", "measured: 2.8"), ("ethanol, bent", "minus straight", "?")), (HF, GOOD, HYBRID), strict=True):
        box(c, x - 1.5, 0.95, x + 1.5, 2.6, *words, color=colour, k=0.88)
    for y in (4.9, 1.78):
        for a, b in zip(xs, xs[1:], strict=False):
            c.arrow((a + 1.58, y), (b - 1.58, y), color="ink", width=1.4)
    lines(c, 7.65, 0.4, "you go on only when the one before it is right", color="muted")
