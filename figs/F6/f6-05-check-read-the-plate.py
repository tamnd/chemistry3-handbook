"""F6, Chapter 5, fig:tpo-check-plate. Two washing bottles that differ only in the ends of their tubes, for the check on reading a plate."""

from _f6_05 import GLASS, INK, WATER, WOOD, box, figure, page, say, tint


@figure("f6-05-check-read-the-plate", size=(4.77, 2.45), aspect="auto", kind="apparatus",
        alt="Two closed bottles, numbered 1 and 2, each half full of a liquid. In each one a tube comes from the left and a second "
            "tube leads away to the right. In bottle 1 the left tube ends in the liquid and the right tube ends above it. In bottle "
            "2 the left tube ends above the liquid and the right tube ends in the liquid.")
def check_read_the_plate(c):
    page(c, 4.77, 2.45)
    for k, (left, right) in enumerate(((1.45, 3.75), (3.75, 1.45))):
        x = 3.05 + 6.1 * k
        box(c, x - 1.36, 0.95, x + 1.36, 2.75, tint(WATER, 0.55))
        c.path([(x - 1.4, 4.45), (x - 1.4, 0.93), (x + 1.4, 0.93), (x + 1.4, 4.45), (x - 1.4, 4.45)], color=GLASS, width=1.8)
        c.segment((x - 1.36, 2.75), (x + 1.36, 2.75), color=GLASS, width=1.0)
        for s, end in ((-1, left), (1, right)):
            line = [(x + s * 0.65, end), (x + s * 0.65, 5.35), (x + s * 2.35, 5.35)]
            c.path(line, color=GLASS, width=6.5)
            c.path(line, color="white", width=4.3)
            c.segment((x + s * 0.65 - 0.06, end), (x + s * 0.65 + 0.06, end), color="white" if end > 2.75 else tint(WATER, 0.55), width=2.4)
            box(c, x + s * 0.65 - 0.22, 4.38, x + s * 0.65 + 0.22, 4.66, tint(WOOD, 0.4), WOOD, 0.8)
        c.arrow((x - 2.75, 5.85), (x - 1.85, 5.85), color=INK, width=1.4)
        say(c, x - 1.65, 5.85, "gas", pos="right")
        say(c, x, 0.45, rf"\textbf{{{k + 1}}}", size="normalsize")
