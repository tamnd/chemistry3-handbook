"""E2, Chapter 2: two rooms and one ratio. The bottles, the counted dots, the cloud and the two worlds of ammonia."""

from _e2_02 import (
    AIR,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    OIL,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    bottle,
    card,
    dots,
    figure,
    kaw,
    lines,
    np,
    page,
    room,
    spread,
    tint,
    words,
)


def traffic(c, x, y, k=3, long=0.8, step=0.55):
    """k arrows up and k arrows down through a surface at the height y, all of one size."""
    for i in range(2 * k):
        a = x + (i - (2 * k - 1) / 2) * step
        up = i % 2 == 0
        c.arrow((a, y - long / 2 if up else y + long / 2), (a, y + long / 2 if up else y - long / 2), color=INK, width=1.3)


@figure("e2-02-equal-traffic", size=(FULL, 2.7), kind="particles",
        alt="Left a closed bottle, half water and half gas. A square of its surface is drawn large at the right: 12 red dots in the gas and 10 in the water, with three arrows up and three arrows down through the surface, all of the same size.")
def equal(c):
    page(c, FULL, 2.7)
    top = bottle(c, 2.0, 0.6, 2.2, 3.7, 0.5)
    room(c, 1.7, top - 0.3, 2.3, top + 0.3, None, GREY)
    for p, q in (((2.3, top + 0.3), (4.6, 6.4)), ((2.3, top - 0.3), (4.6, 0.6))):
        c.segment(p, q, color=GREY, width=0.7, dash="dashed")
    room(c, 4.6, 3.5, 9.4, 6.4, SKY)
    room(c, 4.6, 0.6, 9.4, 3.5, WET)
    dots(c, spread(12, 4.85, 4.35, 9.15, 6.2, 3, 0.55))
    dots(c, spread(10, 4.85, 0.8, 9.15, 2.7, 5, 0.6))
    traffic(c, 7.0, 3.5)
    words(c, 9.7, 5.6, "gas", AIR, pos="right")
    words(c, 9.7, 5.15, "12 dots", pos="right", size=FINE)
    words(c, 9.7, 1.95, "water", WATER, pos="right")
    words(c, 9.7, 1.5, "10 dots", pos="right", size=FINE)
    lines(c, 9.7, 3.75, ["as many go up", "as come down"], pos="right")


@figure("e2-02-three-views-between-two-boxes", size=(FULL, 2.5), kind="three-views",
        alt="Three panels. What you see: a closed bottle with water, and nothing moves. What the particles do: red dots above and below a surface, with an arrow up and an arrow down of the same size. What the symbols say: X in air and X in water with a double arrow, and K-aw is the ratio of the two concentrations.")
def three(c):
    page(c, FULL, 2.5)
    for k, name in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.15, x0 + 4.3, 5.55)
        words(c, x0 + 2.15, 6.0, name)
    bottle(c, 2.3, 0.7, 1.7, 2.9, 0.5)
    room(c, 5.0, 2.85, 8.45, 5.1, SKY, None)
    room(c, 5.0, 0.6, 8.45, 2.85, WET, None)
    c.segment((5.0, 2.85), (8.45, 2.85), color=WATER, width=1.2)
    dots(c, spread(7, 5.2, 3.5, 8.25, 4.95, 2, 0.6))
    dots(c, spread(6, 5.2, 0.8, 8.25, 2.2, 4, 0.6))
    for a, up in ((6.35, True), (7.1, False)):
        c.arrow((a, 2.45 if up else 3.25), (a, 3.25 if up else 2.45), color=INK, width=1.4)
    words(c, 11.14, 4.2, r"X(air) $\rightleftharpoons$ X(water)")
    words(c, 11.14, 2.4, r"$K_\mathrm{aw} = \dfrac{c_\mathrm{air}}{c_\mathrm{water}}$")


@figure("e2-02-ratio-ten", size=(FULL, 3.2), kind="particles",
        alt="Two boxes with an upper and a lower room. Left, both rooms are one square: 20 dots above and 2 below. Right, the upper room is one square with 20 dots, and the lower room is 20 squares with 2 dots in each, 40 in all.")
