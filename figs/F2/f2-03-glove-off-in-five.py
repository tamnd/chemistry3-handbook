"""F2, Chapter 3, fig:eha-glove-off. Five steps to take off two gloves without a touch of the outside. The outside is dark and the inside is light."""

from _f2_03 import GLOVE, INSIDE, PALM, STEEL, THUMB, drop, fist, limbs, open_hand, pinch_hand, place, skin_colours, spline

from chb.figlib import FULL, figure, tint

LIGHT = {"fill": tint(INSIDE, 0.55), "edge": GLOVE}


def bag(c, at, r, fill, k=1.0):
    """A glove that is a ball or a bag now."""
    pts = [(-1, 0.1), (-0.8, 0.75), (-0.25, 0.9), (0.1, 0.72), (0.6, 0.92), (1.0, 0.35), (0.85, -0.45), (0.3, -0.85), (-0.4, -0.75), (-0.9, -0.45)]
    c.polygon(place(spline([(u, v * k) for u, v in pts], 5, closed=True), at, r), fill=fill, color=GLOVE, width=0.9)


@figure("f2-03-glove-off-in-five", size=(FULL, 2.3), kind="drawing",
        alt="Five pictures with numbers. 1: a gloved hand pinches the outside of the other glove at the wrist. 2: the glove is pulled over the fingers and turns inside "
            "out, so that its light inside shows. 3: the gloved hand holds the light ball in its fist, and the other hand is bare. 4: a bare finger slides under the edge "
            "of the second glove, on the inside. 5: both gloves are one light bag, with the first inside it, over a bin, and below there is a tap with water for the hands.")
def off(c):
    c.view(0, 13.4, 0, 5.75)
    w = 2.68
    for i in range(5):
        c.text((w * i + 0.15, 5.4), str(i + 1), pos="right", gap=0)
        if i:
            c.segment((w * i, 0.1), (w * i, 5.6), color="light", width=0.8)
    # 1 pinch at the wrist, outside
    open_hand(c, (1.0, 2.35), 1.15, arm=1.6)
    pinch_hand(c, (1.36, 2.0), 0.66, angle=-25, arm=0.25)
    # 2 pulled over the fingers: the palm is bare, the inside of the glove shows
    at = (w + 1.0, 1.75)
    limbs(c, [((0, -1.2), (0, 0.12), 0.27, 0.25), *PALM, *THUMB[:1]], at, 1.15, **skin_colours())
    limbs(c, [((0, 0.72), (0, 1.55), 0.47, 0.42)], at, 1.15, **LIGHT)
    limbs(c, [((-0.24, 1.7), (-0.28, 2.1), 0.11, 0.09), ((0.0, 1.75), (0.02, 2.25), 0.11, 0.09), ((0.24, 1.7), (0.3, 2.05), 0.11, 0.09)], at, 1.15, fill=tint(GLOVE, 0.35), edge=GLOVE)
    pinch_hand(c, (w + 1.4, 2.85), 0.66, angle=-25, arm=0.25)
    c.path([(w + 0.25, 2.35), (w + 0.25, 3.6)], width=1.0, arrow="->")
    # 3 the ball is in the fist
    at = (2 * w + 1.85, 1.5)
    bag(c, (at[0], at[1] + 1.35), 0.55, tint(INSIDE, 0.55))
    fist(c, at, 1.05, arm=1.0)
    open_hand(c, (2 * w + 0.68, 2.6), 0.8, gloved=False, arm=2.2)
    # 4 a bare finger under the edge
    at = (3 * w + 1.9, 2.75)
    bag(c, (at[0], at[1] + 1.35), 0.55, tint(INSIDE, 0.55))
    limbs(c, [((0, -2.2), (0, 0.12), 0.27, 0.25)], at, 1.05, **skin_colours())
    fx, fy = 3 * w + 1.72, 2.5
    limbs(c, [((-0.55, -1.35), (-0.45, -0.75), 0.22, 0.24), ((-0.4, -0.62), (0.0, 0.1), 0.1, 0.085), ((-0.62, -0.7), (-0.68, -0.3), 0.09, 0.08), ((-0.28, -0.85), (-0.12, -0.72), 0.1, 0.09)],
          (fx, fy), 1.05, **skin_colours())
    fist(c, at, 1.05, arm=0.1)
    c.path([(3 * w + 0.45, 2.5), (3 * w + 0.45, 3.7)], width=1.0, arrow="->")
    # 5 one bag, a bin, water
    x = 4 * w + 1.3
    bag(c, (x, 4.55), 0.68, tint(INSIDE, 0.55))
    bag(c, (x + 0.05, 4.5), 0.34, tint(INSIDE, 0.1))
    c.path([(x, 3.8), (x, 3.3)], width=1.0, arrow="->")
    c.polygon([(x - 0.7, 3.1), (x + 0.7, 3.1), (x + 0.55, 1.95), (x - 0.55, 1.95)], fill=tint(STEEL, 0.75), width=1.0)
    c.path([(x - 0.95, 1.45), (x - 0.1, 1.45), (x + 0.02, 1.38), (x + 0.02, 1.2)], color=STEEL, width=3.2)
    for k in range(3):
        drop(c, (x + 0.02, 0.88 - 0.32 * k), 0.07, colour="#3B78A8")


