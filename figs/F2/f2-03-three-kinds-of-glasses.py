"""F2, Chapter 3, fig:eha-three-kinds-of-glasses. Three heads from the side: which drops reach the eye."""

from _f2_03 import GOOD, LIQUID, goggles, head, own_glasses, place, safety_glasses, way

from chb.figlib import FULL, figure, tint

S = 1.45


def side(c, at, blocked):
    """A drop that comes from the side, towards the reader's own eye: a ring at the edge of the eye."""
    p = place([(0.3, 0.27)], at, S)[0]
    colour = GOOD if blocked else LIQUID
    c.circle(p, 0.15, fill=tint(colour, 0.7), color=colour, width=1.0)
    if blocked:
        c.segment((p[0] - 0.09, p[1] - 0.09), (p[0] + 0.09, p[1] + 0.09), color=colour, width=1.0)
        c.segment((p[0] - 0.09, p[1] + 0.09), (p[0] + 0.09, p[1] - 0.09), color=colour, width=1.0)
    else:
        c.circle(p, 0.05, fill=colour, color=None)


@figure("f2-03-three-kinds-of-glasses", size=(FULL, 2.45), kind="drawing",
        alt="Three heads from the side. With own glasses the drop from the front is stopped, and the drops from the side and from above reach the eye. With "
            "safety glasses the drops from the front and from the side are stopped, and the drop from above still gets in behind the lens. With goggles all three "
            "are stopped.")
def three(c):
    c.view(0, 13.4, 0, 6.2)
    for i, (words, wear, closed) in enumerate((("own glasses", own_glasses, (1, 0, 0)), ("safety glasses", safety_glasses, (1, 1, 0)), ("goggles", goggles, (1, 1, 1)))):
        at = (1.6 + 4.5 * i, 2.75)
        head(c, at, S)
        wear(c, at, S)
        fx = 0.93 if wear is goggles else 0.81
        way(c, place([(1.75, 0.27), (fx, 0.27)], at, S), blocked=bool(closed[0]))
        side(c, at, bool(closed[1]))
        way(c, place([(0.75, 1.55), (0.72, 0.72)] if closed[2] else [(0.78, 1.55), (0.66, 0.9), (0.6, 0.38)], at, S), blocked=bool(closed[2]))
        c.text((at[0] + 0.1, 0.55), words, gap=0)
    for x, colour, words in ((2.2, LIQUID, "gets to the eye"), (7.2, GOOD, "is stopped")):
        c.segment((x, 5.95), (x + 0.6, 5.95), color=colour, width=1.4, dash="solid" if colour == LIQUID else "dashed")
        c.text((x + 0.7, 5.95), words, pos="right", gap=2)
