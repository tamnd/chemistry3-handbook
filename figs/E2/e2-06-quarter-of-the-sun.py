"""E2, Chapter 6: a disc catches the light and a ball sends it out."""

from _e2_06 import FINE, FULL, SUN, YELLOW, earth, figure, heat, math, np, page, shine, tint, words

H = 2.55


@figure("e2-06-quarter-of-the-sun", size=(FULL, H), kind="drawing",
        alt="Three drawings of the earth. Left, parallel yellow rays go through a round disc of the size of the earth, 1361 watts for each square metre. In the middle, the same light is spread over the whole ball, 340. Right, a part goes back, and 240 are taken in and leave as infrared light on all sides.")
def draw(c):
    page(c, FULL, H)
    for x, a, b in ((2.15, "through the disc", "1361"), (6.75, "over the whole ball", "340"), (11.3, "taken in and sent out", "240")):
        words(c, x, 6.1, a)
        c.text((x, 0.55), r"\textsf{\large " + b + r"}\, W/m²", pos="center", gap=0)
    for k in range(7):
        y = 2.24 + 0.42 * k
        shine(c, (0.15, y), (1.62, y), width=1.1)
    c.path([(2.0 + 0.3 * math.cos(t), 3.5 + 1.4 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 80)], closed=True, color=SUN, fill=tint(YELLOW, 0.4), width=1.4)
    earth(c, 3.35, 3.5, 1.0)
    c.segment((2.0, 4.9), (3.35, 4.5), color="muted", width=0.6, dash="dashed")
    c.segment((2.0, 2.1), (3.35, 2.5), color="muted", width=0.6, dash="dashed")
    words(c, 2.15, 1.35, r"area $\pi R^2$")
    earth(c, 6.75, 3.5, 1.15)
    for k in range(12):
        t = math.radians(30 * k)
        shine(c, (6.75 + 1.95 * math.cos(t), 3.5 + 1.95 * math.sin(t)), (6.75 + 1.22 * math.cos(t), 3.5 + 1.22 * math.sin(t)), width=0.9)
    words(c, 6.75, 1.15, r"area $4\pi R^2$")
    earth(c, 11.3, 3.5, 1.15)
    for k in range(12):
        t = math.radians(30 * k + 15)
        heat(c, (11.3 + 1.24 * math.cos(t), 3.5 + 1.24 * math.sin(t)), (11.3 + 2.05 * math.cos(t), 3.5 + 2.05 * math.sin(t)), amp=0.05, long=0.22)
    words(c, 11.3, 1.15, "29 percent went back")
    c.arrow((4.65, 0.55), (5.55, 0.55))
    words(c, 5.1, 0.9, "a quarter", size=FINE)
    c.arrow((8.0, 0.55), (9.9, 0.55))
    words(c, 8.95, 0.9, "minus 29 percent", size=FINE)
