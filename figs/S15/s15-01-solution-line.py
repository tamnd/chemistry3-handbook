"""S15, Chapter 1, fig:gra-solution-line. Four things on the line of lengths. The foil: 16 micrometres; the others are round guesses."""

from _s15 import MARK, STRUT, page, powers

from chb.figlib import FULL, figure

THINGS = ((1.6e-5, ("foil", r"$1.6 \times 10^{-5}$")), (2e-2, ("coin", r"$2 \times 10^{-2}$")), (2.0, ("door", "2")), (5e3, ("walk", r"$5 \times 10^3$")))


@figure("s15-01-solution-line", size=(FULL, 1.45), kind="graph",
        alt="The line of lengths in metres from ten to the minus six to ten to the four, with four arrows: foil at 1.6 times ten to the minus five, coin at 2 times ten to the minus two, door at 2, and walk at 5 times ten to the three.")
def line(c):
    page(c, FULL, 1.45)
    x_of = powers(c, 0.9, 12.4, 1.2, -6, 4)
    c.text((12.75, 0.3), "m", pos="left", gap=0, color="mutedtext")
    for value, (name, words) in THINGS:
        x = x_of(value)
        c.arrow((x, 2.25), (x, 1.3), color=MARK, width=1.1)
        c.text((x, 3.05), STRUT + name)
        c.label((x, 2.55), words.strip("$"), pos="center", color=MARK)
