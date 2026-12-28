"""Q2, Chapter 8, fig:sur-how-far. The error of a smooth body for four kinds of question, and a factor of ten."""
from _q2_08 import BAD, FORCE, FULL, GOOD, HYBRID, STRUT, bar, figure, lines, page

KCAL = 4.184


@figure("q2-08-how-far-to-trust", size=(FULL, 2.9), kind="graph",
        alt="Bars on a scale from 0 to 50 kJ/mol. A small neutral molecule: 2.5 to 4. A difference between two similar ones: no fixed number, the errors cancel in part. A single ion: 17. A reaction in which the charge moves: 49, the gap between two calculations with a box of water. Below, a factor of ten in an equilibrium constant: 5.7.")
def chart(c):
    page(c, FULL, 2.9)
    x0, u = 5.5, 7.4 / 50
    for t in range(0, 51, 10):
        c.segment((x0 + u * t, 1.1), (x0 + u * t, 6.7), color="light" if t else "ink", width=0.7)
        lines(c, x0 + u * t, 0.8, str(t), size="footnotesize")
    gap = (38.3 - 26.6) * KCAL
    assert abs(gap - 49) < 0.1
    for y, words, a, b, col, w in ((6.15, ("small neutral molecule",), 2.5, 4.0, GOOD, "2.5 to 4"), (5.15, ("difference between two", "of one kind"), 0, 0, GOOD, "the errors cancel in part"),
                                   (4.05, ("single ion",), 0, 17, FORCE, "17"), (3.05, ("reaction, charge moves"), 0, gap, BAD, ""), (1.75, ("a factor of ten in $K$",), 0, 5.708, HYBRID, "5.7")):
        words = (words,) if isinstance(words, str) else words
        lines(c, x0 - 0.25, y + 0.21 * (len(words) - 1), *words, pos="left", step=0.42)
        if b:
            bar(c, x0 + u * a if a else x0, y - 0.26, x0 + u * b, y + 0.26, col, k=0.5)
        c.text((x0 + u * b + 0.15, y), STRUT + w, pos="right", gap=0, color=col)
    c.text((x0 + u * 24, 3.05), STRUT + "49, between two boxes of water", pos="center", gap=0, halo=False)
    c.segment((0.3, 2.4), (13.1, 2.4), color="muted", width=0.7, dash="dashed")
    lines(c, x0 + u * 25, 0.3, "kJ/mol", size="footnotesize", color="muted")