def ratio(c):
    page(c, FULL, 3.2)
    s = 1.25                                                                         # every square has the same side
    x, y = 1.3, 3.5
    room(c, x, y, x + s, y + s, SKY)
    room(c, x, y - s, x + s, y, WET)
    dots(c, [(x + s * (0.12 + 0.19 * i), y + s * (0.14 + 0.24 * j)) for i in range(5) for j in range(4)], 1.9)
    dots(c, [(x + 0.35 * s, y - 0.4 * s), (x + 0.7 * s, y - 0.65 * s)], 1.9)
    words(c, x + s + 0.2, y + s / 2, "20", STUFF, pos="right")
    words(c, x + s + 0.2, y - s / 2, "2", STUFF, pos="right")
    words(c, x + s / 2 + 0.2, 1.05, "20 of 22 are above:")
    words(c, x + s / 2 + 0.2, 0.57, "91 percent", COMPUTED)
    x, y = 5.0, 6.55
    x0 = x + 2 * s
    room(c, x0, y, x0 + s, y + s, SKY)
    dots(c, [(x0 + s * (0.12 + 0.19 * i), y + s * (0.14 + 0.24 * j)) for i in range(5) for j in range(4)], 1.9)
    words(c, x0 + s + 0.2, y + s / 2, "20", STUFF, pos="right")
    rng = np.random.default_rng(8)
    for i in range(5):
        for j in range(4):
            a, b = x + i * s, y - (j + 1) * s
            room(c, a, b, a + s, b + s, WET, tint(WATER, 0.5), 0.5)
            p = rng.uniform(0.15, 0.42)
            dots(c, [(a + p * s, b + rng.uniform(0.2, 0.8) * s), (a + (1 - p) * s, b + rng.uniform(0.2, 0.8) * s)], 1.9)
    room(c, x, y - 4 * s, x + 5 * s, y, None)
    words(c, x + 5 * s + 0.2, y - 2 * s, "40", STUFF, pos="right")
    words(c, x + 2.5 * s, 1.05, "20 of 60 are above:")
    words(c, x + 2.5 * s, 0.57, "33 percent", COMPUTED)
    lines(c, 11.75, 6.9, [r"$K = 10$", "in both"], pos="right")


@figure("e2-02-bottle-of-benzene", size=(FULL, 2.6), kind="drawing",
        alt="Two bottles of one litre. The left one is half full, with 18 percent of the benzene in the air and 82 percent in the water. The right one is full to the brim, and all 100 percent are in the water.")
def benzene(c):
    page(c, FULL, 2.6)
    share = kaw("benzene") * 0.5 / (kaw("benzene") * 0.5 + 0.5)
    top = bottle(c, 3.0, 0.5, 2.5, 3.6, 0.55)
    words(c, 3.0, top + 0.9, rf"\textbf{{{100 * share:.0f} percent}}", STUFF)
    words(c, 3.0, 1.4, rf"\textbf{{{100 - round(100 * share):.0f} percent}}", STUFF)
    lines(c, 4.5, top + 1.12, ["0.5 L of air. It holds as much", rf"as {kaw('benzene') * 0.5:.2f} L of water."], pos="right", size=FINE, step=0.42)
    words(c, 4.5, 1.4, "0.5 L of water", pos="right", size=FINE)
    bottle(c, 10.2, 0.5, 2.5, 3.6, 1.0)
    words(c, 10.2, 2.2, r"\textbf{100 percent}", STUFF)
    lines(c, 11.65, 2.4, ["1 L of water,", "and no air"], pos="right", size=FINE, step=0.42)


@figure("e2-02-check-ratio", size=(FULL, 2.2), kind="particles",
        alt="A box with an upper and a lower room of four squares each. In the upper room there are 12 dots, and in the lower room 4.")
