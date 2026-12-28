"""T4, Chapter 13: current, hydrogen from water, and catching"""

from _t4_13 import arrow, BACK, figure, FILL, FIRE, FULL, GONE, GREY, MASS, page, POWER, pt, rect, tint, tonne, WATER, words

H = 2.95


@figure("t4-13-three-ways-out", size=(FULL, H), kind="drawing",
        alt="Three panels. In the first a coil with current heats a furnace; it removes the fire and not the equation. In the second current splits water into hydrogen and oxygen; it removes the equation where hydrogen is the raw material and asks for 50 megawatt hours for a tonne of hydrogen. In the third a wash takes the gas out of the smoke and a pipe leads it into a closed layer deep in the ground.")
def f(c):
    page(c, FULL, H)
    for x, title in ((2.3, "current for the fire"), (6.75, "hydrogen from water"), (11.2, "catching the gas")):
        rect(c, x - 2.12, 0.35, x + 2.12, 7.3, colour="light", width=1.0, layer=BACK)
        words(c, x, 6.95, title)
    # 1 a furnace with a coil
    rect(c, 0.95, 3.4, 3.65, 5.9, width=1.4, fill=tint(FIRE, 0.88))
    rect(c, 0.6, 4.75, 4.0, 5.25, colour=MASS, width=1.4, fill="#ffffff")
    c.path([(0.35, 3.95), (1.2, 3.95)] + [(1.2 + 0.2 * k, 3.95 + (0.28 if k % 2 else -0.28)) for k in range(1, 11)] + [(3.4, 3.95), (4.25, 3.95)], color=POWER, width=1.8)
    words(c, 2.3, 2.55, ["removes the fire,", "not the equation"])
    words(c, 2.3, 1.25, ["asks for current", "with little carbon"], colour=POWER)
    # 2 water taken apart
    for y in (5.75, 5.05):
        pt.molecule(c, (5.5, y), "H2O", r=0.24, turn=20)
    arrow(c, [(6.05, 5.4), (7.25, 5.4)], colour=POWER, width=2.0)
    words(c, 6.6, 5.75, "current", colour=POWER)
    for y in (5.9, 5.2):
        pt.molecule(c, (7.8, y), "H2", r=0.24, turn=20)
    pt.molecule(c, (7.85, 4.45), "O2", r=0.24, turn=10)
    words(c, 7.8, 6.4, "to the plant", colour=MASS)
    words(c, 6.6, 4.45, "to the air", colour=GREY)
    words(c, 6.85, 3.2, ["removes the equation", "where hydrogen is", "the raw material"])
    words(c, 6.85, 1.25, ["asks for 50 MWh", "for a tonne of hydrogen"], colour=POWER)
    # 3 a wash and a layer deep down
    rect(c, 9.4, 4.6, 10.1, 6.3, width=1.2, fill=tint(GREY, 0.8), layer=FILL)
    rect(c, 10.8, 4.6, 11.6, 6.3, colour=WATER, width=1.4, fill=tint(WATER, 0.85))
    words(c, 11.2, 5.45, "wash", colour=WATER)
    arrow(c, [(10.1, 5.0), (10.8, 5.0)], colour=GONE)
    c.segment((9.15, 4.6), (13.25, 4.6), width=1.2)
    c.polygon([(9.15, 3.65), (13.25, 3.65), (13.25, 4.0), (9.15, 4.0)], fill=tint(GREY, 0.55), color=None, layer=FILL)
    c.polygon([(9.15, 3.2), (13.25, 3.2), (13.25, 3.65), (9.15, 3.65)], fill=tint(GONE, 0.7), color=None, layer=FILL)
    arrow(c, [(11.6, 5.5), (12.5, 5.5), (12.5, 3.42)], colour=GONE, width=1.8)
    words(c, 11.2, 2.45, ["removes 85 to 90 percent", "of what it washes"])
    words(c, 11.2, 1.25, ["asks for heat, and for a", "place for good"], colour=WATER)
