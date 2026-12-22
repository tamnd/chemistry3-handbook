"""P1, Chapter 14, fig:sti-drop-on-its-neck. A drop that hangs from a tip, and a cut through a dome of water, with the forces."""

from _p1_14 import COLD, HOT, PULL
from _p1_14_lab import RIM, dome

from chb.figlib import FILL, FULL, figure, tint

WATER = tint(COLD, 0.82)


@figure("p1-14-drop-on-its-neck", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.3), kind="drawing",
        alt="Left: a drop hangs from the tip of a syringe. At both sides of its neck an arrow points up, the pull of the "
            "surface, and one arrow points down from the drop, its weight. Right: a cut through a dome of water on a coin. At "
            "the cut, arrows from the left half press on the right half, longer at the bottom than at the top. On top one "
            "arrow points back to the left, the pull of the surface.")
def drop_on_its_neck(a, b):
    a.view(-5.6, 5.6, -7.6, 4.0)
    a.path([(-2.0, 0), (-2.6, 3.8), (2.6, 3.8), (2.0, 0)], closed=True, width=1.0, fill="white")
    half = [(2.0, 0), (1.85, -0.7), (1.8, -1.2), (2.1, -2.0), (2.65, -3.0), (2.75, -4.0), (2.2, -5.0), (1.2, -5.6), (0, -5.8)]
    ring = [(-x, y) for x, y in half[:-1]] + half[::-1]
    a.path(ring, closed=True, smooth=True, color=None, fill=WATER, layer=FILL)
    a.path(ring, smooth=True, width=1.1, color=COLD)
    a.segment((-2.0, 0), (2.0, 0), width=1.0)
    for s in (-1, 1):
        a.arrow((s * 1.85, -1.2), (s * 1.85, 1.7), color=PULL, width=1.6)
    a.label((2.75, 0.9), r"\gamma", color=PULL, pos="right", gap=3)
    a.label((-2.75, 0.9), r"\gamma", color=PULL, pos="left", gap=3)
    a.arrow((0, -3.3), (0, -7.3), color=HOT, width=1.6)
    a.label((0, -6.7), "mg", color=HOT, pos="right", gap=5)
    a.text((2.6, -1.4), "the neck", pos="right", size="footnotesize")
    a.caption = "a drop on its neck"

    b.view(-13.5, 13.5, -4.2, 9.0)
    right = dome(90)[::12] + [(RIM, 0.0)]
    top = right[0][1]
    b.path([(0, 0)] + right, closed=True, color=None, fill=WATER, layer=FILL)
    b.path(right, width=1.3, color=COLD)
    b.path([(-r, z) for r, z in right], width=1.0, color=COLD, dash="dashed")
    b.polygon([(-RIM, 0), (RIM, 0), (RIM, -1.6), (-RIM, -1.6)], fill=tint("muted", 0.6), width=0.9)
    b.text((0, -2.7), "coin", pos="center", size="footnotesize")
    b.segment((0, 0), (0, top), width=1.2)
    for i in range(4):                                  # the pressure grows with the depth
        z = top * (1 - (i + 0.75) / 4)
        long = 5.4 * (1 - z / top)
        b.arrow((-long, z), (-0.1, z), color=HOT, width=1.3)
    b.arrow((0, top), (-5.2, top), color=PULL, width=1.7)
    b.label((-5.4, top + 0.2), r"\gamma", color=PULL, pos="left", gap=2)
    b.text((0.6, top + 1.4), "the surface pulls back", color=PULL, pos="center", size="footnotesize")
    b.text((5.6, 1.9), "the half we look at", pos="center", size="footnotesize")
    b.text((-6.0, 1.0), "pressure", color=HOT, pos="left", size="footnotesize")
    b.caption = "a cut through the dome"
