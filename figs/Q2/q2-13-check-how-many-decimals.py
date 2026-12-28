"""Q2, Chapter 13, fig:aga-check-decimals. For the check: three numbers as a program prints them, and how far each one moves."""
from _q2_13 import FULL, HYBRID, INK, figure, file, lines, page, tt

CARDS = (("total energy", "−79.7123456789", "hartree", "other machine: 0.000004", "of the same input"), ("gap of two shapes", "3.42716", "kJ/mol", "denser grid: 0.06", "in both directions"), ("share of a shape", "71.3842", "percent", "error of the gap in $G$:", "1 kJ/mol"))


@figure("q2-13-check-how-many-decimals", size=(FULL, 1.7), kind="drawing",
        alt="Three cards, each with a number as the program prints it and what moves it. Total energy, minus 79.7123456789 hartree, another machine moves it by 0.000004. Gap of two shapes, 3.42716 kJ/mol, a denser grid moves it by 0.06. Share of a shape, 71.3842 percent, the error of the gap in G is 1 kJ/mol.")
def chart(c):
    page(c, FULL, 1.7)
    for k, (head, number, unit, a, b) in enumerate(CARDS):
        x = 0.15 + 4.5 * k
        file(c, x, 0.15, x + 4.2, 4.15, color=INK)
        lines(c, x + 2.0, 3.65, head, color="muted")
        lines(c, x + 2.1, 2.7, tt(number))
        lines(c, x + 2.1, 2.15, unit, size="footnotesize")
        lines(c, x + 2.1, 1.05, a, b, color=HYBRID, size="footnotesize")
