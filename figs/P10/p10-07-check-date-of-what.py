"""P10, Chapter 7, section 1. Three things from one house, for a check."""

from _p10_07 import INK, LINE, blob, card, page, rect, slice_of_wood, soft, words

from chb.figlib import FULL, MARK, figure

H = 2.55
COLOURS = "real"


@figure("p10-07-check-date-of-what", size=(FULL, H), kind="drawing",
        alt="Three cards. Beam of oak from the roof: when was the house built? Cooking pot with soot on it: when was the pot made? Charcoal from the hearth: when did the last fire burn?")
def draw(c):
    page(c, FULL, H)
    for x, title, ask in ((0.1, "a beam of oak", ["When was the", "house built?"]), (4.6, "a pot with soot", ["When was the", "pot made?"]), (9.1, "charcoal from the hearth", ["When did the", "last fire burn?"])):
        card(c, x, 0.1, x + 4.3, 6.35, title)
        words(c, x + 2.15, 0.8, ask)
    rect(c, 1.35, 3.1, 4.0, 4.4, colour="#5B3A1E", fill="#C89B66")
    for k in range(5):
        c.path(soft([(1.6, 3.3 + 0.22 * k), (2.4, 3.35 + 0.22 * k), (3.2, 3.27 + 0.22 * k), (3.95, 3.32 + 0.22 * k)]), color="#9C6B3B", width=0.6)
    slice_of_wood(c, 1.3, 3.75, 0.66, rings=6, bark=False)
    c.path(soft([(5.75, 4.75), (5.95, 4.45), (5.4, 3.7), (5.65, 2.6), (6.75, 2.35), (7.85, 2.6), (8.1, 3.7), (7.55, 4.45), (7.75, 4.75)], times=3), closed=True, color="#5B3A1E", width=1.3, fill="#B8683B")
    blob(c, [(5.75, 2.75), (6.0, 3.15), (6.7, 2.95), (7.3, 3.2), (7.8, 2.8), (7.2, 2.5), (6.3, 2.5)], colour=None, width=0, fill="#2B2B2B", layer=MARK)
    c.segment((5.8, 4.72), (7.7, 4.72), color="#5B3A1E", width=1.6)
    for x, y, r in ((10.3, 2.75, 0.45), (11.2, 2.6, 0.5), (12.1, 2.75, 0.42), (10.75, 3.35, 0.42), (11.65, 3.3, 0.4), (11.2, 3.85, 0.33)):
        blob(c, [(x - r, y - 0.5 * r), (x - 0.6 * r, y + 0.7 * r), (x + 0.4 * r, y + 0.8 * r), (x + r, y + 0.1 * r), (x + 0.5 * r, y - 0.8 * r)], colour=INK, fill="#3A3A3C")
    for x in (9.7, 12.8):
        blob(c, [(x - 0.35, 2.2), (x - 0.3, 2.75), (x + 0.2, 2.85), (x + 0.38, 2.3)], colour=LINE, fill="#A8ACB4")
