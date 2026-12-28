"""P10, Chapter 7, section 4. A young house with an old beam."""

from _p10_07 import CARBON, INK, LINE, WRONG, blob, grain, page, rect, says, slice_of_wood, words

from chb.figlib import BACK, FULL, figure

H = 3.2
COLOURS = "real"


@figure("p10-07-the-wrong-piece", size=(FULL, H), kind="drawing",
        alt="A cut through a small house. One dark beam under the roof comes from a ruin and is two hundred years older than the house. On the floor is a hearth with a burnt grain of barley. The beam gives the year of its ring, the grain gives the year of the fire.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0, 0.1, 13.46, 1.3, colour=None, width=0, fill="#D9C3A0", layer=BACK)
    for x in (3.6, 9.4):
        rect(c, x, 1.3, x + 0.45, 4.6, colour=LINE, fill="#E4DCCB")
    c.polygon([(3.1, 4.95), (6.72, 7.6), (10.35, 4.95), (9.75, 4.95), (6.72, 7.1), (3.7, 4.95)], fill="#C9A24A", color=LINE, width=1.0)
    rect(c, 3.35, 4.6, 10.1, 4.97, colour=INK, width=1.1, fill="#6B4A2B")
    slice_of_wood(c, 10.35, 4.78, 0.42, rings=5)
    c.segment((10.85, 4.95), (11.3, 5.6), color=INK, width=0.8)
    words(c, 11.8, 6.35, ["beam from a ruin:", "two centuries", "too early"], colour=WRONG)
    for x, y, r in ((6.0, 1.45, 0.3), (6.6, 1.4, 0.26), (7.2, 1.42, 0.3), (7.75, 1.45, 0.3)):
        blob(c, [(x - r, y - 0.15), (x - 0.7 * r, y + 0.8 * r), (x + 0.6 * r, y + 0.8 * r), (x + r, y - 0.15)], colour=INK, fill="#8E8A84")
    grain(c, 6.75, 1.95, 0.62, 14)
    grain(c, 7.2, 1.85, 0.62, -20)
    c.segment((7.35, 2.05), (7.75, 2.55), color=INK, width=0.8)
    words(c, 7.55, 3.2, ["burnt grain in the hearth:", "the summer of the fire"], colour=CARBON)
    c.path([(4.05, 2.7), (4.05, 1.3)], color=LINE, width=0.8)
    words(c, 1.6, 3.0, ["the house,", "built later"])
    c.arrow((2.55, 3.0), (3.5, 3.0), color=LINE, width=1.0)
    says(c, 13.35, 0.4, "invented")
