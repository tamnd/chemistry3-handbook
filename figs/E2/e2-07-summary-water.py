"""E2, Chapter 7: the way of the water from the cloud to the sea, with what each stop adds."""

from _e2_07 import BACK, BLUE, FILL, FINE, FULL, GREY, INK, SOIL, STONE, WATER, bead, cloud, figure, gas, house, page, rain, tint, words

H = 3.45


@figure("e2-07-summary-water", size=(FULL, H), kind="drawing",
        alt="A section through a landscape. At the left a cloud with rain and a chimney with smoke. Under it green soil, then limestone and granite. Water runs through the ground into a river and into the sea, where a shell lies. Five numbered cards say what each stop writes into the water: 1 air, a weak acid, pH 5.6. 2 smoke, sulfate and nitrate. 3 soil, a hundred times more carbon dioxide. 4 rock, calcium, sodium, hydrogencarbonate, silica. 5 sea, shells take calcium and carbonate out.")
def draw(c):
    page(c, FULL, H)
    land = [(0.1, 4.75), (2.2, 4.85), (4.4, 4.6), (6.3, 3.95), (7.4, 3.45), (9.4, 3.15), (9.9, 2.6), (11.2, 1.9), (13.36, 1.75)]
    low = [(a, max(b - 0.85, 1.55)) for a, b in land]
    c.polygon([(0.1, 1.35)] + low + [(13.36, 1.35)], fill=STONE, color=None, layer=BACK)
    c.polygon(land + low[::-1], fill=tint(SOIL, 0.55), color=None, layer=BACK)
    c.path(land, color=SOIL, width=1.4)
    c.polygon([(9.4, 3.12), (9.9, 2.62), (11.2, 1.92), (13.36, 1.77), (13.36, 3.12)], fill=tint(BLUE, 0.45), color=None, layer=FILL)
    c.segment((9.4, 3.12), (13.36, 3.12), color=WATER, width=1.4)
    c.path([(6.3, 3.98), (7.4, 3.5), (9.4, 3.17)], color=BLUE, width=4.0)
    cloud(c, 2.9, 7.45, 0.8)
    rain(c, 1.7, 4.3, 5.2, 6.75, 10, seed=6)
    house(c, 0.95, 4.8, 0.95, 0.7)
    for a, b, r in ((1.26, 6.2, 0.13), (1.42, 6.5, 0.18), (1.7, 6.85, 0.24)):
        c.circle((a, b), r, color=GREY, fill=tint(GREY, 0.6), width=0.7)
    c.path([(3.2, 4.7), (3.35, 3.7), (4.3, 2.75), (5.6, 3.0), (6.45, 3.75)], color=WATER, width=2.2, smooth=True, arrow="->")
    for x, y, a in ((1.7, 4.4, 20), (4.2, 4.25, -30), (5.3, 3.95, 50), (0.65, 4.3, 70)):
        gas(c, x, y, r=0.11, turn=a)
    bead(c, 1.3, 2.75, "Ca")
    bead(c, 2.4, 2.3, "Na")
    gas(c, 6.1, 2.2, "HCO3-", r=0.17)
    c.polygon([(12.1, 1.9), (12.7, 1.9), (12.85, 2.2), (12.4, 2.5), (11.95, 2.2)], fill="white", color=INK, width=1.0)
    for a in (-0.22, 0.0, 0.22):
        c.segment((12.4, 1.9), (12.4 + a, 2.35), width=0.6)
    for x, y, k, t in ((5.0, 8.3, 1, "the air: a weak acid, pH 5.6"), (5.0, 7.55, 2, "the smoke: sulfate and nitrate, pH 4.3 in 1985"), (5.0, 6.8, 3, "the soil: a hundred times the CO₂ of the air"),
                       (5.0, 6.05, 4, "the rock: calcium, sodium, hydrogencarbonate, silica"), (5.0, 5.3, 5, "the sea: shells take calcium and carbonate out")):
        c.circle((x, y), 0.24, color=INK, fill="white", width=1.0)
        words(c, x, y, str(k), size=FINE)
        words(c, x + 0.38, y, t, pos="right", size=FINE)
    for x, y, k in ((3.95, 7.6, 1), (0.5, 6.35, 2), (2.65, 4.4, 3), (3.4, 2.4, 4), (11.2, 2.7, 5)):
        c.circle((x, y), 0.22, color=INK, fill="white", width=1.0)
        words(c, x, y, str(k), size=FINE)
    words(c, 6.73, 0.8, "Each rock writes its own line, and the plus and the minus charges always agree.")
