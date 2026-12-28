"""P5, Chapter 13, fig:sky-steps. A packet is taken, its energy goes to a neighbour, and another molecule sends a new one."""

from _p5_13 import BITE, COOL, FULL, WARM, co2, figure, page, pair, photon, say, says

H = 2.3


@figure("p5-13-photon-goes-up-in-steps", size=(FULL, H), kind="drawing",
        alt="Four pictures in a row. One: a wave arrives at a molecule of carbon dioxide. Two: the molecule bends. Three: it bumps into a molecule of nitrogen, which flies away faster. Four: another molecule, hit by a neighbour, sends a new wave, and three dashed arrows show that it may go up, down or to the side.")
def draw(c):
    page(c, FULL, H)
    x = [1.6, 4.9, 8.2, 11.6]
    for k, words in enumerate((("taken",), ("it bends",), ("a bump: the energy", "goes to a neighbour"), ("another one, hit by", "a bump, sends"))):
        say(c, x[k], 5.35, f"{k + 1}", pos="center", color="mutedtext")
        for i, w in enumerate(words):
            say(c, x[k], 1.45 - 0.42 * i, w, pos="center")
        if k:
            c.segment(((x[k - 1] + x[k]) / 2, 1.0), ((x[k - 1] + x[k]) / 2, 5.3), color="light", width=0.6)
    photon(c, (1.6, 1.9), (1.6, 3.2), WARM, waves=4)
    co2(c, 1.6, 3.6, 1.5)
    co2(c, 4.9, 3.6, 1.5, 0.14)
    for s in (-1, 1):
        c.arrow((4.9 + 0.75 * s, 3.4), (4.9 + 0.75 * s, 4.0), color=BITE, width=1.0, both=True)
    co2(c, 7.6, 3.6, 1.5)
    pair(c, 8.35, 3.75, 50, COOL, 1.4)
    c.arrow((8.6, 3.95), (9.4, 4.6), color=COOL, width=1.8)
    pair(c, 10.45, 2.6, 20, COOL, 1.4)
    c.arrow((10.7, 2.75), (11.1, 3.2), color=COOL, width=1.0)
    co2(c, 11.6, 3.6, 1.5, 0.14)
    photon(c, (11.75, 3.95), (12.5, 5.2), WARM, waves=4)
    c.arrow((11.6, 3.2), (11.6, 2.1), color=WARM, width=0.8, dash="dashed")
    c.arrow((12.2, 3.55), (13.2, 3.4), color=WARM, width=0.8, dash="dashed")
    says(c, 13.2, 0.35, "drawn")
