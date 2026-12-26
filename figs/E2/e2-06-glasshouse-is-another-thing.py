"""E2, Chapter 6: a glasshouse keeps the warm air in, and the earth keeps back infrared light."""

from _e2_06 import FINE, FULL, GREY, HEAT, figure, gas, ground, heat, math, np, page, plant, shine, sun, words

H = 3.05


@figure("e2-06-glasshouse-is-another-thing", size=(FULL, H), kind="drawing",
        alt="Two drawings beside each other. Left, a glasshouse with a plant: round arrows show that the warm air rises, meets the roof and comes down again. Right, open ground with a plant: the warm air rises freely past the edge of the picture, and molecules of carbon dioxide take infrared light of the ground and send a part of it back down.")
def draw(c):
    page(c, FULL, H)
    for x0, x1, name in ((0.1, 6.45, "a glasshouse"), (7.0, 13.35, "the earth")):
        ground(c, x0, x1, 1.0)
        words(c, (x0 + x1) / 2, 7.4, name)
    c.path([(0.9, 1.0), (0.9, 4.0), (3.27, 5.5), (5.65, 4.0), (5.65, 1.0)], color="#0E7490", width=2.2)
    c.segment((0.9, 4.0), (5.65, 4.0), color="#0E7490", width=0.8)
    c.segment((3.27, 5.5), (3.27, 4.0), color="#0E7490", width=0.8)
    plant(c, 3.27, 1.0, 0.85)
    for s in (-1, 1):
        pts = [(3.27 + s * (1.45 + 0.62 * math.cos(t)), 2.5 + 0.95 * math.sin(t)) for t in np.linspace(math.radians(200), math.radians(-130), 50)]
        c.path(pts, color=HEAT, width=1.5, arrow="->")
    words(c, 3.27, 3.62, "warm air stays in", HEAT, size=FINE)
    sun(c, 0.75, 6.45, 0.36)
    shine(c, (1.2, 6.15), (2.3, 5.1), width=2.2)
    c.segment((4.6, 4.75), (5.0, 5.9), color="muted", width=0.7)
    words(c, 5.0, 6.15, "the roof stops the air")
    words(c, 3.27, 0.35, "It is warm because nothing blows away.")
    sun(c, 7.55, 6.45, 0.36)
    shine(c, (7.85, 6.05), (8.85, 1.1), width=2.2)
    plant(c, 8.0, 1.0, 0.6)
    c.path([(9.55, 1.4), (9.4, 2.6), (9.75, 3.8), (9.5, 5.2), (9.65, 6.9)], smooth=True, color=GREY, width=1.8, arrow="->")
    words(c, 9.8, 6.55, "the air rises freely", GREY, pos="right")
    for x, y, a, b in ((10.75, 4.1, 0, 135), (12.2, 5.0, 25, 180), (12.6, 3.3, -35, 180), (10.6, 5.5, -20, 180)):
        gas(c, x, y, r=0.19, turn=a, angle=b)
    heat(c, (10.75, 1.1), (10.75, 3.75), width=1.7)
    heat(c, (11.1, 3.8), (11.65, 1.15))
    heat(c, (12.75, 1.1), (12.75, 2.95), width=1.7)
    heat(c, (12.45, 5.3), (12.85, 6.2))
    heat(c, (12.3, 3.05), (12.1, 1.15))
    words(c, 10.17, 0.35, "It is warm because infrared light comes back.")
