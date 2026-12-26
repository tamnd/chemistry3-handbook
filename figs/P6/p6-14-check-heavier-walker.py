"""P6, Chapter 14, fig:top-heavier-walker. Two lines of atoms with the same crowd; the right atoms have four times the mass."""

from _p6_14 import ball, FULL, GREY, line, MANY, page, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-check-heavier-walker", size=(FULL, 2.2), kind="particles",
        alt="Two rows of eight discs before a red line, with equal distances. The discs on the left are small and carry the letter m, "
        "those on the right are larger and carry 4m. Both have a scale of 1 nanometre.")
def f(c):
    page(c, FULL, 2.2)
    for x0, r, name, color in ((0.5, 0.17, "$m$", WAY), (7.2, 0.27, "$4m$", MANY)):
        for i in range(8):
            ball(c, x0 + 0.35 + 0.66 * i, 3.2, r, color=color)
        line(c, (x0 + 5.45, 2.3), (x0 + 5.45, 4.1))
        c.segment((x0, 2.65), (x0 + 5.45, 2.65), color=GREY, width=0.8)
        words(c, x0 + 2.7, 4.6, f"mass {name}", color=color)
        c.segment((x0 + 0.35, 1.75), (x0 + 0.35 + 2 * 0.66, 1.75), width=1.4)
        words(c, x0 + 1.95, 1.75, "1 nm", pos="right", size=SMALL)
    words(c, 6.7, 0.75, "the same temperature, the same crowd: traffic?")
