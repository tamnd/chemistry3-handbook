"""T6, Chapter 9, section 6. The line of Arrhenius for a bead with a reaction of 80 kJ/mol: steep, half as steep, nearly flat."""

# names
import math

from _t6 import GREY, REAL, TANK, TUBE, mol, page, plot, says, words
from _t6_09 import ball, modulus, ten

from chb.figlib import FULL, figure
# end

H = 3.2
ENERGY, GAS, FILM = 80000.0, 8.314, 60.0                                   # J/mol; the film lets 60 for each second through


@figure("t6-09-bent-arrhenius", size=(FULL, H), kind="graph",
        alt="The observed rate, with powers of ten, against 1000 over the temperature. From the right, where it is cold, the line rises steeply with 80 kilojoules per mole. In the middle it is half as steep, 40. At the left, where it is hot, it is nearly flat. A dashed line shows how the steep part would go on.")
def way(c):
    page(c, FULL, H)
    k = lambda t: math.exp(-ENERGY / GAS * (1 / t - 1 / 320))

    def seen(t):
        inside = k(t) * ball(modulus(0.2, k(t)))
        return 1 / (1 / inside + 1 / FILM)

    def slope(t):
        d = 0.01
        return -GAS * (math.log(seen(t + d)) - math.log(seen(t - d))) / (1 / (t + d) - 1 / (t - d)) / 1000

    box = (1.5, 1.7, 10.2, 6.7)
    at = plot(c, box, (2.0, 3.5), (-2, 3), (2.0, 2.5, 3.0, 3.5), range(-2, 4), "1000 K / T: hot at the left, cold at the right", "observed rate in 1/s", ytick=ten)
    lo, hi = 1000 / 3.5, 1000 / 2.0
    pts = [1000 / (2.0 + 1.5 * i / 150) for i in range(151)]
    c.path([at(1000 / t, math.log10(k(t))) for t in pts if k(t) < 900], color=GREY, width=1.4, dash="dashed")
    c.path([at(1000 / t, math.log10(seen(t))) for t in pts], color=TUBE, width=2.8)
    print([(t, round(slope(t), 1), round(k(t), 3), round(modulus(0.2, k(t)), 2)) for t in (290, 300, 320, 350, 360, 370, 400, 450, 500)])
    for t, words_, dx, dy, colour in ((294, ["reaction in charge:", "80 kJ/mol"], -1.75, -0.12, REAL), (357, ["pores in charge:", "about 40 kJ/mol"], -1.35, -0.75, TUBE), (460, ["film outside", "in charge:", "nearly flat"], 0.1, -0.95, TANK)):
        x, y = at(1000 / t, math.log10(seen(t)))
        words(c, x + dx, y + dy, words_, colour=colour)
    words(c, 11.9, 5.6, ["dashed: the", "same catalyst,", "if all of it", "could work"], colour="mutedtext")
    says(c, 13.35, 0.4, "model with invented numbers")
