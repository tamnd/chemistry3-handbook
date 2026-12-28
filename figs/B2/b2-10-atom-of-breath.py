"""B2, Chapter 10, fig:rsp-atom-of-breath. Where the oxygen of the air goes."""

from _b2_10 import OXYGEN, WATER, dioxide, electron, machine, page, proton, say, two, water
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-atom-of-breath", size=(FULL, H), kind="drawing",
        alt="Two marked oxygen atoms of the air, each with a violet ring, go with four electrons and four hydrogen ions into Complex IV. Two "
            "molecules of water come out and each has one marked atom. Below, a small molecule of carbon dioxide has two atoms without a ring: they "
            "come from food and from water.")
def draw(c):
    page(c, FULL, H)
    two(c, 1.7, 4.55, 0.3)
    say(c, 1.7, 5.45, r"$\mathrm{O_2}$ from the air")
    for k in range(4):
        electron(c, 1.15 + 0.36 * k, 3.45, 0.11)
        proton(c, 1.15 + 0.36 * k, 2.95, 0.15)
    say(c, 2.55, 3.45, r"4 $\mathrm{e^-}$", "right")
    say(c, 2.55, 2.95, r"4 $\mathrm{H^+}$", "right")
    machine(c, 4.9, 2.7, 7.5, 5.2, "Complex IV")
    c.arrow((2.75, 4.55), (4.75, 4.3), color=OXYGEN, width=1.6)
    c.arrow((3.55, 3.2), (4.75, 3.45), width=1.4)
    c.arrow((7.65, 3.95), (9.2, 3.95), color=WATER, width=1.6)
    water(c, 10.2, 4.05, 0.3)
    water(c, 11.9, 4.05, 0.3)
    say(c, 11.05, 5.45, "two molecules of water")
    c.segment((0.5, 2.25), (13.1, 2.25), color="light", width=0.8, dash="dashed")
    dioxide(c, 1.75, 1.2, 0.24)
    say(c, 3.0, 1.42, r"$\mathrm{CO_2}$ is made in the round of the acids; its two O atoms come", "right")
    say(c, 3.0, 0.92, "from food and from water, not from the air that you breathe", "right")
