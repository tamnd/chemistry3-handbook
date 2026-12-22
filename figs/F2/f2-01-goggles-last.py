"""F2, Chapter 1, fig:rsk-goggles-last. What the last slice still covers when the first five have let the thing through."""

from _f2_01 import CALM, CLOTH, HOT, OIL, person, slice_, tint, words

from chb.figlib import FULL, figure


@figure("f2-01-goggles-last", size=(FULL, 2.3), kind="drawing",
        alt="Five pale slices with an arrow through their holes. Behind them stands a person with goggles. The goggles cover the eyes. The face, the hands and the chest are open.")
def goggles_last(c):
    c.view(0, 13.4, 0, 5.8)
    c.segment((7.2, 0.15), (13.2, 0.15), width=0.9)
    for i in range(5):
        slice_(c, 0.95 + 1.15 * i, 1.7, h=2.6, w=0.42, lean=0.4, holes=[(0.5, 0.5, 0.27)], fill=0.8)
        c.path([(0.95 + 1.15 * i - (0.85 if i == 0 else 0.13), 3.0), (0.95 + 1.15 * i + (0.7 if i < 4 else 1.9), 3.0)], color=HOT, width=2.2, **({"arrow": "->"} if i == 4 else {}))
    words(c, 3.25, 0.9, ["five slices", "that were already open"], color=OIL)
    x, h = 9.3, 5.0
    person(c, x, 0.15, h, cloth=CLOTH[0], arms=[[(-0.12, 0.7), (-0.2, 0.57), (-0.3, 0.6)], [(0.12, 0.7), (0.2, 0.55), (0.14, 0.45)]])
    ey = 0.15 + h * (0.76 + 0.1)
    c.rounded_rect(x - 0.5, ey - 0.2, x + 0.5, ey + 0.24, 0.12, fill=tint(CALM, 0.55), color=CALM, width=1.8)
    c.segment((x, ey - 0.1), (x, ey + 0.14), color=CALM, width=1.0)
    for s in (-1, 1):
        c.circle((x + 0.24 * s, ey), 0.05, fill="ink", color=None)
    words(c, 11.0, ey + 0.2, ["the eyes: covered,", "if the goggles are on"], color=CALM, pos="right")
    c.path([(10.9, ey + 0.05), (x + 0.6, ey + 0.05)], color=CALM, width=0.9, arrow="->")
    for v, u, lines in ((3.72, 0.3, "the face: open"), (2.55, 0.9, "the hands: open")):
        words(c, 11.0, v, lines, color=HOT, pos="right")
        c.path([(10.9, v), (x + u, 4.1 if v > 3 else 2.5)], color=HOT, width=0.9, arrow="->")
