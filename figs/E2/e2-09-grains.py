"""E2, Chapter 9: grains. Why small grains push each other away, how a salt lets them meet, the three views of a floc, two ways to
grow, and the row of cups of the lab."""

from _e2_09 import (
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    JELLY,
    MUD,
    SOIL,
    STUFF,
    WATER,
    WET,
    card,
    figure,
    floc,
    glass,
    grain,
    heap,
    ion,
    math,
    np,
    page,
    stone,
    tint,
    words,
)


@figure("e2-09-grains-push-apart", size=(FULL, 2.6), kind="drawing",
        alt="Left, two brown grains with minus signs, each inside a pale cloud of small plus signs. The clouds touch, and two arrows point away from each other. Right, a curve of energy against distance: from the right it climbs a hill, and left of the hill it falls into a deep hole.")
def push(c):
    page(c, FULL, 2.6)
    rng = np.random.default_rng(3)
    for k, x in enumerate((1.75, 4.85)):
        c.circle((x, 3.5), 1.5, color=None, fill=tint(STUFF, 0.88), layer=BACK)
        grain(c, x, 3.5, 0.8, 2 + k, 7)
        for j in range(13):
            a, r = 2 * math.pi * j / 13 + rng.uniform(-0.15, 0.15), rng.uniform(1.0, 1.36)
            ion(c, x + r * math.cos(a), 3.5 + r * math.sin(a), 0.1)
    c.arrow((1.6, 5.45), (0.5, 5.45), color=INK, width=1.8)
    c.arrow((5.0, 5.45), (6.1, 5.45), color=INK, width=1.8)
    words(c, 3.3, 5.45, "they part")
    words(c, 3.3, 1.35, "a grain of clay is negative,", size=FINE)
    words(c, 3.3, 0.91, "and positive ions gather around it", size=FINE)
    x0, y0, mid = 7.9, 0.95, 2.9
    c.arrow((x0, y0), (x0, 6.0), color=INK, width=0.9)
    c.arrow((x0, mid), (13.2, mid), color=INK, width=0.9)
    words(c, x0 + 0.15, 6.2, "energy", pos="right")
    words(c, 12.2, mid - 0.4, "distance")
    s = np.linspace(0.07, 4.9, 500)                      # a hill of 2.4 cm and a deep hole, of invented size
    e = 6.4 * np.exp(-s / 0.75) - 0.62 / s
    keep = e > -1.75
    c.path([(x0 + 0.1 + u, mid + v) for u, v in zip(s[keep], e[keep], strict=True)], color=COMPUTED, width=1.9)
    top = int(np.argmax(e))
    a, b = x0 + 0.1 + s[top], mid + e[top]
    words(c, a + 0.5, b - 0.15, "the hill: they push", COMPUTED, pos="right", size=FINE)
    words(c, x0 + 0.75, 1.3, "the hole: they stick", COMPUTED, pos="right", size=FINE)
    stone(c, 12.2, mid + 0.36, 0.22, 4)
    c.arrow((11.9, mid + 0.42), (11.0, mid + 0.5), color=SOIL, width=1.2)


SPOTS = ((0.9, 4.1), (2.25, 4.45), (3.75, 4.0), (5.05, 4.5), (1.45, 2.75), (3.0, 2.95), (4.5, 2.6), (0.85, 1.35), (2.35, 1.4), (3.9, 1.25), (5.2, 1.5))


@figure("e2-09-salt-makes-them-meet", size=(FULL, 2.45), kind="drawing",
        alt="Two squares of water with the same eleven grains. Left, before the salt, the grains stand apart and carry only minus signs. Right, after the salt, positive ions sit on the grains, and the grains hang together in two loose heaps.")
def meet(c):
    page(c, FULL, 2.45)
    for x0, name in ((0.3, "before the salt"), (7.2, "after the salt")):
        c.polygon([(x0, 0.5), (x0 + 5.95, 0.5), (x0 + 5.95, 5.3), (x0, 5.3)], color=GREY, fill=WET, width=0.8, layer=FILL)
        words(c, x0 + 2.97, 5.75, name)
    for k, (x, y) in enumerate(SPOTS):
        grain(c, 0.3 + x, y, 0.4, k + 1, 6)
    c.arrow((6.35, 2.9), (7.1, 2.9), color=INK, width=1.6)
    k = 0
    for n, x, y, seed in ((6, 8.75, 3.35, 23), (5, 11.6, 2.2, 104)):
        p = np.array(heap(n, 0.39, seed))
        p = p - (p.max(axis=0) + p.min(axis=0)) / 2 + (x, y)
        for a, b in p:
            c.circle((a, b), 0.56, color=None, fill=tint(JELLY, 0.65), layer=FILL)
        for a, b in p:
            k += 1
            grain(c, a, b, 0.4, k, 6, ions=True)


def liquid(c, x, y, w, h, level, fill, mud=0.0):
    """A glass with a liquid of its own colour, and a layer of mud on the ground."""
    top = glass(c, x, y, w, h, level, fill)
    if mud:
        s = lambda t: w / 2 * (0.82 + 0.18 * t)
        c.polygon([(x - s(0), y + 0.05), (x + s(0), y + 0.05), (x + s(mud), y + mud * h), (x - s(mud), y + mud * h)], color=None, fill=tint(SOIL, 0.35))
    return top


@figure("e2-09-three-views-floc", size=(FULL, 2.5), kind="three-views",
        alt="Three panels. What you see: a glass of brown water, and beside it a glass of clear water over a layer of mud. What the particles do: grains with positive ions on their skin hang together in a jelly and sink. What the symbols say: an aluminium ion and three hydrogencarbonate ions give solid aluminium hydroxide and carbon dioxide.")
