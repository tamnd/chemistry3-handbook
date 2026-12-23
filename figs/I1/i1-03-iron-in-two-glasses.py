"""I1, Chapter 3, Problem exr:fro-iron-in-a-well: well water, fresh and an hour later."""

from _i1_03 import FINE, page

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-03-problem-iron-in-a-well", size=(0.75 * FULL, 2.2), kind="drawing",
        alt="Two equal glasses of water. The left one is clear, with the words: fresh from the well. The right one is brown and "
            "cloudy, with brown grains on the floor, and the words: an hour later. An arrow leads from left to right.")
def glasses(c):
    page(c, 0.75 * FULL, 2.2)
    for x, colour, words in ((1.4, "#E4F1F7", "fresh from the well"), (6.2, "#D9A15F", "an hour later")):
        wall = [(x, 5.2), (x + 0.3, 1.1), (x + 2.1, 1.1), (x + 2.4, 5.2)]
        water = [(x + 0.06, 4.45), (x + 0.3, 1.15), (x + 2.1, 1.15), (x + 2.34, 4.45)]
        c.polygon(water, fill=colour, color="none", width=0)
        c.segment(water[0], water[3], width=0.8, color="muted")
        if colour == "#D9A15F":
            for i in range(9):
                c.circle((x + 0.42 + 0.195 * i, 1.24 + 0.05 * (i % 2)), 0.085, fill="#8A4B1C", color="none", width=0)
            for i in range(10):
                c.circle((x + 0.45 + 0.17 * i, 1.75 + (0.83 * i) % 2.4), 0.05, fill="#A9642B", color="none", width=0)
        c.path(wall, width=1.6)
        c.text((x + 1.2, 0.5), words, size=FINE)
    c.arrow((4.25, 3.1), (5.75, 3.1), width=1.8)
