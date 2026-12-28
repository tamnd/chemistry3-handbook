"""P9, Chapter 4: neighbours that move and neighbours that stand, traps in a crystal, and two tests."""

from _p9_aft import PALEGREEN, SEA, mix, words
from _p9_jab import BAD, FULL, GLOW, GREY, HEAT, INK, LIGHT, SPIN, ball, bold, card, dot, figure, heat, light, math, np, page, ring, star, tint, turn, wavy

COLOURS = "real"


@figure("p9-04-why-frozen", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Two fields with one excited molecule with a star in the middle. Left, liquid: the neighbours lie without order, each has a small arrow for its motion, and one of them touches the excited molecule, from which a wavy grey arrow goes out. Right, frozen glass: the neighbours lie without order too, but no arrow stands beside them, and a straight orange arrow for light goes out.")
def frozen(c):
    """P9, Chapter 4, fig:aft-why-frozen."""
    page(c, FULL, 2.7)
    rng = np.random.default_rng(7)
    for k, (head, foot) in enumerate((("liquid", "the energy goes to a neighbour"), ("frozen glass", "the energy waits, then light"))):
        x = 0.1 + 6.68 * k
        card(c, x, 0.1, x + 6.55, 6.75)
        words(c, x + 3.27, 6.35, bold(head))
        words(c, x + 3.27, 0.6, foot, color=HEAT if k == 0 else SPIN)
        mid = (x + 3.27, 3.5)
        spots = []
        while len(spots) < 12:
            u, v = x + 0.8 + 4.95 * rng.random(), 1.4 + 4.3 * rng.random()
            free = all(math.hypot(u - a, v - b) > 0.85 for a, b in spots) and math.hypot(u - mid[0], v - mid[1]) > 1.0
            lane = u > mid[0] and (abs(v - mid[1]) < 0.42 if k else abs((v - mid[1]) - 0.55 * (u - mid[0])) < 0.5 and u < mid[0] + 1.9)
            if free and not lane:
                spots.append((u, v))
        for u, v in spots:
            ball(c, u, v, 0.27)
            if k == 0:
                t = 2 * math.pi * rng.random()
                c.arrow((u + 0.33 * math.cos(t), v + 0.33 * math.sin(t)), (u + 0.68 * math.cos(t), v + 0.68 * math.sin(t)), color=INK, width=0.9)
        ball(c, *mid, 0.42, excited=True)
        if k == 0:
            ball(c, mid[0] - 0.66, mid[1] - 0.2, 0.27)
            heat(c, (mid[0] + 0.42, mid[1] + 0.23), (mid[0] + 1.75, mid[1] + 0.96), turns=3)
        else:
            light(c, (mid[0] + 0.5, mid[1]), (mid[0] + 2.7, mid[1]), color=SPIN)


@figure("p9-04-electron-in-a-trap", size=(FULL, 3.3), aspect="auto", kind="energy-profile",
        alt="A band at the top and two centres near the bottom, with a trap under the band in the middle. 1: a straight arrow goes up from the left centre to the band. 2: an electron moves in the band and falls into the trap. 3: it lies in the trap beside a clock. 4: a wavy arrow goes up from the trap to the band. 5: from the band it goes down to the right centre, and a straight blue arrow shows the light.")
def trap(c):
    """P9, Chapter 4, fig:aft-trap."""
    page(c, FULL, 3.3)
    low, high = 6.4, 7.6
    c.polygon([(0.4, low), (13.1, low), (13.1, high), (0.4, high)], fill=tint(GREY, 0.8), color=None)
    c.segment((0.4, low), (13.1, low), color=INK, width=1.4)
    words(c, 13.0, 8.0, "conduction band", pos="left")
    c.path([(5.35, low), (5.35, 4.3), (7.75, 4.3), (7.75, low)], color=INK, width=1.6)
    words(c, 6.55, 3.95, "trap")
    for x in (2.0, 11.2):
        c.segment((x - 0.9, 1.2), (x + 0.9, 1.2), color=GLOW, width=2.6)
        words(c, x, 0.75, "centre", color=GLOW)
    light(c, (2.0, 1.3), (2.0, 6.85), color=LIGHT)
    dot(c, 2.0, 7.0, color=SPIN)
    c.path([(2.25, 7.0), (3.0, 7.18), (3.8, 6.9), (4.6, 7.15), (5.5, 7.0), (5.85, 6.7)], color=SPIN, width=1.3)
    c.arrow((5.85, 6.7), (5.95, 4.8), color=SPIN, width=1.3)
    dot(c, 6.0, 4.52, color=SPIN)
    wavy(c, (6.95, 4.55), (6.95, 6.85), color=BAD, turns=4)
    c.path([(7.3, 7.0), (8.1, 7.18), (9.1, 6.9), (10.1, 7.15), (11.0, 7.0)], color=SPIN, width=1.3)
    light(c, (11.2, 6.85), (11.2, 1.3), color=GLOW)
    for x, y, n in ((1.55, 4.0, 1), (4.2, 7.38, 2), (6.0, 5.75, 3), (7.38, 5.4, 4), (10.75, 4.0, 5)):
        if n == 3:
            x, y = 6.55, 4.85
        c.circle((x, y), 0.24, fill="white", color=INK, width=0.9)
        words(c, x, y, str(n))
    words(c, 2.25, 3.3, "light goes in", pos="right", color=LIGHT)
    words(c, 7.95, 5.4, "a push of heat", pos="right", color=BAD)
    words(c, 11.45, 3.3, "light", pos="right", color=GLOW)
    words(c, 11.45, 2.84, "comes out", pos="right", color=GLOW)
    words(c, 6.55, 3.4, "3: here the time goes by", color=SPIN)


def lamp(c, x, y, k, hue):
    """A light with the strength k from 0 to 1: a disc and its rays."""
    if k == 0:
        c.circle((x, y), 0.3, fill="#1E293B", color=INK, width=1.0)
        return
    c.circle((x, y), 0.3, fill=mix(hue, "#1E293B", 1 - k) if k < 1 else hue, color=INK, width=1.0)
    for n in range(8):
        t = math.pi * n / 4
        c.segment((x + 0.4 * math.cos(t), y + 0.4 * math.sin(t)), (x + (0.45 + 0.3 * k) * math.cos(t), y + (0.45 + 0.3 * k) * math.sin(t)), color=INK, width=0.6 + 1.1 * k)


@figure("p9-04-two-tests", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table of two tests and two answers. Make it warmer: a triplet gets dimmer, a trap gets brighter and is dark sooner. Let air in: a triplet in a liquid is put out, a trap in a crystal shines as before. Beside each answer a small light before and after.")
def tests(c):
    """P9, Chapter 4, fig:aft-tests."""
    page(c, FULL, 2.7)
    words(c, 5.55, 6.4, bold("light from a triplet"), color=SPIN)
    words(c, 10.7, 6.4, bold("light from a trap"), color=INK)
    c.segment((0.3, 5.95), (13.2, 5.95), color=INK, width=0.9)
    c.segment((0.3, 3.1), (13.2, 3.1), color=GREY, width=0.6)
    for y, s, cells in ((4.65, ("make it", "warmer"), ((0.55, 0.2, "dimmer, over sooner"), (0.55, 1.0, "brighter, over sooner"))), (1.8, ("let air", "come in"), ((0.55, 0.0, "in a liquid: put out"), (0.55, 0.55, "as before")))):
        words(c, 0.4, y + 0.55, bold(s[0]), pos="right")
        words(c, 0.4, y + 0.08, bold(s[1]), pos="right")
        for x, hue, (a, b, w) in zip((5.55, 10.7), (SEA, PALEGREEN), cells, strict=True):
            lamp(c, x - 1.3, y + 0.32, a, hue)
            c.arrow((x - 0.4, y + 0.32), (x + 0.4, y + 0.32), color=GREY, width=1.4)
            lamp(c, x + 1.3, y + 0.32, b, hue)
            words(c, x, y - 0.95, w)


@figure("p9-04-check-which-light", size=(FULL, 3.4), aspect="auto", kind="story",
        alt="Four fields with a small picture and words. 1: a grain of rock on a warm plate, dark for years, shines when it is warmed. 2: a tube with a solution, shines for some milliseconds without air and not at all with air. 3: a plastic stick that was bent, shines for hours although no lamp has shone on it. 4: a sticker on a wall, brighter in the warm room than in the cold one.")
def stories(c):
    """P9, Chapter 4, fig:aft-check-light."""
    page(c, FULL, 3.4)
    texts = (("A grain of an old pot.", "Dark for years. It shines", "when it is warmed."), ("A solution without air.", "Late light for 2 ms.", "With air it has none."), ("A plastic stick, bent.", "It shines for hours.", "No lamp was needed."), ("A sticker on a wall.", "The warm room makes it", "brighter, and dark sooner."))
    for k, lines in enumerate(texts):
        x, y = 0.1 + 6.68 * (k % 2), 4.45 - 4.33 * (k // 2)
        card(c, x, y, x + 6.55, y + 4.18)
        words(c, x + 0.4, y + 3.72, bold(str(k + 1)), size="large")
        for j, s in enumerate(lines):
            words(c, x + 2.3, y + 2.6 - 0.55 * j, s, pos="right")
        u, v = x + 1.2, y + 2.0
        if k == 0:
            c.polygon([(u - 0.55, v - 0.2), (u - 0.35, v + 0.35), (u + 0.15, v + 0.5), (u + 0.55, v + 0.1), (u + 0.4, v - 0.3), (u - 0.1, v - 0.4)], fill="#FCD9A0", color=INK, width=1.1)
            for n in (-1, 0, 1):
                heat(c, (u + 0.35 * n, v - 1.25), (u + 0.35 * n, v - 0.5), color=BAD, turns=2, amp=0.06)
        elif k == 1:
            c.polygon([(u - 0.3, v + 0.55), (u - 0.3, v - 0.7), (u, v - 0.95), (u + 0.3, v - 0.7), (u + 0.3, v + 0.55)], fill=SEA, color=None)
            c.path([(u - 0.3, v + 1.0), (u - 0.3, v - 0.7), (u, v - 0.95), (u + 0.3, v - 0.7), (u + 0.3, v + 1.0)], color=INK, width=1.3)
            c.polygon([(u - 0.36, v + 1.0), (u + 0.36, v + 1.0), (u + 0.3, v + 1.25), (u - 0.3, v + 1.25)], fill=GREY, color=INK, width=0.9)
        elif k == 2:
            c.path([(u - 0.55, v - 0.75), (u - 0.05, v + 0.05), (u + 0.6, v + 0.55)], color=INK, width=11.0)
            c.path([(u - 0.53, v - 0.72), (u - 0.05, v + 0.05), (u + 0.57, v + 0.53)], color="#FDE047", width=8.6)
        else:
            c.polygon([(u - 0.8, v - 0.8), (u + 0.8, v - 0.8), (u + 0.8, v + 0.8), (u - 0.8, v + 0.8)], fill="#1E293B", color=INK, width=1.0)
            star(c, u, v, 0.55, color=PALEGREEN)
