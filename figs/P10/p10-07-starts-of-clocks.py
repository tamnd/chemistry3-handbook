"""P10, Chapter 7, section 1. Three events that start a clock."""

from _p10_07 import ARGON, CARBON, CAPTURE, LEAD, blob, card, cross, daughter, leaf, mother, page, soft, words

from chb.figlib import FULL, MAIN, figure, tint

H = 3.0
COLOURS = "real"


@figure("p10-07-starts-of-clocks", size=(FULL, H), kind="drawing",
        alt="Three cards. Death: a leaf, and the arrow of new carbon-14 from the air is crossed out. Growth: a crystal takes in a full disc for uranium, and a disc for lead is turned away. Cooling: a lava with open discs for argon, of which some rise from the melt on the left and one sits fast in the stone on the right.")
def draw(c):
    page(c, FULL, H)
    for x, title in ((0.1, "a leaf dies"), (4.6, "a crystal grows"), (9.1, "a lava sets")):
        card(c, x, 0.1, x + 4.3, 7.45, title)
    leaf(c, 2.35, 3.3, 1.15, 32)
    for k, (x, y) in enumerate(((1.75, 3.0), (2.2, 3.35), (2.75, 3.5), (2.45, 3.05))):
        mother(c, x, y, 0.11, CARBON)
    c.arrow((1.0, 6.1), (1.75, 4.6), color=CARBON, width=2.0)
    mother(c, 0.85, 6.4, 0.13, CARBON)
    cross(c, 1.38, 5.35, 0.24, width=2.4)
    words(c, 2.75, 5.95, ["no new", "carbon-14"], colour=CARBON)
    words(c, 2.25, 0.85, ["The mother can", "only become less."])
    pts = [(6.75, 5.3), (7.5, 4.6), (7.5, 2.7), (6.75, 2.0), (6.0, 2.7), (6.0, 4.6)]
    c.path(pts, closed=True, color="#374151", width=1.3, fill=tint("#8FB3C9", 0.6), layer=MAIN)
    c.path([(6.0, 4.6), (6.75, 4.2), (7.5, 4.6)], color="#374151", width=0.8)
    c.segment((6.75, 4.2), (6.75, 2.0), color="#374151", width=0.8)
    for x, y in ((6.4, 3.5), (7.05, 2.95), (6.45, 2.8)):
        mother(c, x, y, 0.13, CAPTURE)
    c.arrow((5.1, 5.2), (6.0, 4.0), color=CAPTURE, width=1.8)
    mother(c, 5.0, 5.4, 0.15, CAPTURE)
    words(c, 5.5, 6.0, "uranium", colour=CAPTURE)
    c.path(soft([(8.4, 5.3), (7.75, 4.5), (7.72, 4.1), (8.0, 4.0), (8.6, 4.1)]), color=LEAD, width=1.8, arrow="->")
    daughter(c, 8.45, 5.5, 0.18, LEAD)
    words(c, 8.2, 6.0, "lead", colour=LEAD)
    words(c, 6.75, 0.85, ["There is no daughter", "at the start."])
    blob(c, [(9.3, 1.7), (9.3, 3.6), (10.2, 4.1), (11.25, 3.9), (11.25, 1.7)], colour="#B45309", fill="#F0803C")
    blob(c, [(11.2, 1.7), (11.2, 3.9), (12.4, 4.0), (13.2, 3.4), (13.2, 1.7)], colour="#374151", fill="#8B8F98")
    for x, y in ((9.75, 2.6), (10.4, 3.0), (10.8, 2.3)):
        c.arrow((x, y + 0.2), (x + 0.1, y + 2.3), color=ARGON, width=1.4)
        daughter(c, x + 0.1, y + 2.55, 0.13, ARGON)
    daughter(c, 12.3, 2.8, 0.13, ARGON)
    words(c, 11.25, 6.2, ["argon leaves the melt,", "and stays in the stone"], colour=ARGON)
    words(c, 11.25, 0.85, ["The daughter begins", "at zero, or nearly."])
