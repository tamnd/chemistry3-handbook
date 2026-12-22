"""F1, Chapter 2, fig:lgs-which-power. Five numbers and their logarithms, with the two directions."""

from _f1_02 import BLUE, GREEN, RED, lg

from chb.figlib import FULL, figure, tint

PAIRS = (("0.01", 0.01, "-2"), ("1", 1, "0"), ("2", 2, "0.301"), ("1{,}000", 1000, "3"), ("10^9", 1e9, "9"))


@figure("f1-02-which-power", size=(FULL, 1.85), kind="drawing",
        alt="Two rows of five boxes. The upper row has the numbers 0.01, 1, 2, 1,000 and ten to the 9. The lower row has their logarithms, "
            "minus 2, 0, 0.301, 3 and 9. An arrow down between the rows says: ten to which power? An arrow up says: ten to this power.")
def which_power(c):
    for i, (words, value, answer) in enumerate(PAIRS):
        assert abs(lg(value) - float(answer)) < 1e-3
        x = 5.0 + 3.3 * i
        for y, t, colour in ((4.4, words, BLUE), (0.6, answer, GREEN)):
            c.rounded_rect(x - 1.3, y - 0.7, x + 1.3, y + 0.7, 0.25, fill=tint(colour, 0.82), color=colour, width=0.9)
            c.label((x, y), t, pos="center")
        c.arrow((x - 0.35, 3.5), (x - 0.35, 1.5), color=GREEN, width=1.1)
        c.arrow((x + 0.35, 1.5), (x + 0.35, 3.5), color=RED, width=1.1)
    c.text((3.2, 4.4), "the number", pos="left", gap=0, color=BLUE)
    c.text((3.2, 0.6), "the exponent", pos="left", gap=0, color=GREEN)
    c.text((3.2, 2.85), r"down: $\log_{10}$", pos="left", gap=0, color=GREEN)
    c.text((3.2, 2.0), r"up: $10^{\,y}$", pos="left", gap=0, color=RED)
