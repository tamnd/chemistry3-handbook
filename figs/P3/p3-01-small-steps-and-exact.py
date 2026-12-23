"""P3, Chapter 1, fig:zer-small-steps. The test of the two slopes for dU and for the heat of a small step."""

from _p3 import GIBBS, GREY, HEAT, STOCK, STRUT, page, tint

from chb.figlib import FULL, figure

W, H = FULL, 2.75
ROWS = (("energy", STOCK, r"$a = \tfrac{3}{2}R$", r"$b = 0$", "0", "0", True), ("heat", HEAT, r"$a = \tfrac{3}{2}R$", r"$b = RT/V$", "0", "$R/V$", False))


@figure("p3-01-small-steps-and-exact", size=(W, H), kind="drawing",
        alt="Two rows. Energy: a is three halves R and b is 0. The slope of a with V is 0 and the slope of b with T is 0. They are equal, so there is a function U. Heat: a is three halves R and b "
            "is R T over V. The slope of a with V is 0, the slope of b with T is R over V. They are not equal, so there is no function.")
def slopes(c):
    page(c, W, H)
    c.text((2.8, 6.55), STRUT + r"for each d$T$", color="mutedtext")
    c.text((5.7, 6.55), STRUT + r"for each d$V$", color="mutedtext")
    for k, (name, colour, a, b, sa, sb, same) in enumerate(ROWS):
        y = 5.5 - 3.05 * k
        c.text((0.1, y), STRUT + name, pos="right", gap=0, color=colour)
        for x, words, slope, along in ((2.8, a, sa, "$V$"), (5.7, b, sb, "$T$")):
            c.rounded_rect(x - 1.15, y - 0.42, x + 1.15, y + 0.42, 0.1, color=colour, width=1.0, fill=tint(colour, 0.92))
            c.text((x, y), words)
            c.arrow((x, y - 0.5), (x, y - 1.28), color="muted", width=0.9)
            c.text((x + 0.12, y - 0.86), STRUT + "slope with " + along, pos="right", gap=0, color="mutedtext", size="footnotesize")
            c.text((x, y - 1.62), slope if slope.startswith("$") else f"${slope}$")
        verdict = GIBBS if same else HEAT
        c.text((4.25, y - 1.62), "$=$" if same else r"$\neq$", color=verdict)
        c.arrow((7.95, y - 0.8), (8.7, y - 0.8), color=GREY, width=1.2)
        c.rounded_rect(8.8, y - 1.5, 13.2, y - 0.1, 0.12, color=verdict, width=1.3, fill=tint(verdict, 0.9))
        c.text((11.0, y - 0.55), STRUT + ("the slopes are equal:" if same else "the slopes differ:"), color=verdict)
        c.text((11.0, y - 1.05), STRUT + ("a function: $U$" if same else "no function"), color=verdict)
