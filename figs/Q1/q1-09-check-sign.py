"""Q1, Chapter 9, fig:nud-check-sign. For a check: a level with a neighbour below and one above."""

from _q1_09 import GREY, INK, WIDE, level, page, text

from chb.figlib import figure

H = 2.6
B, BELOW, ABOVE = 0.1, 1.0, 2.0
assert round(1000 * (B * B / BELOW - B * B / ABOVE)) == 5          # meV, the answer in solutions.md


@figure("q1-09-check-sign", size=(WIDE, H), kind="energy-profile",
        alt="Three levels. The middle one is marked. The neighbour below it is 1 eV away and the neighbour above it 2 eV. Both arrows have the coupling 0.1 eV beside them.")
def sign(c):
    page(c, WIDE, H)
    y = lambda e: 2.4 + 1.55 * e
    for e, col, w in ((-BELOW, GREY, 1.8), (0, INK, 2.8), (ABOVE, GREY, 1.8)):
        level(c, 2.2, 7.0, y(e), col, w)
    text(c, 7.1, y(0), "which way?", INK, "right", gap=3)
    for x, e, words in ((3.2, -BELOW, "1 eV"), (3.2, ABOVE, "2 eV")):
        c.path([(x, y(0) + (0.06 if e > 0 else -0.06)), (x, y(e) + (-0.06 if e > 0 else 0.06))], color=INK, width=0.9, arrow="<->")
        text(c, x - 0.05, y(e / 2), words, INK, "left", gap=2)
        text(c, 4.4, y(e / 2), "coupling 0.1 eV", INK, "right", gap=0)