def check(c):
    page(c, FULL, 2.2)
    s, x, y = 1.9, 2.9, 2.75
    for j, (fill, n) in enumerate(((SKY, 3), (WET, 1))):
        for i in range(4):
            a, b = x + i * s, y - j * s
            room(c, a, b, a + s, b + s, fill, tint(GREY, 0.4), 0.6)
            dots(c, spread(n, a + 0.3, b + 0.3, a + s - 0.3, b + s - 0.3, 10 * j + i + 1, 0.55), 2.6)
    room(c, x, y, x + 4 * s, y + s, None, INK, 1.4)
    room(c, x, y - s, x + 4 * s, y, None, INK, 1.4)
    words(c, x - 0.25, y + s / 2, "upper room", pos="left")
    words(c, x - 0.25, y - s / 2, "lower room", pos="left")


@figure("e2-02-cloud-washes-some", size=(FULL, 2.8), kind="particles",
        alt="A piece of a cloud with one large drop in the middle. Ten filled squares, nitric acid: seven are in the drop and three in the air. Ten open rings, benzene: all ten are in the air.")
def cloud(c):
    page(c, FULL, 2.8)
    room(c, 0.4, 0.4, 9.2, 6.7, SKY, tint(AIR, 0.3))
    x, y, r = 4.8, 3.3, 1.55
    c.circle((x, y), r, color=WATER, fill=WET, width=1.6)
    words(c, x, y - r - 0.32, "a drop", WATER)

    def acid(p):
        a, b = p
        c.polygon([(a - 0.12, b - 0.12), (a + 0.12, b - 0.12), (a + 0.12, b + 0.12), (a - 0.12, b + 0.12)], fill=STUFF, color=STUFF, width=0.6)

    for k in range(7):
        a = 2 * np.pi * k / 6
        acid((x, y) if k == 6 else (x + 0.95 * np.cos(a), y + 0.95 * np.sin(a)))
    out = [p for p in spread(60, 0.8, 0.8, 8.8, 6.3, 7, 0.75) if np.hypot(p[0] - x, p[1] - y) > r + 0.45 and not (abs(p[0] - x) < 0.9 and p[1] < y)][:13]
    for p in out[:3]:
        acid(p)
    for p in out[3:]:
        c.circle(tuple(p), 0.14, color=COMPUTED, fill="white", width=1.7)
    acid((9.8, 5.45))
    lines(c, 10.05, 5.45, ["nitric acid:", "7 of 10", "in the drop"], pos="right")
    c.circle((9.8, 2.9), 0.14, color=COMPUTED, fill="white", width=1.7)
    lines(c, 10.05, 2.9, ["benzene:", "none of 10", "in the drop"], pos="right")


@figure("e2-02-size-of-the-boxes", size=(FULL, 2.8), kind="drawing",
        alt="Left a jar with one litre of air over one litre of water. A thin line shows that less than 0.1 percent of the ammonia is in the air. Right a column with 1000 metres of air over 1 metre of water, and 41 percent of the ammonia is in the air. Beside each a bar with the two shares.")
def boxes(c):
    page(c, FULL, 2.8)
    k = kaw("ammonia")
    for x, name, share, up, down, high in ((0.6, "a closed jar", k / (1 + k), "1 L of air", "1 L of water", 1.95),
                                           (7.2, "a pond under the sky", 1000 * k / (1 + 1000 * k), "1 km of air", "1 m of water", 3.3)):
        y = 1.2
        low = 1.95 if high < 3 else 0.6
        room(c, x, y, x + 2.3, y + low, WET)
        room(c, x, y + low, x + 2.3, y + low + high, SKY)
        words(c, x + 1.15, y + low / 2, down, size=FINE)
        words(c, x + 1.15, y + low + high / 2, up, size=FINE)
        words(c, x + 1.9, 0.6, name)
        a, b = x + 3.0, x + 3.6
        tall = 3.9
        room(c, a, y, b, y + tall * (1 - share), tint(STUFF, 0.75), STUFF, 0.8)
        room(c, a, y + tall * (1 - share), b, y + tall, STUFF, STUFF, 0.8)
        words(c, (a + b) / 2, y + tall + 0.35, "ammonia", STUFF, size=FINE)
        said = f"{100 * share:.0f} percent" if share > 0.01 else "less than 0.1 percent"
        text = ["in the air:", *([said] if share > 0.01 else ["less than", "0.1 percent"])]
        lines(c, b + 0.15, y + tall - (0.2 if share < 0.01 else 0.6), text, pos="right", size=FINE, step=0.42)
        words(c, b + 0.15, y + 0.8, "in the water", pos="right", size=FINE)


