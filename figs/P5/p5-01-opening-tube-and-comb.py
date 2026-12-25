"""P5, Chapter 1, fig:wlt-opening-tube-and-comb. Two strips of light, without and with a clear gas."""

from _p5_01 import BACK, FULL, GREY, co_comb, figure, lamp, page, photon, say, says, tint, tube

H = 3.3


@figure("p5-01-opening-tube-and-comb", size=(FULL, H), kind="drawing",
        alt="Two rows. In each one light goes from a lamp through a tube and a grating onto a long strip. Above, the tube is empty and the strip is bright from end to end. Below, a clear gas is in the tube, and the strip has a comb of fine dark lines with one tooth missing in the middle.")
def draw(c):
    page(c, FULL, H)
    comb = co_comb()
    for k, y in enumerate((6.1, 2.0)):
        lamp(c, 0.5, y)
        photon(c, (0.95, y), (1.6, y), GREY, waves=2, height=0.09, head=0.18)
        tube(c, 1.7, y - 0.45, 4.3, y + 0.45, gas=0 if k == 0 else 30)
        photon(c, (4.4, y), (5.05, y), GREY, waves=2, height=0.09, head=0.18)
        c.polygon([(5.2, y - 0.6), (5.45, y - 0.6), (5.45, y + 0.6), (5.2, y + 0.6)], color=GREY, width=0.8, fill=tint(GREY, 0.7))
        for i in range(7):
            c.segment((5.2, y - 0.5 + 0.165 * i), (5.45, y - 0.42 + 0.165 * i), color="ink", width=0.5)
        c.polygon([(5.45, y - 0.15), (6.5, y - 0.75), (6.5, y + 0.75), (5.45, y + 0.15)], color=tint(GREY, 0.85), width=0.3, fill=tint(GREY, 0.88), layer=BACK)
        c.polygon([(6.5, y - 0.75), (13.4, y - 0.75), (13.4, y + 0.75), (6.5, y + 0.75)], color=GREY, width=0.8, fill=tint(GREY, 0.72), layer=BACK)
        if k:
            for _, place, s in comb:
                at = 6.65 + 6.6 * (place - 2018) / (2244 - 2018)
                c.segment((at, y - 0.75), (at, y + 0.75), color=tint("#111827", 0.72 * (1 - s)), width=1.3)
        say(c, 3.0, y - 0.95, ("empty", "a clear gas")[k], pos="center")
        say(c, 9.95, y + 1.1, ("light at every place", "gaps at a few exact places")[k], pos="center")
    say(c, 0.5, 7.25, "lamp", pos="center", color="mutedtext")
    say(c, 5.33, 7.25, "grating", pos="center", color="mutedtext")
    say(c, 9.95, 0.75, r"middle of the comb: $2143\ \text{cm}^{-1}$", pos="center", color="mutedtext")
    says(c, 13.4, 0.15, "measured places, calculated depths")
