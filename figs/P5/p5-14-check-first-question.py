"""P5, Chapter 14, fig:unk-check-first. One band three times: with much noise, with a black bottom, and good."""

import random

from _p5_14 import CO_B0, CO_B1, FULL, Frame, base, figure, page, say, says, seen, side, straight

H = 2.5
TEETH = straight(2143.27, CO_B0, CO_B1, top=30)


@figure("p5-14-check-first-question", size=(FULL, H), kind="graph",
        alt="Three spectra of one gas between 2080 and 2200. X jumps up and down so much that teeth can hardly be told from noise. Y has a flat bottom at zero where the teeth should be, with some teeth at the edges. Z has clean teeth that end above zero.")
def draw(c):
    page(c, FULL, H)
    dice = random.Random(3)
    for k, (name, depth, noise) in enumerate((("X", 0.09, 9.0), ("Y", 9.0, 0.5), ("Z", 0.8, 0.6))):
        f = Frame(c, (2080, 2200), (0, 105), (1.15 + 4.15 * k, 1.0, 4.75 + 4.15 * k, 4.9))
        way = [f(2080 + 0.4 * i, max(-1, 100 * 10 ** -(depth * seen(TEETH, 2080 + 0.4 * i, 2.4)) + dice.gauss(0, noise))) for i in range(301)]
        c.path([(x, min(y, 5.45)) for x, y in way], width=0.6)
        base(c, f, "", (2100, 2140, 2180), over=0.15)
        side(c, f, "", (0, 50, 100) if not k else (0, 100), over=0.35)
        say(c, 2.95 + 4.15 * k, 5.7, name, pos="center", size="normalsize")
    say(c, 0.1, 6.15, "light, \\%")
    say(c, 0.1, 0.2, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.2, "calculated, with invented noise")
