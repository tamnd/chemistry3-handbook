"""F3, Chapter 1, fig:val-difference-removes-the-zero. Two displays with the same wrong zero, and their difference."""

from _f3_01 import LATER, MEAN, READ, tint

from chb.figlib import WIDE, figure

ZERO, BOWL, FLOUR = 3, 12, 20                          # g, made up so that the pieces can be seen
assert (ZERO + BOWL, ZERO + BOWL + FLOUR) == (15, 35)


@figure("f3-01-difference-removes-the-zero", size=(WIDE, 1.8), kind="drawing",
        alt="Two bars that begin at the same line. The upper one, the display 35 grams, has a piece of 3 grams for the zero, 12 grams for "
            "the container and 20 grams for the powder. The lower one, the display 15 grams, has the same two pieces and no powder. Two "
            "dashed lines show that the difference is the powder.")
def difference_removes_the_zero(c):
    u = 0.42

    def row(y, parts, words):
        x = 0.0
        for name, m, colour in parts:
            w = u * m
            c.polygon([(x, y), (x + w, y), (x + w, y + 1.1), (x, y + 1.1)], color=colour, width=0.9, fill=tint(colour, 0.65))
            c.text((x + w / 2, y + 0.55), name, pos="center")
            x += w
        c.text((-0.3, y + 0.55), words, pos="left", gap=0)

    z, b, p = ("zero", ZERO, MEAN), ("container", BOWL, READ), ("powder", FLOUR, LATER)
    row(1.9, (z, b, p), "display 35 g")
    row(0.0, (z, b), "display 15 g")
    for m in (ZERO + BOWL, ZERO + BOWL + FLOUR):
        c.segment((u * m, 1.9), (u * m, 0.0), color="muted", width=0.8, dash="dashed")
    y = 0.55
    c.arrow((u * 25 - 2.0, y), (u * 15 + 0.05, y), width=0.9)
    c.arrow((u * 25 + 2.0, y), (u * 35 - 0.05, y), width=0.9)
    c.text((u * 25, y), "difference 20 g", pos="center")
