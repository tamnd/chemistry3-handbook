"""F6, Chapter 10, fig:dye-tea-scale. A scale for the eye, from white over five browns."""

from _f6_10 import GREY, SOFT, TEA, bold, figure, page, rect, say, tint

WIDTH = 0.85 * 5.3
SHARE = (1.0, 0.8, 0.62, 0.44, 0.24, 0.0)               # the share of white in each field


@figure("f6-10-lab-tea-scale", size=(WIDTH, 1.25), aspect="auto", kind="graph",
        alt="Six fields side by side with the numbers 0 to 5. Field 0 is white, and the brown grows darker step by step to field 5. Under 0 stands as the dry piece, under 5 stands as strong tea.")
def scale(c):
    page(c, WIDTH, 1.25)
    step = 1.88
    for k, white in enumerate(SHARE):
        x = 0.08 + step * k
        rect(c, x, 1.05, x + step - 0.12, 2.55, GREY, "white" if white == 1.0 else tint(TEA, white), 0.9)
        say(c, x + step / 2 - 0.06, 2.85, bold(str(k)), size="small")
    say(c, 0.08, 0.65, "as the dry piece", pos="right", color=GREY)
    say(c, 0.08 + 6 * step - 0.12, 0.65, "as strong tea", pos="left", color=GREY)
    c.arrow((3.6, 0.65), (7.9, 0.65), color=SOFT, width=1.4)
    say(c, 5.75, 0.25, "darker", color=GREY)
