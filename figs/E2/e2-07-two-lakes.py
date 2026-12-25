"""E2, Chapter 7: the same rain on bare rock and on a thick soil, and the pond below each."""

from _e2_07 import AIR, BACK, BLUE, FINE, FULL, INK, LIFE, SOIL, STUFF, WATER, cloud, figure, page, rain, tint, words

H = 3.1
ROCK = "#C9CDD3"
SIDES = ((0.1, False, "Mud Pond", "pH 4.70", "buffer −25 µmol/L"), (6.9, True, "Salmon Pond", "pH 6.83", "buffer +51 µmol/L"))


@figure("e2-07-two-lakes", size=(FULL, H), kind="drawing",
        alt="Two hillsides under one cloud from which rain with pH 4.4 falls. Left a slope of bare grey rock with almost no soil: an arrow runs along its surface to Mud Pond, pH 4.70, buffer minus 25. Right a slope with thick brown soil and grass: a curved arrow goes slowly down through the soil and comes out in Salmon Pond, pH 6.83, buffer plus 51.")
def draw(c):
    page(c, FULL, H)
    c.segment((6.73, 0.9), (6.73, 5.6), color="light", width=1.0)
    cloud(c, 6.73, 7.0, 0.85)
    words(c, 7.95, 7.15, "one cloud, rain with pH 4.4", AIR, pos="right")
    for x0, thick, name, ph, buffer in SIDES:
        top = [(0.0, 5.2), (1.4, 4.85), (2.7, 3.95), (3.5, 2.9), (4.1, 2.15), (5.3, 1.75), (6.45, 1.75)]
        skin = 1.05 if thick else 0.0
        rock = [(x0 + a, b - skin * (1 if a < 4 else 0.4)) for a, b in top]
        c.polygon([(x0, 1.0)] + rock + [(x0 + 6.45, 1.0)], fill=ROCK, color=None, layer=BACK)
        if thick:
            c.polygon([(x0 + a, b) for a, b in top] + rock[::-1], fill=tint(SOIL, 0.5), color=None, layer=BACK)
        c.path([(x0 + a, b) for a, b in top], color=SOIL if thick else INK, width=1.4)
        c.polygon([(x0 + 3.6, 2.8), (x0 + 4.1, 2.17), (x0 + 5.3, 1.77), (x0 + 6.45, 1.77), (x0 + 6.45, 2.8)], fill=tint(BLUE, 0.4), color=None)
        c.segment((x0 + 3.6, 2.8), (x0 + 6.45, 2.8), color=WATER, width=1.4)
        rain(c, x0 + 0.5, x0 + 3.9, 5.35, 6.7, 11, seed=4)
        if thick:
            for a, b in ((0.3, 5.12), (0.8, 5.0), (1.7, 4.64), (2.2, 4.3), (2.9, 3.69)):
                c.segment((x0 + a, b), (x0 + a - 0.06, b + 0.27), color=LIFE, width=1.0)
                c.segment((x0 + a, b), (x0 + a + 0.09, b + 0.29), color=LIFE, width=1.0)
            c.path([(x0 + 0.95, 5.1), (x0 + 1.05, 4.5), (x0 + 1.75, 3.95), (x0 + 2.6, 3.15), (x0 + 3.1, 2.55), (x0 + 3.85, 2.3)], color=WATER, width=2.0, smooth=True, arrow="->")
            words(c, x0 + 0.15, 2.0, "weeks in the soil:", pos="right", size=FINE)
            words(c, x0 + 0.15, 1.6, "acid out, calcium in", pos="right", size=FINE)
        else:
            c.path([(x0 + 0.5, 5.25), (x0 + 1.5, 4.98), (x0 + 2.85, 4.05), (x0 + 3.55, 3.12)], color=WATER, width=2.0, smooth=True, arrow="->")
            words(c, x0 + 0.15, 2.0, "hours over bare rock:", pos="right", size=FINE)
            words(c, x0 + 0.15, 1.6, "nothing happens", pos="right", size=FINE)
        words(c, x0 + 5.1, 3.35, name)
        words(c, x0 + 3.22, 0.55, f"{ph}, {buffer}", STUFF if not thick else WATER)
