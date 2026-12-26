"""P5, Chapter 7, fig:ram-wrong. The molecule does not take the photon and send another one; the cloud swings while light passes."""

from _p5 import GREY, SHAKE, STRUT, TURN, atom, cross, hook, page, photon
from _p5_07 import cloud

from chb.figlib import figure


def nitrogen(c, x, y, half=0.45, long=1.15, wide=0.75, dash="solid"):
    cloud(c, x, y, long, wide, dash=dash)
    c.segment((x - half, y), (x + half, y), color=GREY, width=2.2)
    atom(c, x - half, y, "N")
    atom(c, x + half, y, "N")


@figure("p5-07-wrong-swallow-and-spit", size=(5.3, 2.7), kind="drawing",
        alt="Left, crossed out, three moments from top to bottom: a wave goes into a molecule, the molecule holds it with a question mark, a longer wave comes out later. Right, with a hook, one single moment: a wave passes over the molecule, its cloud is drawn small and large, and two waves leave at the same time, the lamp's own to the right and a slower one to the side.")
def wrong(c):
    page(c, 5.3, 2.7)
    c.segment((6.3, 0.3), (6.3, 6.6), color="light", width=0.7)
    cross(c, 0.6, 6.35, r=0.22)
    hook(c, 6.95, 6.35, r=0.24)
    c.text((1.1, 6.35), STRUT + "first in, a stop, then out", pos="right", gap=0)
    c.text((7.4, 6.35), STRUT + "one event, no stop", pos="right", gap=0)
    for y in (5.1, 3.2, 1.3):
        nitrogen(c, 3.3, y, long=0.95, wide=0.62)
    photon(c, (0.5, 5.1), (2.25, 5.1), waves=5)
    c.text((4.45, 3.2), STRUT + "waits?", pos="right", color="mutedtext", gap=0)
    photon(c, (4.35, 1.3), (6.05, 1.3), colour=SHAKE, waves=3)
    for y in (4.15, 2.25):
        c.arrow((3.3, y + 0.2), (3.3, y - 0.2), color=GREY, width=1.0)
    x, y = 9.7, 3.4
    cloud(c, x, y, 1.45, 1.0, dash="dashed", colour=SHAKE, deep=0.93)
    nitrogen(c, x, y, long=1.1, wide=0.7)
    photon(c, (6.6, y + 1.3), (13.0, y + 1.3), waves=14)
    c.text((13.0, y + 1.85), STRUT + "the light passes", pos="left", size="small", color="mutedtext", gap=0)
    photon(c, (x + 0.8, y - 1.1), (12.7, 0.9), colour=SHAKE, waves=4, width=1.3)
    c.text((6.7, 1.95), STRUT + "the cloud swings", pos="right", size="small", color=TURN, gap=0)
    c.text((6.7, 1.53), STRUT + "with the field and", pos="right", size="small", color=TURN, gap=0)
    c.text((6.7, 1.11), STRUT + "breathes with the dance", pos="right", size="small", color=TURN, gap=0)
