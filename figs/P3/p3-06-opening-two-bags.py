"""P3, Chapter 6, fig:gib-opening-two-bags. A bag that gets warm and a bag that gets cold."""

from _p3_06 import COLD, HEAT, page, say

from chb.figlib import FULL, figure, photo

COLOURS = "real"   # dark mode of the site keeps them
H = 2.95


@figure("p3-06-opening-two-bags", size=(FULL, H), kind="photograph",
        alt="Two photographs. Left: the front and the back of a flat bag, a hand warmer with print on it. Right: a tall white bag with blue print, an instant cold pack.")
def two_bags(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/hand-warmer-bag"), 9.2, at=(0.1, 7.35), credit=False)
    photo.show(c, photo.read("photos/instant-cold-pack"), 3.6, at=(9.75, 7.4), credit=False)
    say(c, 0.1, 1.15, "it gets warm", HEAT, "right", gap=0, size="large")
    say(c, 0.1, 0.45, "iron, water and carbon, with air", "mutedtext", "right", gap=0)
    say(c, 9.45, 1.15, "it gets cold", COLD, "left", gap=0, size="large")
    say(c, 9.45, 0.45, "urea and water", "mutedtext", "left", gap=0)
