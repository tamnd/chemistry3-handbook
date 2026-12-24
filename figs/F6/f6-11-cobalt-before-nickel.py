"""F6, Chapter 11, fig:irb-cobalt. Cobalt and nickel on the scale of the weights and on the scale of the places."""

from _f6_11 import FULL, GREEN, GREY, SOURCE, VIOLET, WEIGHTS, bold, figure, page, say, scale


@figure("f6-11-cobalt-before-nickel", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two scales, one above the other. On the upper scale of atomic weights nickel stands at 58.68 to the left of cobalt at 58.97. On the lower scale of places cobalt stands at 27 to the left of nickel at 28. The two lines that join the marks of each metal cross.")
def cobalt(c):
    page(c, FULL, 2.2)
    top = scale(c, 3.0, 13.0, 4.3, 58.5, 59.1, (58.5, 58.6, 58.7, 58.8, 58.9, 59.0, 59.1))
    low = scale(c, 3.0, 13.0, 1.1, 26.5, 28.5, (27, 28))
    for n, name, col in ((27, "cobalt", VIOLET), (28, "nickel", GREEN)):
        a, b = (top(WEIGHTS[n]), 4.3), (low(n), 1.1)
        c.segment((a[0], 3.7), (b[0], b[1] + 0.1), color=col, width=1.6)
        for p in (a, b):
            c.circle(p, 0.13, n=30, color=col, fill=col)
        say(c, a[0], 4.85, bold(name) + f" {WEIGHTS[n]:.2f}", color=col)
    say(c, low(27) - 0.35, 1.6, bold("cobalt"), pos="left", color=VIOLET)
    say(c, low(28) + 0.35, 1.6, bold("nickel"), pos="right", color=GREEN)
    say(c, 0.1, 4.5, [bold("the balance"), "atomic weight"], pos="right", color=GREY)
    say(c, 0.1, 1.3, [bold("the X-ray line"), "place"], pos="right", color=GREY)
