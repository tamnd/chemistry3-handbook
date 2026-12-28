"""P8, Chapter 11, fig:dlv-spring. A ball on a thin beam, a second ball, and a ray of light that shows the bend"""

from _p8_11 import BACK, BLUE, ORANGE, RED, WATER, arrow, grain, page, pull, push, tint, words

from chb.figlib import figure


@figure("p8-11-grain-on-a-spring", size=(5.3, 3.0), kind="apparatus",
     alt="A thin beam sticks out from a block at the left. A ball hangs under its free end, and a second ball sits below it on a floor in water. A ray of light comes from a lamp, is turned back by the beam, and falls on a screen at the right. When the beam bends up, the spot of light moves on the screen.")
def grain_on_a_spring(c):
    page(c, 5.3, 3.0)
    c.polygon([(0.3, 0.9), (9.4, 0.9), (9.4, 4.6), (0.3, 4.6)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
    c.segment((0.3, 0.9), (9.4, 0.9), width=2.0)
    c.polygon([(0.3, 3.3), (1.5, 3.3), (1.5, 4.1), (0.3, 4.1)], fill=tint("ink", 0.6), color="ink", width=1.0)
    beam = lambda up: [(1.5 + 0.1 * k, 3.7 + up * (k / 49) ** 2) for k in range(50)]
    c.path(beam(0.0), color="mutedtext", width=1.0, dash="dashed")
    c.path(beam(0.45), color="ink", width=2.4)
    tip = beam(0.45)[-1]
    grain(c, tip[0] - 0.1, tip[1] - 0.72, 0.66)
    grain(c, tip[0] - 0.1, 1.56, 0.66)
    arrow(c, (7.4, 2.35), (7.4, 3.3), ORANGE, 2.0)
    words(c, 7.6, 2.8, "push", pos="right", colour=ORANGE)
    arrow(c, (4.6, 3.3), (4.6, 2.35), BLUE, 2.0)
    words(c, 4.4, 2.8, "pull", pos="left", colour=BLUE)
    words(c, 2.9, 4.3, "thin beam", size="small")
    words(c, 1.7, 1.5, "water", size="small", colour=WATER)
    c.polygon([(3.6, 6.4), (4.3, 6.8), (4.05, 7.25), (3.35, 6.85)], fill=tint(ORANGE, 0.6), color=ORANGE, width=1.0)
    words(c, 3.2, 7.0, "lamp", pos="left", size="small")
    HIT = (tip[0] - 0.25, tip[1] + 0.02)
    c.path([(4.17, 6.6), HIT], color=RED, width=1.6)
    arrow(c, HIT, (11.9, 6.35), RED, 1.6)
    c.path([HIT, (11.9, 5.55)], color=tint(RED, 0.4), width=1.0, dash="dashed")
    c.segment((12.0, 4.7), (12.0, 7.2), width=2.4)
    words(c, 12.0, 4.35, "screen", size="small")
    arrow(c, (12.4, 5.6), (12.4, 6.3), RED, 1.4)
    words(c, 6.6, 0.45, "not to scale", size="small", colour="mutedtext")
