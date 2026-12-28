"""T4, Chapter 9, fig:crk-ladder-of-boiling-points. The boiling points of the light gases on one upright scale."""

from _t4_09 import BOIL, FULL, GREY, STEAM, WRONG, figure, page, says, tint, words

H = 3.45
SIDE = {"methane": -1, "ethene": -1, "ethane": 1, "propene": -1, "propane": 1, "butane": 1}


@figure("t4-09-ladder-of-boiling-points", size=(FULL, H), kind="graph",
        alt="An upright scale of temperature from -180 to 20 degrees with the boiling points of methane, ethene, ethane, propene, propane and butane. "
            "Hydrogen lies far below at -253. Arrows show the gap of 58 degrees between methane and ethene, of 15 between ethene and ethane and of 5.5 "
            "between propene and propane.")
def views(c):
    page(c, FULL, H)
    y = lambda t: 1.5 + 6.3 * (t + 180) / 200                                                  # noqa: E731
    x = 6.7
    c.polygon([(x - 0.18, y(-180)), (x + 0.18, y(-180)), (x + 0.18, y(20)), (x - 0.18, y(20))], fill=tint(STEAM, 0.75), color="ink", width=1.0)
    for t in range(-180, 21, 20):
        c.segment((x - 0.18, y(t)), (x, y(t)), color="ink", width=0.7)
    for t in (-150, -100, -50, 0):
        words(c, 0.9, y(t), f"{t} °C".replace("-", "−"), pos="right", colour=GREY)
        c.segment((2.3, y(t)), (2.7, y(t)), color=GREY, width=0.6, dash="solid", layer=0)
    for name, s in SIDE.items():
        t = BOIL[name]
        c.segment((x + 0.18 * s, y(t)), (x + 0.75 * s, y(t)), color="ink", width=1.4)
        words(c, x + 0.85 * s, y(t), f"{name}, {t} °C".replace("-", "−"), pos="right" if s > 0 else "left")
    for a, b, n in (("methane", "ethene", "58"), ("ethene", "ethane", "15"), ("propene", "propane", "5.5")):
        assert round(BOIL[b] - BOIL[a], 1 if n == "5.5" else None) == float(n)
        z = 11.0
        for t in (BOIL[a], BOIL[b]):
            c.segment((z - 0.15, y(t)), (z + 0.15, y(t)), color=WRONG, width=1.1)
        c.segment((z, y(BOIL[a])), (z, y(BOIL[b])), color=WRONG, width=1.1)
        words(c, z + 0.3, (y(BOIL[a]) + y(BOIL[b])) / 2, f"{n} degrees", pos="right", colour=WRONG)
    c.path([(x, 1.42), (x, 0.75)], color="ink", width=1.0, arrow="->")
    words(c, x + 0.3, 0.95, "far below: hydrogen, −253 °C", pos="right")
    says(c, 13.2, 0.25, "measured at the pressure of the air")
