"""Q2, Chapter 13, fig:aga-opening. The names of the fifteen programs around one question."""
from _q2_13 import FULL, HYBRID, INK, PROGRAMS, card, figure, lines, page, tint

SPOTS = [(i, 0) for i in range(5)] + [(i, 1) for i in range(5)] + [(i, 2) for i in range(5)]


@figure("q2-13-opening-fifteen-squares", size=(FULL, 2.7), kind="drawing",
        alt="A card with the question: how much room does one atom of silver take? Below it fifteen squares in three rows, each with the name of a program: " + ", ".join(PROGRAMS) + ".")
def chart(c):
    page(c, FULL, 2.7)
    card(c, 1.6, 5.5, 11.86, 6.7, color=INK, fill=tint(INK, 0.94), width=1.0)
    lines(c, 6.73, 6.1, "How much room does one atom of silver take?", size="large")
    for name, (i, j) in zip(PROGRAMS, SPOTS, strict=True):
        x, y = 0.18 + 2.65 * i, 3.6 - 1.7 * j
        card(c, x, y, x + 2.5, y + 1.4, color=HYBRID, fill=tint(HYBRID, 0.9), width=1.0)
        w = name.split()
        lines(c, x + 1.25, y + 0.7 + 0.21 * (len(w) - 1), *w)
