"""P1, Chapter 4, fig:nuc-problem-draw-paths. Two atoms and the start of three paths in each, for the reader to finish."""

from _p1_04 import NEG, POS

from chb.figlib import BACK, WIDE, figure, tint


@figure("p1-04-problem-draw-paths", size=(WIDE, 1.95), panels=2, kind="drawing",
        alt="Two atoms of the same size. In the left one the positive charge fills the ball, in the right one it is a dot in "
            "the middle. Three arrows, 1, 2 and 3, come from the left in each: 1 near the upper edge, 2 a little above the "
            "middle, 3 at the middle. Their paths through the atoms are not drawn.")
def draw_paths(a, b):
    for c, spread in ((a, True), (b, False)):
        c.view(-2.35, 1.35, -1.25, 1.25)
        c.circle((0, 0), 1.0, color="muted", width=0.7, fill=tint(POS, 0.72) if spread else tint(NEG, 0.9), layer=BACK)
        if not spread:
            c.circle((0, 0), 0.05, color=None, fill=POS)
        for n, y in ((1, 0.7), (2, 0.22), (3, 0.0)):
            c.arrow((-1.9, y), (-1.12, y), color="ink", width=0.9)
            c.text((-1.92, y - (0.05 if n == 3 else -0.02)), str(n), pos="left", gap=2, size="footnotesize")
    a.caption, b.caption = "charge in a ball", "charge in a point"
