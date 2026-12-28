"""T4, Chapter 5: the ways of nitrogen out of a field"""

from _t4_05 import arrow, BACK, chem, figure, FULL, GONE, GREY, ground, harvest, page, plants, RIGHT, says, SKY, SOIL, tint, words

H = 3.2


@figure("t4-05-ways-out-of-a-field", size=(FULL, H), kind="drawing",
        alt="A field with wheat beside a brook. The harvest leaves to the left. Ammonia, nitrous oxide and nitrogen go up into the air. Nitrate goes down with the rain and into the brook. Ammonium stays on the clay.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.2, 1.2), (13.5, 1.2), (13.5, 3.4), (0.2, 3.4)], fill=tint(SOIL, 0.8), color=None, layer=BACK)
    ground(c, 0.2, 13.5, 3.4, ink=SOIL)
    plants(c, 3.4, 9.4, 3.4, high=1.15)
    c.polygon([(11.6, 1.2), (12.0, 3.4), (13.5, 3.4), (13.5, 1.2)], fill=tint(SKY, 0.55), color=None, layer=BACK)
    words(c, 12.75, 2.3, "brook", colour=SKY)
    arrow(c, [(3.0, 4.2), (1.2, 5.6)], colour=RIGHT, width=2.0)
    words(c, 0.3, 6.0, "harvest", pos="right", colour=RIGHT)
    arrow(c, [(4.9, 4.9), (4.9, 6.6)], "gone")
    words(c, 4.9, 7.4, [chem("NH3"), "ammonia"], colour=GONE)
    arrow(c, [(7.4, 4.9), (7.4, 6.6)], "gone")
    words(c, 7.4, 7.4, [chem("N2O"), "nitrous oxide"], colour=GONE)
    arrow(c, [(9.9, 4.9), (9.9, 6.6)], colour=GREY)
    words(c, 9.9, 7.4, [chem("N2"), "asleep again"], colour=GREY)
    arrow(c, [(8.4, 3.0), (8.4, 2.0), (11.6, 2.0)], "gone")
    words(c, 8.2, 1.65, r"nitrate, $\mathrm{NO_3^-}$, with the rain", colour=GONE)
    words(c, 2.2, 2.7, [r"ammonium, $\mathrm{NH_4^+}$,", "stays on the clay"])
    says(c, 13.4, 0.6, "drawn as an idea, without amounts")
