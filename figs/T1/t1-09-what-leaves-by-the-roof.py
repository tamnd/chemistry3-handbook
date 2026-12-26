"""T1, Chapter 9, Section 3. The heat of the gas as a band that divides: water, walls, smoke."""

from _t1_09 import BACK, ENERGY, FULL, GREY, METAL, SMOKE, Bands, figure, loss, page, rect, tint, words

H = 2.7


@figure("t1-09-what-leaves-by-the-roof", size=(FULL, H), kind="drawing",
        alt="A wide red band on the left for the heat of the gas, 100 percent of the lower heating value. In the boiler it divides. A band of 93 percent goes on into the water, a thin band of 1 percent goes down through the walls, and a band of 6.0 percent turns up into the chimney with the smoke of 150 degrees Celsius.")
def way(c):
    page(c, FULL, H)
    roof = loss(0.2, 150)
    assert round(roof, 1) == 6.0
    s = Bands(c, per_cm=32.0)
    y = 2.9
    rect(c, 4.6, 0.95, 7.4, 5.3, colour=GREY, width=1.0, fill=tint(METAL, 0.85), layer=BACK)
    words(c, 5.4, 4.95, "boiler", colour=GREY)
    s.band((0.3, y), (5.0, y), 100, ENERGY)
    up, mid, down = s.split(y, (roof, 93, 1))
    s.band((5.0, mid), (10.2, mid), 93, ENERGY)
    w = s.wide(roof)
    c.path([(5.0, up + w / 2), (6.35, up + w / 2), (6.35, 5.9), (6.35 + w, 5.9), (6.35 + w, up - w / 2), (5.0, up - w / 2)], closed=True, color=SMOKE, width=0.5, fill=tint(SMOKE, 0.45))
    c.path([(5.0, down), (6.0, down), (6.0, 0.55)], color=GREY, width=1.0, arrow="->")
    words(c, 2.5, y, ["heat of the gas", "100 percent"])
    words(c, 8.9, mid, ["into the water", "93.0 percent"])
    words(c, 6.8, 6.1, "with the smoke, 6.0 percent", pos="right", colour=SMOKE)
    words(c, 6.8, 5.65, "20 percent excess air, 150 °C", pos="right", colour="mutedtext")
    words(c, 6.25, 0.5, "through the walls, 1 percent", pos="right", colour=GREY)
    c.arrow((10.3, mid), (11.1, mid), color=ENERGY, width=1.6)
    s.ruler(12.0, y - s.wide(25) / 2, 25, r"25 \%")
