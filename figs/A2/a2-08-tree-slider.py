"""A2, Chapter 8, fig:cpl-tree-slider. The still picture of the moving figure: a tree with three pairs of steps."""

from _a2_08 import FULL, GREY, STRUT, branches, drawn, figure, page

HZ = 0.21


@figure("a2-08-tree-slider", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Three trees side by side with their signals. With 12 and 4 Hz there are four lines of the same height. With 8.5 and 8.0 Hz the two in the middle are one "
            "broad line. With 8 and 8 Hz there are three lines, and the middle one is twice as high.")
def slider(c):
    page(c, FULL, 3.0)
    for k, (steps, words) in enumerate((((12, 4), "four lines"), ((8.5, 8.0), "it looks like three"), ((8, 8), "three lines"))):
        x = 2.2 + 4.52 * k
        c.text((x, 7.3), STRUT + f"{steps[0]} Hz and {steps[1]} Hz")
        branches(c, x, 6.9, 0.85, steps, HZ)
        c.segment((x - 2.05, 1.0), (x + 2.05, 1.0), color="ink", width=0.7)
        lines = [(a * steps[0] / 2 + b * steps[1] / 2, 0.25) for a in (-1, 1) for b in (-1, 1)]
        drawn(c, lambda f, x=x: x + f * HZ, 1.0, 2.6, lines, -9.7, 9.7, 1.0, 0.5)
        c.text((x, 0.5), STRUT + words, color=GREY)
