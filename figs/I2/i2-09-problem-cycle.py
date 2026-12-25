"""I2, Chapter 9, fig:hsb-cycle. Zinc(II) and iodide in water and in acetonitrile, and the ways between."""

from _i2_09 import FREED, HARD, METAL, STRUT, page, tint

from chb.figlib import FULL, figure


@figure("i2-09-problem-cycle", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A square of four boxes. Above, in water: zinc and iodide on the left, zinc iodide ion on the right, an arrow from left to right with log K1 minus 1.52. Below, in "
            "acetonitrile, the same with 4.5. Arrows go down on both sides, with question marks.")
def cycle(c):
    page(c, FULL, 1.9)
    for y, name, k, hue in ((3.65, "in water", "-1.52", FREED), (0.9, "in acetonitrile", "4.5", HARD)):
        c.text((0.1, y), STRUT + name, pos="right", gap=0, color=hue)
        for x, s in ((4.6, r"\mathrm{Zn^{2+} + I^-}"), (11.4, r"\mathrm{ZnI^+}")):
            c.rounded_rect(x - 1.3, y - 0.42, x + 1.3, y + 0.42, 0.1, color=hue, width=1.1, fill=tint(hue, 0.88))
            c.label((x, y), s, pos="center", gap=0)
        c.arrow((6.05, y), (9.95, y), color=hue, width=1.5)
        c.label((8.0, y + 0.36), rf"\log K_1 = {k}", pos="center", gap=0, color=hue)
    for x, word in ((4.6, "carry two ions"), (11.4, "carry one ion")):
        c.arrow((x, 3.1), (x, 1.45), color=METAL, width=1.5)
        c.text((x - 0.2, 2.28), STRUT + word + "?", pos="left", gap=0, color="mutedtext")
