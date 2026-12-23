"""A2, Chapter 6, fig:cnm-magnet-room. A room with an NMR magnet from above, without a scale: the vessel, the 5 gauss line on the floor, the desk, the door, and the
things that stay outside."""

from _a2 import CARBON, GREY, WRONG, page, tint
from _a2_06 import lines, words

from chb.figlib import FULL, figure

H = 3.0


@figure("a2-06-magnet-room", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A room from above. In the middle a round vessel, the magnet, inside a dashed circle on the floor marked 5 gauss. A desk with a computer stands outside the circle. The door is on the left. "
            "Outside the door lie keys, a telephone and a spanner, with the words: these stay outside, and so do people with a pacemaker or an implant.")
def room(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 5.0, 13.2, 0.3, 7.3
    c.path([(x0, 3.0), (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, 4.6)], width=3.0)
    c.path([(x0, 4.6), (x0 - 1.15, 4.15)], width=1.6)                              # the open door
    words(c, x0 + 0.2, 3.8, "door", "mutedtext", pos="right", gap=0)
    u, v = 9.6, 4.3
    c.circle((u, v), 2.4, color=WRONG, width=1.8, dash="dashed", fill=tint(WRONG, 0.95))
    c.circle((u, v), 0.85, color=GREY, width=1.4, fill=tint(GREY, 0.7))
    c.circle((u, v), 0.16, color="ink", width=1.0, fill="white")
    lines(c, u, v + 1.45, ("magnet,", "always on")[:1])
    words(c, u, v - 1.25, "always on")
    words(c, u, v - 1.95, "5 gauss line", WRONG)
    c.rounded_rect(11.1, 0.55, 12.9, 1.35, 0.06, color=CARBON, width=1.0, fill=tint(CARBON, 0.88))
    words(c, 12.0, 0.95, "desk")
    lines(c, 0.1, 6.95, ("These stay outside:",), pos="right")
    k = (0.5, 5.9)                                                                # a key
    c.circle(k, 0.2, width=1.6)
    c.path([(0.7, 5.9), (1.35, 5.9), (1.35, 5.7)], width=1.6)
    c.segment((1.15, 5.9), (1.15, 5.75), width=1.6)
    words(c, 1.75, 5.85, "keys, coins", pos="right", gap=0)
    c.rounded_rect(0.6, 4.55, 1.05, 5.3, 0.08, width=1.4)                          # a telephone
    c.rounded_rect(0.67, 4.7, 0.98, 5.17, 0.02, width=0.6, fill=tint(GREY, 0.8))
    words(c, 1.75, 4.95, "telephones", pos="right", gap=0)
    c.segment((0.45, 3.65), (1.15, 4.0), width=2.6)                                # a spanner
    c.path([(1.4, 4.28), (1.18, 4.17), (1.15, 4.0), (1.27, 3.88), (1.5, 3.95)], width=1.8)
    words(c, 1.75, 3.95, "iron tools", pos="right", gap=0)
    lines(c, 0.1, 2.9, ("people with a pacemaker", "or another implant,", "until the staff", "have said yes"), pos="right")
