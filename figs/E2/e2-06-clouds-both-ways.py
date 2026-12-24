"""E2, Chapter 6: a low thick cloud that cools and a high thin cloud that warms."""

from _e2_06 import BLUE, FINE, FULL, GREY, HEAT, cloud, figure, ground, heat, page, shine, tint, words

H = 3.0


@figure("e2-06-clouds-both-ways", size=(FULL, H), kind="drawing",
        alt="Left a low and thick cloud with the name 280 K: much sunlight is thrown back from its top and little reaches the ground, and three strong wavy rays of infrared light go up. Right a high and thin cloud with the name 220 K: the sunlight passes through it to the ground, and one thin wavy ray goes up.")
def draw(c):
    page(c, FULL, H)
    for x, name, sum_ in ((3.3, "low and thick", "cools"), (10.1, "high and thin", "warms")):
        words(c, x, 7.25, name)
        ground(c, x - 3.0, x + 3.0, 0.9)
        words(c, x, 0.3, sum_, HEAT if sum_ == "warms" else BLUE)
    c.segment((6.7, 0.2), (6.7, 7.3), color="muted", width=0.6)
    cloud(c, 3.3, 2.35, 1.45)
    shine(c, (0.7, 6.7), (2.35, 3.35), width=3.0)
    shine(c, (2.45, 3.35), (3.3, 6.7), width=2.4)
    shine(c, (2.6, 1.6), (2.75, 0.95), width=0.9)
    for k in range(3):
        heat(c, (3.95 + 0.6 * k, 3.0 - 0.15 * k), (4.3 + 0.75 * k, 6.2), width=1.6)
    words(c, 3.2, 2.2, "280 K")
    cloud(c, 10.1, 5.05, 0.75, GREY)
    c.polygon([(8.5, 4.75), (9.8, 5.05), (11.7, 4.95), (11.9, 4.72), (10.2, 4.55)], fill=tint(GREY, 0.8), color=GREY, width=0.7)
    shine(c, (7.6, 6.7), (9.0, 5.1), width=3.0)
    shine(c, (9.2, 4.5), (9.95, 0.95), width=2.6)
    shine(c, (9.05, 5.15), (9.5, 6.7), width=0.8)
    heat(c, (11.3, 5.05), (11.7, 6.6), width=0.8)
    words(c, 10.5, 4.85, "220 K", size=FINE)
    heat(c, (11.5, 1.0), (11.2, 4.45), width=1.6)
    words(c, 11.65, 2.7, "caught", HEAT, pos="right", size=FINE)
