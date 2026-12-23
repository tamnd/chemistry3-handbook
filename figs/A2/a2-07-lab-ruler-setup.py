"""A2, Chapter 7, fig:shi-lab-setup. A sheet, the ruler with its zero on the reference, and the note sheet."""

from _a2_07 import ALIEN, FULL, GREY, STRUT, Sheet, figure, page, triangle


@figure("a2-07-lab-ruler-setup", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="On the left a sheet with an axis from 4 to 0 ppm and one triangle. A ruler lies under the axis, turned round, so that its zero is at "
            "0 ppm and its numbers grow to the left. A dashed line goes from the middle of the triangle to the ruler. On the right lies a "
            "note sheet with the columns signal, millimetres, ppm and squares.")
def setup(c):
    page(c, FULL, 2.6)
    s = Sheet(c, (0.7, 6.7, 3.0, 6.1), 4, 0, "proton", range(5), "", mark=False)
    triangle(c, s.x(2.31), 3.0, 4, 10)
    c.rounded_rect(0.3, 0.95, 7.0, 2.2, 0.06, color="#92400E", width=1.2, fill="#FEF3C7")
    for mm in range(0, 61):                                   # the page is drawn at 1.5 cm for each ppm, so a tick is a millimetre
        x = 6.7 - mm / 10
        c.segment((x, 2.2), (x, 2.2 - (0.45 if mm % 10 == 0 else 0.33 if mm % 5 == 0 else 0.2)), color="ink", width=0.6)
        if mm % 10 == 0:
            c.text((x, 1.45), STRUT + str(mm))
    c.segment((s.x(2.31), 5.5), (s.x(2.31), 1.85), color=ALIEN, width=1.2, dash="dashed")
    c.segment((6.7, 4.0), (6.7, 3.05), color=ALIEN, width=1.2, dash="dashed")
    c.segment((6.7, 2.45), (6.7, 1.85), color=ALIEN, width=1.2, dash="dashed")
    c.text((6.6, 4.3), STRUT + "zero on zero", color=ALIEN, pos="left", gap=0)
    c.text((s.x(2.31), 5.85), STRUT + "read here", color=ALIEN)
    c.text((3.65, 0.45), STRUT + "the ruler is turned round", color="mutedtext")
    x0, x1 = 7.7, 13.4
    c.rounded_rect(x0, 0.5, x1, 6.1, 0.08, color=GREY, width=1.0, fill="white")
    cols = (0.75, 2.05, 3.25, 4.65)
    for x, words in zip(cols, ("signal", "mm", "ppm", "squares"), strict=True):
        c.text((x0 + x, 5.7), STRUT + words)
    for k, words in enumerate(("A 1", "A 2", "B 1", "C 1", "C 2", "C 3")):
        y = 4.95 - 0.77 * k
        c.segment((x0 + 0.2, y + 0.4), (x1 - 0.2, y + 0.4), color=GREY, width=0.5)
        c.text((x0 + 0.75, y), STRUT + words, color="mutedtext")
    for x in (1.45, 2.65, 3.85):
        c.segment((x0 + x, 0.7), (x0 + x, 5.9), color=GREY, width=0.5)
