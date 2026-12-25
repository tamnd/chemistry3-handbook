"""P5, Chapter 9, fig:cfl-strength-scale. Oscillator strengths on a scale of powers of ten."""

import math

from _p5_09 import CAROTENE, FULL, GREEN_A, JUMP, LOST, MARK, SHAKE, W, area, figure, page, say, says, tint

H = 2.95
F = 4.319e-9
DOTS = ((F * area("beta_carotene", 380, 556), "carrot dye", CAROTENE, 1), (F * area("chlorophyll_a", 600, 700), "chlorophyll, red", GREEN_A, 0),
        (12.4 * 6000 * 1.0645 * F, "propanone", SHAKE, 1), (4.8 / 72500, "cobalt(II)", JUMP, 0), (5e-7, "manganese(II)", LOST, 0))
WHY = ((-1.2, 0.9, ("nothing", "stands in", "the way"), CAROTENE), (-3.95, -2.35, ("two clouds", "stand across", "each other"), SHAKE),
       (-5.75, -4.1, ("the same", "sign on", "both sides"), JUMP), (-7.5, -5.9, ("the spin", "must turn", "as well"), LOST))


@figure("p5-09-strength-on-a-scale", size=(FULL, H), kind="graph",
        alt="A scale of powers of ten from 10 to the minus 8 to 10 for the oscillator strength. The carrot dye stands at 2.5 and the red band of chlorophyll at 0.2, with the reason: nothing stands in the way. Propanone stands near 3 times 10 to the minus 4: two clouds stand across each other. Cobalt with water stands near 7 times 10 to the minus 5: the same sign on both sides. Manganese with water stands near 5 times 10 to the minus 7: the spin must turn as well.")
def draw(c):
    page(c, FULL, H)
    x0, step, y = 1.0, 1.29, 3.3

    def at(lg):
        return x0 + step * (lg + 8)
    c.segment((at(-8), y), (at(1), y), width=1.1)
    for k in range(-8, 2):
        c.segment((at(k), y - 0.1), (at(k), y + 0.1), width=0.9)
        say(c, at(k), y - 0.4, "$10^{%d}$" % k if k not in (0, 1) else ("1" if k == 0 else "10"), pos="center", size="footnotesize")
    c.segment((at(-8), 5.75), (at(1), 5.75), color="mutedtext", width=0.5)
    for k, t in ((0, "72,500"), (-1, "7250"), (-2, "725"), (-3, "73"), (-4, "7"), (-5, "0.7"), (-6, "0.07"), (-7, "0.007")):
        c.segment((at(k), 5.7), (at(k), 5.8), color="mutedtext", width=0.7)
        say(c, at(k), 6.05, t, pos="center", size="footnotesize", color="mutedtext")
    say(c, x0, 6.6, "height ε of a band that is 3000 cm⁻¹ wide, L/(mol cm)", color="mutedtext")
    for f, name, colour, up in DOTS:
        x = at(math.log10(f))
        c.circle((x, y), 0.1, color=colour, fill=colour, width=0.5, layer=MARK)
        h = y + (1.25 if up else 0.6)
        c.segment((x, y + 0.12), (x, h - 0.2), color=colour, width=0.6)
        say(c, x, h, name, pos="center", color=colour)
    for a, b, words, colour in WHY:
        c.polygon([(at(a), 0.98), (at(b), 0.98), (at(b), 2.35), (at(a), 2.35)], color=None, width=0, fill=tint(colour, 0.88), layer=1)
        c.segment((at(a), 2.35), (at(b), 2.35), color=colour, width=1.4)
        for k, t in enumerate(words):
            say(c, at((a + b) / 2), 2.07 - 0.4 * k, t, pos="center", size="footnotesize")
    say(c, x0, 0.4, "oscillator strength $f$", color="mutedtext")
    says(c, W - 0.3, 0.4, "computed from measured bands")
