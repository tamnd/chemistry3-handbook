"""Q2, Chapter 1, fig:pln-zoom. Six steps of ten from the total energy of water to the size of a question."""
from _q2_01 import FORCE, FULL, GOOD, HF, HYBRID, STRUT, bar, figure, lines, page

STEPS = ((200000, "200 000", "the whole molecule", HF), (20000, "20 000", "", HF), (2000, "2000", "both bonds, 927", GOOD), (200, "200", "", GOOD),
         (20, "20", "gap 5 to 20: many turns", FORCE), (2, "2", "gap 0.5 to 2: two shapes", FORCE))


@figure("q2-01-zoom-into-the-total", size=(FULL, 3.3), kind="drawing",
        alt="Six horizontal bars under each other. Each shows the last tenth of the bar above it, enlarged ten times. The full lengths are 200,000, 20,000, 2,000, 200, 20 and 2 kilojoules per mole. "
            "Beside the third bar stands both bonds of water, 927. Beside the fifth and the sixth stand gaps between shapes.")
def zoom(c):
    page(c, FULL, 3.3)
    x0, x1, h = 1.85, 8.6, 0.5
    lines(c, 1.6, 8.0, "kJ/mol", pos="left", color="muted")
    for i, (size, words, thing, colour) in enumerate(STEPS):
        y = 7.0 - 1.28 * i
        bar(c, x0, y, x1, y + h, colour, k=0.75)
        c.text((1.6, y + h / 2), STRUT + words, pos="left")
        if thing:
            c.text((8.85, y + h / 2), STRUT + thing, pos="right", color=colour)
        if i < len(STEPS) - 1:
            a = x1 - (x1 - x0) / 10
            bar(c, a, y, x1, y + h, HYBRID, k=0.35, width=0.6)
            c.segment((a, y), (x0, y - 1.28 + h), color=HYBRID, width=0.6, dash="dashed")
            c.segment((x1, y), (x1, y - 1.28 + h), color=HYBRID, width=0.6, dash="dashed")
            assert STEPS[i + 1][0] * 10 == size
    a = x1 - (x1 - x0) * 927 / 2000
    c.segment((a, 7.0 - 2.56 + h + 0.12), (x1, 7.0 - 2.56 + h + 0.12), color=GOOD, width=2.4)