@figure("e2-02-two-layers", size=(FULL, 2.6), kind="particles",
        alt="A glass vessel with a yellow layer of octanol on top of water. Above are 20 dots and below are 2. Two pipettes take a sample from each layer. At the right the ratio: 20 to 2 is 10, and its logarithm is 1.")
def layers(c):
    page(c, FULL, 2.6)
    x0, x1, y0, ym, y1 = 2.2, 6.4, 0.6, 3.0, 5.4
    room(c, x0, y0, x1, ym, WET, None)
    room(c, x0, ym, x1, y1, tint(OIL, 0.6), None)
    c.segment((x0, ym), (x1, ym), color=WATER, width=1.1)
    c.path([(x0, 6.2), (x0, y0), (x1, y0), (x1, 6.2)], color=INK, width=1.8)
    dots(c, spread(20, x0 + 0.25, ym + 0.25, x1 - 0.95, y1 - 0.2, 4, 0.42))
    dots(c, [(3.1, 1.3), (4.4, 2.3)])
    for a, b in ((5.75, 4.2), (6.1, 1.5)):
        c.segment((a, 6.5), (a, b), color=INK, width=2.6)
        c.segment((a, 6.46), (a, b + 0.06), color="white", width=1.3)
    words(c, x0 - 0.2, (ym + y1) / 2, "octanol", "#92600A", pos="left")
    words(c, x0 - 0.2, (y0 + ym) / 2, "water", WATER, pos="left")
    lines(c, 7.4, 5.0, ["a sample from each layer,", "the same volume"], pos="right")
    words(c, 7.4, 3.35, r"$K_\mathrm{ow} = \dfrac{20}{2} = 10$", pos="right")
    words(c, 7.4, 1.9, r"$\log K_\mathrm{ow} = 1$", pos="right")


@figure("e2-02-held-and-free", size=(FULL, 2.6), kind="particles",
        alt="Two pictures of a brown grain in water. Left nine red dots sit in the brown skin of the grain and one swims in the water. Right one dot sits in the skin and nine swim. In both an arrow in and an arrow out, of the same size.")
def held(c):
    page(c, FULL, 2.6)
    for x0, inside, name in ((0.3, 9, "nearly always held"), (6.93, 1, "hardly ever held")):
        room(c, x0, 0.95, x0 + 6.2, 6.4, WET, tint(WATER, 0.4))
        x, y = x0 + 2.35, 3.65
        c.circle((x, y), 1.75, color=SOIL, fill=tint(SOIL, 0.45), width=1.2)
        c.circle((x, y), 1.1, color=SOIL, fill="#E7D8C5", width=0.9)
        words(c, x, y, "sand", SOIL)
        turn = [2 * np.pi * (k + 0.5) / 9 for k in range(9)]
        ring = [(x + 1.42 * np.cos(a), y + 1.42 * np.sin(a)) for a in turn]
        free = [p for p in spread(60, x0 + 0.3, 1.2, x0 + 5.9, 6.15, 12, 0.8) if np.hypot(p[0] - x, p[1] - y) > 2.15 and not (p[0] > x + 1.4 and abs(p[1] - y) < 0.75)]
        dots(c, ring[:inside] if inside > 1 else [ring[2]], 2.8)
        dots(c, free[: 10 - inside], 2.8)
        c.arrow((x + 1.5, y + 0.28), (x + 2.6, y + 0.28), color=INK, width=1.3)
        c.arrow((x + 2.6, y - 0.28), (x + 1.5, y - 0.28), color=INK, width=1.3)
        words(c, x0 + 3.1, 0.5, name)


