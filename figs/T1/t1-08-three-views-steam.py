"""T1, Chapter 8, the first page. Water that boils, in three views."""

from _t1 import ENERGY, GREY, page, words
from _t1_08 import WATER, crowd, flame, panel, plot, steam, thermometer
from _t1_numbers import STEAM

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.6
LATENT = STEAM[100][2]
assert LATENT == 2256.5


@figure("t1-08-three-views-steam", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a pot of boiling water on a flame with a thermometer at 100 degrees Celsius and steam above it. What the molecules do: they lie close in the water, and some fly far apart above it. What stands in the account: the temperature stays at 100 degrees while 2256.5 kilojoules go into each kilogram.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.35, "What you see"), (4.6, 8.7, "What the molecules do"), (8.95, 13.3, "What stands in the account")):
        panel(c, x0, 0.15, x1, 5.75)
        words(c, (x0 + x1) / 2, 6.2, t)
    # a pot on a flame
    c.path([(1.0, 3.4), (1.0, 1.55), (3.1, 1.55), (3.1, 3.4)], width=1.3)
    c.path([(1.03, 1.6), (3.07, 1.6), (3.07, 2.85), (1.03, 2.85)], closed=True, color=None, fill="#C9DDF0")
    c.segment((1.03, 2.85), (3.07, 2.85), color=WATER, width=1.0)
    for x, y, r in ((1.3, 1.85, 0.07), (1.7, 2.3, 0.1), (1.55, 1.8, 0.06), (2.2, 1.95, 0.09), (2.75, 2.4, 0.1), (2.85, 1.8, 0.06), (1.95, 2.65, 0.08)):
        c.circle((x, y), r, color=WATER, width=0.8, fill="white")
    thermometer(c, 2.45, 2.1, 2.3, 0.8)
    words(c, 2.65, 4.2, "100 °C", pos="right")
    for x in (1.5, 2.05, 2.6):
        flame(c, x, 0.55, 0.55)
    steam(c, 1.6, 3.3, 1.3, n=3, gap=0.35)
    # molecules
    crowd(c, 4.95, 0.95, 8.35, 2.45, 7, 3, r=0.16)
    for x, y, a in ((5.3, 3.25, 20), (6.6, 3.7, 200), (7.9, 3.2, 120), (5.5, 4.85, 300), (7.3, 5.1, 60), (8.1, 4.4, 250)):
        pt.molecule(c, (x, y), "H2O", r=0.17, turn=a)
    c.arrow((6.0, 2.75), (6.0, 4.1), color=ENERGY, width=1.3)
    pt.not_to_scale(c, (6.65, 0.5))
    # the account
    at = plot(c, (9.95, 1.35, 12.75, 4.1), (0, 2800), (0, 130), (0, 2256.5), (0, 100), "kJ for one kilogram", "Temperature, °C",
              tick=lambda v: "0" if not v else "2256.5")
    c.path([at(0, 100), at(LATENT, 100)], color=ENERGY, width=2.0)
    c.segment(at(LATENT, 0), at(LATENT, 100), color=GREY, width=0.8, dash="dashed")
    words(c, 11.2, 5.15, "level, and still 2256.5 kJ", colour=ENERGY)
