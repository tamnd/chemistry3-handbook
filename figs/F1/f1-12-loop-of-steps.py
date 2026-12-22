"""F1, Chapter 12, fig:apx-loop. The loop: guess, put in, compare, and round again."""

from _f1_12 import EXACT, MORE, SHORT

from chb.figlib import FULL, figure, tint


def box(c, x0, y0, x1, y1, head, line, col):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(col, 0.90), color=col, width=1.1)
    c.text(((x0 + x1) / 2, y1 - 0.7), head, pos="center", color=col)
    c.label(((x0 + x1) / 2, y0 + 0.95), line, pos="center")


@figure("f1-12-loop-of-steps", size=(0.95 * FULL, 2.1), kind="drawing",
        alt="A row of four boxes. Start: x is the root of K a c. Put in: the new x is the root of K a times c minus the old x. Compare: do new and old agree? "
            "Done: h is x. From compare an arrow marked no runs back above the boxes to put in, with the words the new value becomes the old one.")
def loop(c):
    box(c, 0, 0, 4.4, 3.2, "Start", r"\sqrt{K_\mathrm{a}c}", MORE)
    box(c, 5.7, 0, 11.6, 3.2, "Put in", r"\sqrt{K_\mathrm{a}(c - x_\text{old})}", MORE)
    box(c, 12.9, 0, 17.0, 3.2, "Compare", r"x_\text{new} = x_\text{old}\,?", MORE)
    box(c, 18.6, 0, 21.4, 3.2, "Done", r"h = x", EXACT)
    for a, b in ((4.5, 5.6), (11.7, 12.8), (17.1, 18.5)):
        c.arrow((a, 1.6), (b, 1.6), color="ink", width=1.1)
    c.text((17.8, 2.3), "yes", pos="center", color=EXACT)
    c.polyline([(14.95, 3.3), (14.95, 5.1), (8.65, 5.1)], color="ink", width=1.1)
    c.arrow((8.65, 5.1), (8.65, 3.35), color="ink", width=1.1)
    c.text((15.3, 4.2), "no", pos="right", gap=0, color=SHORT)
    c.text((11.8, 5.8), "the new value becomes the old one", pos="center")
