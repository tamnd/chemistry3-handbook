"""E2, Chapter 6: CO2 leads and water vapour follows, and what happens when water is put in first."""

from _e2_06 import FINE, FULL, GREY, HEAT, STUFF, WATER, card, cloud, drop, figure, math, np, page, tint, words

H = 3.0
def step(c, x, y, a, b, color, w=2.75):
    card(c, x, y, x + w, y + 1.35, color=color, fill=tint(color, 0.9), width=1.2)
    words(c, x + w / 2, y + 0.92, a)
    words(c, x + w / 2, y + 0.42, b)


@figure("e2-06-water-follows", size=(FULL, H), kind="drawing",
        alt="Two rows of cards with arrows. Top: more CO2, warmer air, more water vapour, warmer again, with an arrow that goes back from warmer again to more water vapour and says each round smaller. Bottom: more water vapour put in first, a cloud and rain within days, and all as before.")
def draw(c):
    page(c, FULL, H)
    X = (0.1, 3.6, 7.1, 10.6)
    words(c, 0.1, 7.2, "CO₂ leads", STUFF, pos="right")
    for x, a, b, color in zip(X, ("more CO₂:", "the air gets", "it holds more", "the air gets"), ("a push", "warmer", "water vapour", "warmer again"), (STUFF, HEAT, WATER, HEAT), strict=True):
        step(c, x, 5.35, a, b, color)
    for x in X[:3]:
        c.arrow((x + 2.8, 6.02), (x + 3.45, 6.02), width=1.6)
    t = np.linspace(0, math.pi, 30)
    c.path([(10.35 + 1.75 * math.cos(a), 5.22 - 0.75 * math.sin(a)) for a in t], color=WATER, width=1.5)
    c.arrow((8.62, 5.12), (8.6, 5.3), color=WATER, width=1.5)
    words(c, 10.35, 4.05, "round again, and each round is smaller", WATER, size=FINE)
    c.segment((0.1, 3.4), (13.35, 3.4), color="muted", width=0.6)
    words(c, 0.1, 2.8, "water put in first", WATER, pos="right")
    for x, a, b, color in zip(X[:1] + X[2:], ("more water", "it rains out", "all is"), ("vapour", "within days", "as before"), (WATER, WATER, GREY), strict=True):
        step(c, x, 0.7, a, b, color)
    cloud(c, 5.0, 1.95, 0.55)
    for k in range(4):
        drop(c, 4.55 + 0.3 * k, 1.05 - 0.22 * (k % 2), 0.08)
    c.arrow((2.9, 1.38), (4.2, 1.38), width=1.6)
    c.arrow((5.85, 1.38), (6.95, 1.38), width=1.6)
    c.arrow((9.9, 1.38), (10.45, 1.38), width=1.6)
