"""A2, Chapter 12, fig:hnd-light. Two tubes with the two hands, and the swing of the light before and after each."""

from _a2_12 import FULL, LIGHT, dial, eye, figure, it, page, sweep, tint, words

COLOURS = "real"
ANGLE = 35                                                # degrees, larger than in a short tube


@figure("a2-12-light-turns-recall", size=(FULL, 2.35), aspect="auto", kind="apparatus",
        alt="Two rows. In each row light goes from a lamp at the left through a tube to an eye at the right. A dial before the tube shows an upright line. Behind the tube "
            "with R carvone the line is turned against the clock, behind the tube with S carvone by the same angle with the clock.")
def light(c):
    page(c, FULL, 2.35)
    for y, name, side in ((4.35, "R", -1), (1.7, "S", 1)):
        c.segment((0.9, y), (12.4, y), color=tint(LIGHT, 0.45), width=2.4, layer=0)
        c.circle((0.55, y), 0.34, fill=tint("#F2C230", 0.35), color="ink", width=1.0)
        dial(c, 2.4, y, 0, 0.62)
        c.path([(4.0, y - 0.45), (8.7, y - 0.45), (8.7, y + 0.45), (4.0, y + 0.45)], closed=True, fill="#DCEAF7", color="ink", width=1.0)
        for x in (4.0, 8.7):
            c.segment((x, y - 0.55), (x, y + 0.55), color="ink", width=1.8)
        words(c, 6.35, y, it(name, "carvone"))
        dial(c, 10.5, y, side * ANGLE, 0.62)
        sweep(c, 10.5, y, 0.78, 0, side * ANGLE)
        words(c, 10.5, y - 0.98, "against the clock" if side < 0 else "with the clock", LIGHT)
        eye(c, 12.85, y, 1.5)
    words(c, 0.1, 5.55, "lamp", "mutedtext", pos="right")
    words(c, 2.4, 5.55, "before", "mutedtext")
    words(c, 6.35, 5.55, "tube", "mutedtext")
    words(c, 10.5, 5.55, "after", "mutedtext")
    words(c, 12.85, 5.55, "eye", "mutedtext")
