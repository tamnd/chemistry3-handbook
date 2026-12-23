"""P3, Chapter 1, fig:zer-cold. An ice pack on a warm arm: the picture of the language and the account of the energy."""

from _p3 import GIBBS, GREY, HEAT, STRUT, WORK, page, tint
from _p3_01 import ICE, SKIN

from chb.figlib import FULL, figure

W, H = FULL, 2.35


def scene(c, x):
    c.rounded_rect(x - 2.6, 1.55, x + 2.6, 2.85, 0.5, color="#8A5A3C", width=1.1, fill=tint(SKIN, 0.45))
    c.rounded_rect(x - 1.25, 3.0, x + 1.25, 3.85, 0.25, color=ICE, width=1.3, fill=tint(ICE, 0.55))
    c.polygon([(x - 1.7, 2.85), (x + 1.7, 2.85), (x + 1.7, 3.0), (x - 1.7, 3.0)], fill="white", color=GREY, width=0.8)
    c.text((x + 1.8, 3.0), STRUT + "cloth", pos="right", gap=0, color="mutedtext")
    c.text((x, 3.38), STRUT + "ice pack, 0 °C")
    c.text((x - 1.55, 2.2), STRUT + "arm")


@figure("p3-01-misconception-cold-is-a-thing", size=(W, H), kind="drawing",
        alt="The same arm with a thin cloth and an ice pack on it, twice. Left, crossed out: blue arrows with the word cold go from the pack into the arm. Right, with a tick: red arrows with the word energy go from "
            "the arm into the pack.")
def cold(c):
    page(c, W, H)
    for x, colour, words, up, head in ((3.1, WORK, "cold", False, "the language: cold goes in"), (10.3, HEAT, "energy", True, "the account: energy goes out")):
        scene(c, x)
        for dx in (-0.55, 0.0, 0.55):
            a, b = (x + dx, 1.95), (x + dx, 3.02)
            c.arrow(*((a, b) if up else ((x + dx, 2.98), a)), color=colour, width=1.9)
        c.text((x + 0.8, 2.2), STRUT + words, pos="right", gap=0, color=colour)
        c.text((x, 4.75), STRUT + head, color=colour)
    c.segment((0.35, 1.2), (5.85, 4.2), color=GREY, width=1.6)
    c.text((3.1, 0.75), STRUT + "nothing like this has been found", color="mutedtext")
    c.path([(8.3, 0.75), (8.45, 0.55), (8.8, 1.05)], color=GIBBS, width=2.0)
    c.text((9.0, 0.75), STRUT + "one account is enough", pos="right", gap=0, color="mutedtext")
