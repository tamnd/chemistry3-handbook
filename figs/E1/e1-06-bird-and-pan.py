"""E1, Chapter 6, fig:pan-bird. What to do when a coated pan was forgotten on the heat, in four steps."""

from _e1 import page
from _e1_06 import CHAIN, HOT, STEEL, pan, polar, quad, tint

from chb.figlib import BACK, FILL, FULL, MARK, figure

INK = "#5B6470"


def person(c, x, y, s=1.0):
    c.circle((x, y + 1.55 * s), 0.2 * s, fill=tint(CHAIN, 0.5), color=CHAIN, width=1.0)
    c.segment((x, y + 1.35 * s), (x, y + 0.65 * s), color=CHAIN, width=2.2)
    for d in (-0.26, 0.26):
        c.segment((x, y + 0.65 * s), (x + d * s, y), color=CHAIN, width=2.2)
        c.segment((x, y + 1.2 * s), (x + 1.2 * d * s, y + 0.75 * s), color=CHAIN, width=2.0)


@figure("e1-06-bird-and-pan", size=(FULL, 1.85), kind="drawing",
        alt="Four small pictures with arrows from left to right. First a pan on a stove with its knob turned to off. Second an open window with "
            "air that moves through it. Third a person who goes out of a door and carries a cage with a bird. Fourth a telephone, for the call when "
            "somebody feels ill in the hours after it.")
def bird(c):
    page(c, FULL, 1.85)
    y = 1.3
    # the stove
    quad(c, 0.35, y, 2.95, y + 0.9, color=INK, width=0.9, fill=tint(STEEL, 0.8), layer=FILL)
    pan(c, 0.8, y + 0.95, 1.3, 0.4, 0.13, STEEL, 0.8)
    c.circle((1.0, y + 0.45), 0.23, fill="white", color="ink", width=1.0, layer=MARK)
    c.segment((1.0, y + 0.45), (1.0, y + 0.66), color=HOT, width=2.0, layer=MARK)
    c.text((1.4, y + 0.45), "off", pos="right", gap=0)
    # the window
    x = 4.0
    quad(c, x, y, x + 1.6, y + 2.3, color=INK, width=1.3, fill=tint("#0284C7", 0.8), layer=FILL)
    c.path([(x + 1.6, y), (x + 2.15, y - 0.22), (x + 2.15, y + 2.08), (x + 1.6, y + 2.3)], closed=True, color=INK, width=1.3, fill=tint("#0284C7", 0.9), layer=FILL)
    for k in range(3):
        c.arrow((x + 0.95, y + 0.55 + 0.6 * k), (x + 0.2, y + 0.75 + 0.6 * k), color="#0284C7", width=1.2)
    # the door
    x = 7.5
    quad(c, x, y, x + 1.0, y + 2.3, color=INK, width=1.3, fill=tint(INK, 0.8), layer=BACK)
    person(c, x + 1.35, y, 1.15)
    q = (x + 2.05, y + 0.25)
    quad(c, q[0] - 0.33, q[1], q[0] + 0.33, q[1] + 0.6, color="ink", width=0.9)
    c.segment((x + 1.7, y + 0.87), (q[0], q[1] + 0.6), color="ink", width=0.9)
    for d in (-0.2, 0.2):
        c.segment((q[0] + d, q[1]), (q[0] + d, q[1] + 0.6), color="ink", width=0.6)
    c.circle((q[0], q[1] + 0.22), 0.13, fill="#E0A100", color="#A87900", width=0.6, layer=MARK)
    c.circle((q[0] + 0.1, q[1] + 0.39), 0.08, fill="#E0A100", color="#A87900", width=0.6, layer=MARK)
    # the telephone
    x = 11.4
    quad(c, x, y + 0.1, x + 1.1, y + 2.1, color="ink", width=1.3, fill="white", layer=FILL)
    for i in range(3):
        for j in range(4):
            c.circle((x + 0.25 + 0.3 * i, y + 0.38 + 0.28 * j), 0.075, fill=INK, color=None, layer=MARK)
    quad(c, x + 0.17, y + 1.5, x + 0.93, y + 1.95, color=INK, width=0.7, fill=tint("#0284C7", 0.8), layer=MARK)
    for a in (35, 60, 85):
        p = polar((x + 1.05, y + 1.95), a - 30, 0.32)
        c.segment(p, polar(p, a - 30, 0.25), color=HOT, width=1.3)
    for x in (3.15, 6.65, 10.25):
        c.arrow((x + 0.1, y + 1.2), (x + 0.55, y + 1.2), color="mutedtext", width=1.2)
    for x, a, b in ((1.65, "heat off,", "the pan stays"), (5.05, "open", "the windows"), (8.6, "everybody out,", "the animals too"), (11.95, "ill later?", "Call for help")):
        c.text((x, 0.75), a, pos="center")
        c.text((x, 0.3), b, pos="center")
