"""T1, Chapter 9, Section 3. The bands of two boilers, one with little air and cooler smoke, one with much air and hot smoke. The still picture of a moving one."""

from _t1_09 import BACK, ENERGY, FULL, GREY, METAL, SMOKE, Bands, excess_from, figure, loss, page, rect, tint, words

H = 2.7


@figure("t1-09-chimney-slider", size=(FULL, H), kind="drawing",
        alt="Two boilers with the bands of their heat. The left one has 3 percent of oxygen in the dry smoke and smoke of 100 degrees Celsius, and the band of the smoke is narrow, 3.4 percent. The right one has 9 percent of oxygen and smoke of 220 degrees, and the band of the smoke is much wider, 12.6 percent.")
def way(c):
    page(c, FULL, H)
    s = Bands(c, per_cm=32.0)
    for k, (oxygen, hot) in enumerate(((3, 100), (9, 220))):
        x, y = 0.2 + 6.8 * k, 2.85
        roof = loss(excess_from(oxygen / 100), hot)
        assert round(roof, 1) == (3.4, 12.6)[k]
        rect(c, x + 1.9, 0.95, x + 4.1, 4.75, colour=GREY, width=1.0, fill=tint(METAL, 0.85), layer=BACK)
        s.band((x, y), (x + 2.2, y), 100, ENERGY)
        up, mid, down = s.split(y, (roof, 99 - roof, 1))
        s.band((x + 2.2, mid), (x + 5.2, mid), 99 - roof, ENERGY)
        w = s.wide(roof)
        c.path([(x + 2.2, up + w / 2), (x + 3.0, up + w / 2), (x + 3.0, 5.5), (x + 3.0 + w, 5.5), (x + 3.0 + w, up - w / 2), (x + 2.2, up - w / 2)], closed=True,
               color=SMOKE, width=0.5, fill=tint(SMOKE, 0.45))
        c.path([(x + 2.2, down), (x + 3.0, down), (x + 3.0, 0.6)], color=GREY, width=1.0, arrow="->")
        words(c, x + 1.0, y, ["gas", "100"])
        words(c, x + 4.4, mid, ["water", f"{99 - roof:.1f}"])
        words(c, x + 3.15 + w, 5.3, f"smoke {roof:.1f}", pos="right", colour=SMOKE)
        words(c, x + 3.15, 0.55, "walls 1", pos="right", colour=GREY)
        words(c, x + 3.0, 6.3, f"{oxygen} percent O₂, {hot} °C")
