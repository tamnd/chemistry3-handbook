"""T4, Chapter 13: one pipe with steam in three views"""

from _t4_13 import arrow, cloud, ENERGY, figure, FULL, GREY, page, panel, pipe, pt, rect, STEEL, tint, tonne, words

H = 2.65


@figure("t4-13-three-views-steam", size=(FULL, H), kind="three-views",
        alt="Three views of a steam pipe. What you see: a thick pipe on posts with a small cloud. What the molecules do: water molecules far apart settle on a cold wall, and heat goes through the wall. What it is worth: one tonne of steam becomes one tonne of water at 100 °C and sets 2257 megajoules free, 627 kilowatt hours.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.6)
    panel(c, 4.55, 0.1, 8.95, 6.6)
    panel(c, 9.1, 0.1, 13.35, 6.6)
    words(c, 2.25, 6.25, "What you see")
    words(c, 6.75, 6.25, "What the molecules do")
    words(c, 11.22, 6.25, "What it is worth")
    for x in (1.0, 3.5):
        c.segment((x, 1.4), (x, 3.4), width=1.8)
        c.segment((x - 0.35, 3.4), (x + 0.35, 3.4), width=1.6)
    pipe(c, [(0.15, 3.75), (4.35, 3.75)], STEEL, 0.3)
    c.segment((0.15, 1.4), (4.35, 1.4), color=GREY, width=1.0)
    cloud(c, 2.3, 4.75, 0.42, GREY)
    c.segment((2.25, 4.08), (2.25, 4.4), width=2.4)
    words(c, 2.25, 0.6, "A pipe in thick wool.")
    rect(c, 4.75, 1.45, 8.75, 5.5, colour=STEEL, width=1.6, fill="#ffffff")
    rect(c, 8.35, 1.45, 8.75, 5.5, colour=None, width=0, fill=tint(STEEL, 0.4))
    for x, y, a in ((5.3, 4.9, 20), (6.1, 3.9, 140), (5.4, 2.7, 250), (6.6, 5.0, 80), (6.5, 2.3, 10)):
        pt.molecule(c, (x, y), "H2O", r=0.19, turn=a)
    for k, y in enumerate((1.85, 2.5, 3.15, 3.8, 4.45, 5.1)):
        pt.molecule(c, (8.0, y), "H2O", r=0.19, turn=70 * k)
        if k % 2:
            pt.molecule(c, (7.4, y), "H2O", r=0.19, turn=70 * k + 100)
    for y in (2.2, 3.5, 4.8):
        arrow(c, [(8.4, y), (8.95, y)], "energy")
    words(c, 6.75, 0.8, ["On the cold wall they", "settle and give heat."])
    words(c, 11.22, 5.2, "1 tonne of steam")
    c.arrow((11.22, 4.85), (11.22, 4.1), width=1.2)
    words(c, 11.22, 3.75, "1 tonne of water, 100 °C")
    words(c, 11.22, 2.75, "2257 MJ are set free", colour=ENERGY)
    words(c, 11.22, 2.25, "= 627 kWh", colour=ENERGY)
    words(c, 11.22, 0.8, ["The water goes back,", "the heat stays."])