def three(c):
    page(c, FULL, 2.5)
    for k, name in enumerate(("what you see", "what the particles do", "what the symbols say")):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.15, x0 + 4.3, 5.55)
        words(c, x0 + 2.15, 6.0, name)
    liquid(c, 1.2, 1.75, 1.35, 2.3, 0.8, tint(MUD, 0.05))
    liquid(c, 3.35, 1.75, 1.35, 2.3, 0.8, WET, 0.15)
    c.arrow((1.98, 2.9), (2.58, 2.9), color=INK, width=1.4)
    words(c, 1.2, 1.2, "at the start", size=FINE)
    words(c, 3.35, 1.2, "after an hour", size=FINE)
    c.polygon([(4.75, 0.35), (8.7, 0.35), (8.7, 5.35), (4.75, 5.35)], color=None, fill=WET, layer=FILL)
    p = np.array(heap(7, 0.36, 21))
    p = p - (p.max(axis=0) + p.min(axis=0)) / 2 + (6.7, 3.25)
    for a, b in p:
        c.circle((a, b), 0.5, color=None, fill=tint(JELLY, 0.65), layer=FILL)
    for k, (a, b) in enumerate(p):
        grain(c, a, b, 0.37, k + 1, 6, ions=True)
    c.arrow((6.7, 1.45), (6.7, 0.6), color=SOIL, width=2.0)
    for k, line in enumerate((r"$\mathrm{Al^{3+} + 3\,HCO_3^-}$", r"$\longrightarrow$", r"$\mathrm{Al(OH)_3 + 3\,CO_2}$")):
        words(c, 11.14, 4.3 - 0.75 * k, line)
    words(c, 11.14, 1.75, "a white jelly, solid,", size=FINE)
    words(c, 11.14, 1.3, "that wraps up the grains", size=FINE)


@figure("e2-09-problem-flocs", size=(FULL, 2.5), kind="drawing",
        alt="Two ways to grow. Left, a small full ball of grains and one of twice the width, packed close. Right, a small loose floc and a larger one of about twice the width, with wide gaps between its grains.")
def grow(c):
    page(c, FULL, 2.5)
    r = 0.2
    for x, name in ((3.2, "a full ball"), (10.2, "a floc with gaps")):
        words(c, x, 5.95, name)
    c.segment((6.73, 0.4), (6.73, 6.0), color="light", width=0.9)
    for x, n in ((1.35, 7), (4.5, 31)):
        for k, (a, b) in enumerate(heap(n, r, loose=False)):
            stone(c, x + a, 3.0 + b, 1.04 * r, k + 1, width=0.7)
    for x, n, seed in ((8.0, 7, 65), (11.5, 22, 87)):
        floc(c, x, 3.0, n, r, seed, jelly=False)
    for a, b in ((2.2, 3.0), (9.0, 9.7)):
        c.arrow((a, 3.0), (b, 3.0), color=INK, width=1.4)
    words(c, 3.2, 0.5, "the same density", size=FINE)
    words(c, 10.2, 0.5, "less and less density", size=FINE)


@figure("e2-09-lab-milky-glass", size=(FULL, 2.6), kind="drawing",
        alt="Five equal cups with a white liquid stand in a row and are named A nothing, B 1 g vinegar, C 3 g vinegar, D 10 g vinegar and S salt. On the right an eye looks through a cup at a page of small print behind it.")
def lab(c):
    page(c, FULL, 2.6)
    milk = "#F5F2E9"
    for k, (name, what) in enumerate((("A", "nothing"), ("B", "1 g vinegar"), ("C", "3 g vinegar"), ("D", "10 g vinegar"), ("S", "2 g salt"))):
        x = 1.0 + 1.78 * k
        glass(c, x, 2.4, 1.3, 1.9, 0.8, milk)
        words(c, x, 3.1, r"\textbf{" + name + "}")
        words(c, x, 1.95, what, size=FINE)
    c.segment((0.2, 2.35), (9.0, 2.35), color=GREY, width=1.0)
    words(c, 4.55, 5.2, "five cups with the same white water")
    words(c, 4.55, 1.05, "write on each cup: LAB, DO NOT DRINK", STUFF, size=FINE)
    c.segment((9.35, 0.6), (9.35, 6.0), color="light", width=0.9)
    x = 11.7
    c.polygon([(12.6, 2.5), (13.2, 2.75), (13.2, 4.65), (12.6, 4.4)], color=INK, fill="white", width=0.9)
    for j in range(6):
        c.segment((12.7, 2.78 + 0.27 * j), (13.1, 2.94 + 0.27 * j), color=INK, width=0.7)
    glass(c, x, 2.55, 1.15, 1.75, 0.8, milk)
    eye(c, 9.95, 3.35)
    c.path([(10.3, 3.35), (12.75, 3.45)], color=GREY, width=0.9, dash="dashed")
    words(c, 11.4, 5.2, "can you read the print?")
    words(c, 9.95, 1.95, "eye", size=FINE)
    words(c, 11.7, 1.95, "cup", size=FINE)
    words(c, 12.95, 1.95, "print", size=FINE)


def eye(c, x, y, s=0.42):
    t = np.linspace(-1, 1, 25)
    c.polygon([(x + s * u, y + 0.55 * s * (1 - u * u)) for u in t] + [(x + s * u, y - 0.55 * s * (1 - u * u)) for u in t[::-1]], color=INK, fill="white", width=1.2)
    c.circle((x + 0.12 * s, y), 0.3 * s, color=WATER, fill=tint(WATER, 0.4), width=0.9)
    c.point((x + 0.12 * s, y), color=INK, r=1.2)
