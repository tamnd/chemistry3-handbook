"""T6, Chapter 11, opening. Grains at rest for years, and grains that fly in a circle."""

# names
from _t6 import LINE, page, rect, says, scatter, words
from _t6_11 import FIRE, GAS, bed, grain

from chb.figlib import FULL, figure
# end

H = 2.7


@figure("t6-11-opening-still-and-flying", size=(FULL, H), kind="drawing",
        alt="Two vessels, not to scale. On the left grains lie still in a tall vessel and a gas goes down between them; a calendar says ten years. On the right grains fly up in one pipe, fall into a second vessel with a fire, and come back; a clock says one round in four minutes.")
def way(c):
    page(c, FULL, H)
    bed(c, 1.6, 1.75, 3.8, 5.35, 0.2)
    c.path([(1.6, 6.0), (1.6, 1.5), (3.8, 1.5), (3.8, 6.0)], color=LINE, width=2.2)
    c.arrow((2.7, 6.5), (2.7, 5.55), color=GAS, width=2.2)
    c.arrow((2.7, 1.4), (2.7, 0.85), color=GAS, width=2.2)
    rect(c, 4.4, 3.1, 5.8, 4.5, colour=LINE, width=1.4)
    c.segment((4.4, 4.1), (5.8, 4.1), color=LINE, width=1.4)
    words(c, 5.1, 3.6, ["10 years"])
    words(c, 2.7, 0.45, "Grains that lie still.")
    x0 = 7.2
    c.path([(x0, 1.3), (x0, 5.9), (x0 + 3.3, 5.9), (x0 + 3.3, 5.0)], color=LINE, width=1.4, dash="dashed")
    for i in range(34):
        s = i / 34
        grain(c, x0 - 0.12 + 0.24 * ((i * 7) % 5) / 4, 1.3 + 4.3 * s, 0.075)
    for i in range(18):
        grain(c, x0 + 0.25 + 2.8 * i / 18, 5.8 + 0.18 * ((i * 3) % 4) / 3, 0.075)
    c.path([(x0 + 2.2, 5.0), (x0 + 2.2, 1.9), (x0 + 2.7, 1.45), (x0 + 3.9, 1.45), (x0 + 4.4, 1.9), (x0 + 4.4, 5.0)], color=LINE, width=2.2)
    for x, y in scatter(46, x0 + 2.3, 1.7, x0 + 4.3, 4.6, 0.1, seed=11):
        grain(c, x, y, 0.09, colour=FIRE)
    for i in range(10):
        grain(c, x0 + 0.2 + 2.3 * i / 10, 1.18 + 0.1 * (i % 2), 0.075)
    c.arrow((x0 + 2.4, 0.95), (x0 + 0.3, 0.95), color=LINE, width=1.6)
    c.arrow((x0 - 0.45, 2.2), (x0 - 0.45, 4.6), color=GAS, width=2.2)
    words(c, x0 + 1.75, 3.2, "fire", colour=FIRE)
    c.circle((x0 + 5.4, 3.6), 0.5, color=LINE, width=1.6)
    c.segment((x0 + 5.4, 3.6), (x0 + 5.4, 4.0), color=LINE, width=1.6)
    c.segment((x0 + 5.4, 3.6), (x0 + 5.68, 3.44), color=LINE, width=1.6)
    words(c, x0 + 5.4, 2.7, "4 minutes")
    words(c, x0 + 2.2, 0.45, "Grains that fly in a circle.")
    says(c, 13.35, 6.55, "drawn, not to scale")
