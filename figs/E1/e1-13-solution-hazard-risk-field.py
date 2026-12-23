"""E1, Chapter 13, the figure of the solution of exr:cla-two-sprays. Six products in a field: what each can do, and how likely it is."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, WARN, note, quad

from chb.figlib import BACK, FULL, figure, tint

THINGS = ((0.16, 0.87, "drain cleaner, locked away", "right", BACK_SIDE), (0.85, 0.66, "spray A, by the flame", "left", WARN), (0.16, 0.66, "spray B, in the cool", "right", FRONT),
          (0.8, 0.42, "bathroom cleaner, no lid", "left", BACK_SIDE), (0.42, 0.24, "dish liquid, at the sink", "right", BACK_SIDE), (0.1, 0.07, "a glass of water", "right", BACK_SIDE))


@figure("e1-13-solution-hazard-risk-field", size=(FULL, 2.85), kind="graph",
        alt="A field with two axes without numbers: from left to right how likely, from bottom to top what it can do. Spray A by the flame and spray B in the cool lie "
            "at the same height, B at the left and A at the right. Drain cleaner locked away is highest and at the left. A bathroom cleaner without a lid is in the "
            "middle and at the right. Dish liquid is low, and a glass of water is lowest.")
def field(c):
    page(c, FULL, 2.85)
    x0, y0, w, h = 0.6, 0.9, 12.3, 5.9
    quad(c, x0, y0, x0 + w, y0 + h, color=None, fill=tint(GREY, 0.93), layer=BACK)
    c.segment((x0, y0 + 0.66 * h), (x0 + w, y0 + 0.66 * h), color=GREY, width=0.7, dash="dashed")
    c.arrow((x0, y0), (x0 + w, y0), width=1.0)
    c.arrow((x0, y0), (x0, y0 + h), width=1.0)
    for u, v, name, side, colour in THINGS:
        x, y = x0 + u * w, y0 + v * h
        c.circle((x, y), 0.15, color="ink", width=0.8, fill=colour)
        note(c, x + (0.3 if side == "right" else -0.3), y + 0.28 * (v == 0.66), name, side)
    note(c, x0 + w / 2, 0.45, "how likely it is, with this use", "center", FRONT)
    note(c, x0 + 0.2, y0 + h - 0.2, "what it can do", colour=WARN)
