"""E2, Chapter 6: light of the sun comes in, and the infrared light of the ground does not get out so easily."""

from _e2_06 import AIR, BACK, FULL, HEAT, SOIL, SUN, card, figure, gas, ground, heat, page, shine, sun, tint, words

H = 2.75


@figure("e2-06-look-here-first", size=(FULL, H), kind="drawing",
        alt="A drawing: a yellow ray of the sun goes through a layer of air down to the ground. Three wavy rays leave the ground. One goes through the air to space, and two end at molecules of carbon dioxide in the air. From the air wavy rays go up to space and down to the ground. A question mark stands at the ground.")
def draw(c):
    page(c, FULL, H)
    ground(c, 0.1, 13.3, 0.75)
    c.polygon([(0.1, 2.6), (13.3, 2.6), (13.3, 4.7), (0.1, 4.7)], fill=tint(AIR, 0.82), color=None, layer=BACK)
    sun(c, 0.95, 6.15, 0.42)
    shine(c, (1.5, 5.85), (4.1, 0.85), width=3.2)
    words(c, 2.0, 6.3, "light of the sun, comes in", SUN, pos="right")
    for x, y, a, b in ((5.95, 3.35, 8, 180), (8.35, 3.85, -25, 135), (10.9, 3.2, 15, 180), (4.55, 4.15, 50, 180), (12.45, 4.1, -40, 180), (7.3, 4.25, 20, 180)):
        gas(c, x, y, r=0.17, turn=a, angle=b)
    heat(c, (5.95, 0.85), (5.95, 3.05), width=1.8)
    heat(c, (8.35, 0.85), (8.35, 3.5), width=1.8)
    heat(c, (10.0, 0.85), (10.0, 6.0), width=1.8)
    heat(c, (8.75, 4.15), (9.15, 6.0))
    heat(c, (6.4, 3.05), (7.1, 0.95))
    heat(c, (11.1, 2.95), (11.6, 0.95))
    heat(c, (12.2, 4.4), (11.9, 6.0))
    words(c, 10.0, 6.35, "infrared light, goes out", HEAT)
    words(c, 13.2, 3.55, "the air", AIR, pos="left")
    words(c, 1.0, 1.25, "the ground", SOIL)
    card(c, 2.1, 0.05, 11.4, 0.5, fill="white", color=None)
    words(c, 6.7, 0.25, "What must the ground do so that the account is even?")
