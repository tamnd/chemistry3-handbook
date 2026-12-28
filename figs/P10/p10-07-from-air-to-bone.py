"""P10, Chapter 7, section 2. The way of carbon-14 from the air to a bone."""

from _p10_07 import CARBON, GREY, INK, LINE, blob, bone, cross, daughter, mother, page, rect, says, soft, words

from chb.figlib import BACK, FULL, MARK, figure

H = 3.45
COLOURS = "real"


@figure("p10-07-from-air-to-bone", size=(FULL, H), kind="drawing",
        alt="High in the air a neutron meets a nitrogen nucleus and makes carbon-14. It comes down as carbon dioxide. Grass takes it up and a sheep eats the grass. Under the ground lies a bone. The arrow from the living sheep to the bone is crossed out, and in the bone two of five discs are open: they are nitrogen again.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0.0, 2.7, 13.46, 8.76, colour=None, width=0, fill="#EAF3FB", layer=BACK)
    rect(c, 0.0, 0.55, 13.46, 2.7, colour=None, width=0, fill="#D9C3A0", layer=BACK)
    c.segment((0, 2.7), (13.46, 2.7), color="#2B7A3D", width=2.4)
    c.arrow((0.5, 8.2), (1.75, 7.75), color=INK, width=1.2)
    c.circle((0.45, 8.22), 0.1, fill="#FFFFFF", color=INK, width=1.2, layer=MARK)
    words(c, 0.75, 7.6, "neutron")
    c.circle((2.05, 7.65), 0.24, fill="#C7D2FE", color=LINE, width=1.0, layer=MARK)
    words(c, 2.05, 7.1, "nitrogen")
    c.arrow((2.45, 7.65), (3.9, 7.65), color=INK, width=1.2)
    mother(c, 4.2, 7.65, 0.2, CARBON)
    words(c, 4.2, 7.1, "carbon-14", colour=CARBON)
    c.path(soft([(4.6, 7.5), (5.7, 7.2), (5.2, 6.3), (4.6, 5.6)]), color=CARBON, width=1.6, arrow="->")
    words(c, 6.75, 6.75, "carbon dioxide", colour=CARBON)
    for x, y in ((3.6, 5.5), (4.7, 5.05), (2.7, 4.9)):
        for s in (-1, 1):
            c.circle((x + 0.24 * s, y), 0.12, fill="#ffffff", color="#B91C1C", width=1.2, layer=MARK)
        mother(c, x, y, 0.14, CARBON)
    for k in range(17):
        x = 1.5 + 0.22 * k
        c.path(soft([(x, 2.7), (x + 0.02, 3.2), (x + (0.18 if k % 2 else -0.16), 3.75 - 0.05 * (k % 3))]), color="#2B7A3D", width=1.8)
    for x in (2.05, 3.4, 4.5):
        mother(c, x, 3.0, 0.11, CARBON)
    words(c, 0.75, 3.35, "grass", colour="#2B7A3D")
    c.arrow((5.4, 3.5), (6.7, 3.5), color=INK, width=1.6)
    for x in (7.9, 8.4, 9.3, 9.8):
        c.segment((x, 2.75), (x, 3.6), color=INK, width=3.0)
    blob(c, [(7.4, 3.6), (7.3, 4.4), (7.9, 4.9), (8.9, 4.95), (9.9, 4.85), (10.3, 4.3), (10.1, 3.6), (8.9, 3.4)], colour=LINE, fill="#F7F4EC", width=1.3)
    blob(c, [(7.55, 4.9), (7.0, 4.95), (6.6, 4.35), (6.75, 4.1), (7.2, 4.25), (7.6, 4.4)], colour=LINE, fill="#5B5147", width=1.0)
    c.circle((7.05, 4.68), 0.05, fill="#ffffff", color="#ffffff", width=0.4, layer=MARK)
    for x, y in ((8.1, 4.3), (8.9, 4.5), (9.6, 4.2), (8.7, 3.85), (9.4, 3.75)):
        mother(c, x, y, 0.12, CARBON)
    words(c, 8.9, 5.5, "the living sheep exchanges carbon")
    bone(c, 11.4, 1.75, 1.15, 8)
    for x, y, gone in ((10.55, 1.63, 0), (11.0, 1.7, 1), (11.45, 1.76, 0), (11.9, 1.82, 0), (12.35, 1.88, 1)):
        (daughter if gone else mother)(c, x, y, 0.11, CARBON)
    c.path(soft([(10.6, 4.1), (11.6, 4.0), (11.7, 3.4), (11.65, 2.5)]), color=GREY, width=1.8, arrow="->")
    cross(c, 11.65, 3.45, 0.24, width=2.4)
    words(c, 12.0, 4.75, ["the exchange", "stops"])
    words(c, 8.0, 1.6, ["bone: open discs", "are nitrogen again"])
    says(c, 13.35, 0.25, "drawn, not to scale")
