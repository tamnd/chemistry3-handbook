"""F3, Chapter 9, fig:fit-lab-dead-volume. The full tip that never counts, and an eye at the far edge of the seal."""

from _f3_09 import LINE, READ, tint
from _f3_09_lab import CM

from chb.figlib import WIDE, figure

THICK = 0.8                                      # the seal, in mL of the marks
W = 1.9                                          # half the width of the barrel in this close view
Z = 1.05                                         # the height of 1 mL in this close view
assert abs(THICK * CM - 0.45) < 0.01             # the same seal as in the other drawings


def view(c, low, high, water):
    """The barrel with its tip below, from the mark low to the mark high; the seal ends the water at the volume water."""
    def y(v):
        return Z * (v - low)

    c.polygon([(-W, y(low)), (W, y(low)), (W, y(water)), (-W, y(water))], color=None, fill=tint(READ, 0.6))
    c.polygon([(-W, y(water)), (W, y(water)), (W, y(water + THICK)), (-W, y(water + THICK))], color=None, fill="muted")
    c.polygon([(-0.5, y(water + THICK)), (0.5, y(water + THICK)), (0.5, y(high)), (-0.5, y(high))], width=0.8, fill="white")
    for s in (-1, 1):
        c.segment((s * W, y(low)), (s * W, y(high)), width=1.8)
    for k in range(5 * low, 5 * high + 1):
        long = k % 5 == 0
        c.segment((-W, y(k / 5)), (-W + (0.75 if long else 0.4), y(k / 5)), width=0.8)
        if long:
            c.text((-W - 0.15, y(k / 5)), str(k // 5), pos="left", gap=2)
    return y


@figure("f3-09-lab-dead-volume", size=(WIDE, 2.7), panels=2, cols=2, kind="apparatus",
        alt="Two close views of a barrel. Left: the lower edge of the seal stands at zero, and the narrow tip below it is full of water. "
            "Right: the edge of the seal that touches the water stands at 4.2 millilitres and its far edge at 5. An eye looks at "
            "the far edge.")
def dead_volume(a, b):
    y = view(a, 0, 3, 0)
    a.polygon([(-0.4, 0), (0.4, 0), (0.4, -1.5), (-0.4, -1.5)], color=None, fill=tint(READ, 0.6))
    a.path([(-W, y(0)), (-0.4, 0), (-0.4, -1.5)], width=1.8)
    a.path([(W, y(0)), (0.4, 0), (0.4, -1.5)], width=1.8)
    a.text((0.6, -0.9), "stays full", pos="right", gap=2, color=READ)
    a.caption = "the tip"
    y = view(b, 2, 6, 4.2)
    b.segment((W + 0.2, y(5)), (W + 2.0, y(5)), color=LINE, width=1.2, dash="dashed")
    b.text((W + 2.0, y(5)), "wrong eye", pos="right", gap=2, color=LINE)
    b.segment((W + 0.2, y(4.2)), (W + 2.0, y(4.2)), color="ink", width=1.0, dash="dotted")
    b.text((W + 2.0, y(4.2)), "right eye", pos="right", gap=2)
    b.caption = "the edge"
