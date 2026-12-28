"""P9, Chapter 12: the drawings and the tables. The beam and its floors, the energy map of ozone, the atom with a choice, the family of O and O3."""

from _p9_chp import (
    GREY,
    HEIGHTS,
    NIT,
    OXY,
    OXYGEN,
    OZO,
    OZONE,
    S3,
    WAT,
    Z,
    above,
    atom,
    bent,
    depth,
    floor,
    hydroxyl,
    np,
    pair,
    shadow,
    uv,
    water,
)
from _p9_mea import BACK, BAD, DONE, FILL, FULL, INK, MARK, PALE, STAR, Plot, card, figure, grid, hue, lines, math, page, photon, star, sun, tint, wavy, way, words

COLOURS = "real"                         # the sky, and the colours of light; dark blue to rose stands for ultraviolet light

W = 13.46
SOIL, LEAF = "#8A6A3B", "#15803D"


def box(c, x0, y0, x1, y1, fill=None, color=None, layer=FILL, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, layer=layer, **kw)


def sky(c, x0, y0, x1, y1, steps=40, dark=0.62):
    """The sky from pale at the ground to a darker blue far up."""
    for k in range(steps):
        a, b = y0 + (y1 - y0) * k / steps, y0 + (y1 - y0) * (k + 1) / steps
        box(c, x0, a, x1, b, fill=tint("#1E3A6F", 0.97 - (0.97 - dark) * (k / (steps - 1)) ** 1.2), layer=BACK)


def plant(c, x, y, s=1.0):
    """A small plant on the ground at (x, y)."""
    c.segment((x, y), (x, y + 0.55 * s), color=LEAF, width=1.6)
    for side, h in ((-1, 0.25), (1, 0.38), (-1, 0.5)):
        t = np.linspace(0, 1, 13)
        u = x + side * 0.42 * s * t
        up, low = y + s * (h + 0.16 * t + 0.13 * np.sin(math.pi * t)), y + s * (h + 0.16 * t - 0.07 * np.sin(math.pi * t))
        c.polygon(list(zip(u, up, strict=True)) + list(zip(u[::-1], low[::-1], strict=True)), fill=tint(LEAF, 0.35), color=LEAF, width=0.7)


def strip(c, x, w, y_of, nm, color, ozone=1.0, top=100):
    """One colour of the beam: a band whose width is the share that is left at each height."""
    d = depth(nm, ozone)
    k = np.exp(-d)
    pts = [(z, s) for z, s in zip(HEIGHTS, k, strict=True) if s > 0.012] + [(top, 1.0)]
    left = [(x - w * s / 2, y_of(z)) for z, s in pts]
    right = [(x + w * s / 2, y_of(z)) for z, s in pts]
    c.polygon(left + right[::-1], fill=color, color=None, layer=FILL)


@figure("p9-12-opening-a-fall-of-100-kilometres", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A beam of light falls from 100 kilometres through a blue sky onto a field with plants. It has bands for 250, 280, 200, 300 and 330 nanometres and for visible light. The first four get thin and end at 45, 41, 30 and 27 kilometres. The last two reach the field.")
def opening(c):
    """P9, Chapter 12, fig:chp-opening."""
    page(c, FULL, 3.6)
    y0, y1 = 0.95, 8.3
    y = lambda z: y0 + (y1 - y0) * z / 100
    sky(c, 1.0, y0, 13.2, y1)
    box(c, 1.0, 0.3, 13.2, y0, fill=tint(SOIL, 0.55), layer=BACK)
    for z in range(0, 101, 20):
        c.segment((0.92, y(z)), (1.0, y(z)), color=INK, width=0.7)
        words(c, 0.85, y(z), str(z), pos="left", size="footnotesize")
    words(c, 0.1, 8.9, "height, km", pos="right")
    for k, nm in enumerate((250, 280, 200, 300, 330)):
        x = 3.0 + 0.62 * k
        strip(c, x, 0.56, y, nm, uv(nm))
        words(c, x, 8.55, str(nm), size="footnotesize")
        z = floor(nm)
        if z:
            c.segment((x + 0.33, y(z)), (8.75, y(z)), color=INK, width=0.6, dash="dotted", layer=MARK)
    for k, nm in enumerate(range(410, 700, 20)):
        a = 6.0 + 0.12 * k
        box(c, a, y0, a + 0.125, y1, fill=tint(hue(nm), 0.25))
    words(c, 6.9, 8.55, "visible light", size="footnotesize")
    words(c, 2.45, 8.55, "nm", size="footnotesize")
    for text, z in (("250 nm stays here", 46.5), ("280 nm", 40.3), ("200 nm", 31.4), ("300 nm", 25.6)):
        words(c, 8.9, y(z), text, pos="right")
    words(c, 8.9, y(15), "330 nm and the visible", pos="right")
    words(c, 8.9, y(15) - 0.45, "light reach the field", pos="right")
    for x in (1.7, 2.35, 4.2, 4.9, 9.3, 10.2, 11.1, 12.1, 12.8):
        plant(c, x, 0.85, 0.75)


@figure("p9-12-three-views-ozone-in-light", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three panels. Left, a landscape with a pale violet layer high above it. In the middle, a photon as a straight arrow hits a bent molecule of three oxygen atoms, and below it a molecule of two atoms and a single atom fly apart. Right, a curve of the light of 300 nanometres that is left against the height from 0 to 60 kilometres.")
def three_views(c):
    """P9, Chapter 12, fig:chp-three-views."""
    page(c, FULL, 2.6)
    # what one could see
    for k in range(49):
        a = 1.0 + 0.1 * k
        g = 0.4 * math.exp(-((a - 3.45) / 0.65) ** 2 / 2)
        air = (0xEE, 0xF3, 0xFA)
        box(c, 0.2, a, 4.2, a + 0.1, fill="#" + "".join(f"{round(u + g * (int(OZO[i:i + 2], 16) - u)):02X}" for u, i in zip(air, (1, 3, 5), strict=True)), layer=BACK)
    x = np.linspace(0.2, 4.2, 60)
    c.polygon([(0.2, 1.0), *zip(x, 1.45 + 0.18 * np.sin(1.9 * x) + 0.1 * np.sin(4.1 * x), strict=True), (4.2, 1.0)], fill=tint(LEAF, 0.55), color=None, layer=FILL)
    words(c, 2.2, 3.5, "ozone, drawn violet.")
    words(c, 2.2, 3.05, "No eye sees it.")
    words(c, 2.2, 0.55, "a layer")
    # the molecule
    c.arrow((5.1, 5.7), (6.35, 4.95), color=uv(300), width=2.2)
    words(c, 5.35, 5.0, "photon", pos="center", color=INK)
    bent(c, 6.8, 4.65, 0.3)
    words(c, 7.6, 4.75, "O$_3$", pos="right")
    way(c, (6.8, 3.95), (6.8, 3.25), color=GREY)
    pair(c, 5.9, 2.35, 0.3, "O$_2$", turn=0.5)
    atom(c, 7.8, 2.45, 0.3, "O")
    c.arrow((5.45, 2.2), (4.75, 1.95), color=GREY, width=1.1)
    c.arrow((8.2, 2.3), (8.8, 2.05), color=GREY, width=1.1)
    words(c, 6.8, 0.55, "a molecule breaks")
    # the light
    f = Plot(c, (10.0, 1.75, 13.1, 5.35), (0, 1), (0, 60))
    f.axes(xticks=(0, 0.5, 1), yticks=(0, 20, 40, 60), ylabel="height, km")
    k = HEIGHTS <= 60
    f.points(np.exp(-depth(300))[k], HEIGHTS[k], color=uv(300), width=2.2)
    f.text(0.33, 47, "300 nm", color=uv(300))
    words(c, 11.5, 0.55, "share of the light left")


@figure("p9-12-four-floors", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Four vertical arrows come down from the top. The one of 250 nanometres ends at 45 kilometres, where ozone takes it. The one of 200 ends at 30 kilometres, where oxygen and ozone take it. The one of 305 ends at 21 kilometres, where ozone takes it. The one of 330 reaches the ground, and hardly anybody takes it.")
def four_floors(c):
    """P9, Chapter 12, fig:chp-four-floors."""
    page(c, FULL, 3.3)
    y = lambda z: 0.9 + 6.2 * z / 60
    for a, b, k in ((0, 21, 0.95), (21, 30, 0.9), (30, 45, 0.84), (45, 60, 0.78)):
        box(c, 1.0, y(a), 13.2, y(b), fill=tint("#1E3A6F", k), layer=BACK)
    box(c, 1.0, 0.4, 13.2, 0.9, fill=tint(SOIL, 0.55), layer=BACK)
    for z in range(0, 61, 10):
        words(c, 0.85, y(z), str(z), pos="left", size="footnotesize")
        c.segment((0.92, y(z)), (1.0, y(z)), color=INK, width=0.7)
    words(c, 0.1, 7.95, "height, km", pos="right")
    rows = ((250, 2.0, 45), (200, 3.3, 30), (305, 4.6, 21), (330, 5.9, 0))
    for nm, x, z in rows:
        c.arrow((x, y(60)), (x, y(z) + 0.02), color=uv(nm), width=3.4)
        words(c, x, 7.5, f"{nm} nm", color=uv(nm))
        if z:
            c.segment((x + 0.25, y(z)), (13.2, y(z)), color=GREY, width=0.8, dash="dashed")
    for z, who, more in ((51.6, ("ozone",), "45 km"), (36.8, ("oxygen", "ozone"), "30 km"), (25.0, ("ozone",), "21 km")):
        x = 7.6
        for w in who:
            if w == "ozone":
                bent(c, x, y(z), 0.21)
            else:
                pair(c, x, y(z), 0.21)
            x += 1.25
        words(c, 10.1, y(z), " and ".join(who), pos="right")
        words(c, 13.1, y(int(more[:2])) + 0.25, more, pos="left", color=GREY)
    words(c, 7.1, y(10.5), "hardly anybody", pos="right")
    words(c, 7.1, y(10.5) - 0.45, "takes 330 nm", pos="right")
    words(c, 13.1, y(10.5) - 0.45, "the ground", pos="left", color=GREY)


@figure("p9-12-slant-way", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A flat layer of ozone. One ray comes straight down through it, one at 60 degrees from straight above, and its way in the layer is twice as long. A table shows what is left. Straight above: 0.16 at 305 nanometres, 0.63 at 315 and 0.94 at 330. At 60 degrees: 0.03, 0.39 and 0.89.")
def slant(c):
    """P9, Chapter 12, fig:chp-slant-way. The moving form is interactive/slant-way."""
    page(c, FULL, 2.9)
    low, high = 2.6, 4.2
    box(c, 0.2, low, 8.4, high, fill=tint(OZO, 0.8), layer=BACK)
    box(c, 0.2, 0.7, 8.4, 1.1, fill=tint(SOIL, 0.55), layer=BACK)
    p = (1.6, 1.1)
    t = math.tan(math.radians(60))
    q = lambda h: (p[0] + (h - 1.1) * t, h)
    sun(c, 1.6, 6.7, 0.28)
    c.arrow((1.6, 6.15), p, color=STAR, width=1.8)
    c.segment((1.6, low), (1.6, high), color=OZO, width=4.2)
    end = q(4.95)
    c.arrow(end, (p[0] + 0.02, p[1]), color=STAR, width=1.8)
    sun(c, q(4.95)[0] + 0.45, 5.22, 0.28)
    c.segment(q(low), q(high), color=OZO, width=4.2)
    a = np.linspace(math.radians(90), math.radians(30), 20)
    c.path([(p[0] + 1.05 * math.cos(v), p[1] + 1.05 * math.sin(v)) for v in a], color=INK, width=0.8)
    words(c, 2.35, 2.32, "60°")
    words(c, 1.35, 3.4, "1", pos="left", color=OZO)
    words(c, 5.35, 2.95, "2", color=OZO)
    words(c, 7.65, 3.85, "ozone", color=OZO)
    column = above(0)
    for x, s in ((9.5, "\\textbf{nm}"), (11.0, "\\textbf{above}"), (12.75, "\\textbf{60°}")):
        words(c, x, 5.4, s, pos="right" if x < 10 else "center")
    words(c, 9.5, 6.2, "share that is left, Sun at", pos="right")
    for k, nm in enumerate((305, 315, 330)):
        y = 4.6 - 0.75 * k
        c.segment((9.4, y + 0.4), (13.2, y + 0.4), color=PALE, width=0.8)
        words(c, 9.5, y, str(nm), pos="right", color=uv(nm))
        s = shadow(nm, S3) * column
        words(c, 11.0, y, f"{math.exp(-s):.2f}")
        words(c, 12.75, y, f"{math.exp(-2 * s):.2f}")


@figure("p9-12-two-ways-to-break-ozone", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="An energy map with a scale from 0 to 400 kilojoules per mole. Ozone lies at 0. A straight arrow of 600 nanometres goes up to 199, and from there a wavy arrow goes down to the step at 107 with a plain atom and plain O2. A straight arrow of 300 nanometres goes up to 399, just above the step at 390 with an excited atom and excited O2.")
def two_ways(c):
    """P9, Chapter 12, fig:chp-two-ways."""
    page(c, FULL, 3.4)
    y = lambda e: 0.95 + 6.3 * e / 400
    c.segment((1.3, y(0)), (1.3, y(415)), color=INK, width=0.8)
    for e in range(0, 401, 100):
        c.segment((1.21, y(e)), (1.3, y(e)), color=INK, width=0.7)
        words(c, 1.12, y(e), str(e), pos="left", size="footnotesize")
    words(c, 0.1, 8.0, "energy, kJ/mol", pos="right")
    c.segment((1.9, y(0)), (12.9, y(0)), color=INK, width=2.0)
    bent(c, 2.5, y(0) + 0.62, 0.23)
    words(c, 3.1, y(0) + 0.6, "O$_3$", pos="right")
    c.segment((5.3, y(107)), (8.4, y(107)), color=INK, width=2.0)
    words(c, 6.85, y(107) - 0.33, "O and O$_2$, both plain")
    atom(c, 6.1, y(107) + 0.45, 0.22)
    pair(c, 7.3, y(107) + 0.45, 0.22)
    photon(c, (4.6, y(0)), (4.6, y(199.4)), 600, 2.6)
    words(c, 4.4, y(130), "600 nm", pos="left", color=hue(600))
    wavy(c, (5.0, y(196)), (5.0, y(110)), amp=0.08)
    words(c, 5.3, y(176), "the rest is warmth", pos="right", color=GREY)
    c.segment((9.9, y(390)), (12.9, y(390)), color=INK, width=2.0)
    words(c, 11.4, y(390) - 0.35, "O* and O$_2$*, both excited")
    atom(c, 10.7, y(390) + 0.45, 0.22, excited=True)
    pair(c, 11.9, y(390) + 0.45, 0.22)
    star(c, 12.45, y(390) + 0.55, 0.14)
    c.arrow((9.3, y(0)), (9.3, y(398.8)), color=uv(300), width=2.6)
    words(c, 9.1, y(250), "300 nm", pos="left", color=uv(300))
    c.segment((8.4, y(107)), (12.9, y(107)), color=GREY, width=0.7, dash="dotted")
    words(c, 12.98, y(107), "107", pos="right", size="footnotesize")
    words(c, 12.98, y(390), "390", pos="right", size="footnotesize")


def stream(c, p, q, w, color, w2=None):
    """A stream of the width w from p to q that starts and ends level. p and q are the middles of its ends."""
    t = np.linspace(0, 1, 40)
    s = 3 * t**2 - 2 * t**3
    x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * s
    k = np.full_like(t, w)
    c.polygon(list(zip(x, y + k / 2, strict=True)) + list(zip(x[::-1], (y - k / 2)[::-1], strict=True)), fill=tint(color, 0.55), color=color, width=0.8, layer=FILL)


@figure("p9-12-atom-with-a-choice", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A broad stream of a hundred excited atoms splits into three. 63 go to nitrogen and end as plain atoms, 26 go to oxygen and end as plain atoms, and 11 go to water and give 22 hydroxyl radicals.")
def choice(c):
    """P9, Chapter 12, fig:chp-atom-choice."""
    page(c, FULL, 2.6)
    u = 3.0 / 100
    box(c, 0.6, 1.5, 3.4, 4.5, fill=tint(STAR, 0.55), color=STAR, width=0.8)
    atom(c, 2.0, 3.45, 0.3, excited=True)
    words(c, 2.0, 2.75, "100 atoms O*")
    y = 4.5
    for n, end, color, name, what in ((63, 5.0, NIT, "63 meet N$_2$", ("plain atoms,", "warmer air")), (26, 2.75, OXY, "26 meet O$_2$", ("plain atoms",)), (11, 1.0, WAT, "11 meet H$_2$O", ("22 radicals OH",))):
        w = n * u
        stream(c, (3.4, y - w / 2), (7.4, end), w, color)
        y -= w
        words(c, 7.65, end, name, pos="right", color=color)
        for k, s in enumerate(what):
            words(c, 10.5, end + 0.23 * (len(what) - 1) - 0.46 * k, s, pos="right")


@figure("p9-12-radical-that-cleans", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Five squares with a hundred places each. 100 photons are taken by ozone, 94 excited atoms come out, 10 of them meet water, 20 radicals OH are made, and of these 13 go to carbon monoxide and 7 to methane.")
def cleans(c):
    """P9, Chapter 12, fig:chp-cleans."""
    page(c, FULL, 2.1)
    parts = ((100, uv(305), ("photons that", "ozone takes")), (94, STAR, ("excited", "atoms")), (10, WAT, ("atoms that", "meet water")), (20, DONE, ("radicals OH", "are made")), (20, DONE, ("13 go to CO,", "7 to CH$_4$")))
    for k, (n, color, what) in enumerate(parts):
        x0 = 0.35 + 2.68 * k
        for j in range(100):
            x, y = x0 + 0.1 + 0.2 * (j % 10), 3.65 - 0.2 * (j // 10)
            full = j < n
            shade = color
            if k == 4 and 13 <= j < 20:
                shade = "#0E7490"
            c.circle((x, y), 0.075, color=shade if full else PALE, fill=shade if full else "white", width=0.5, layer=FILL)
        words(c, x0 + 1.0, 4.3, f"\\textbf{{{n}}}" if k < 4 else "\\textbf{13 + 7}", color=color)
        for i, s in enumerate(what):
            words(c, x0 + 1.0, 1.1 - 0.46 * i, s)
        if k < 4:
            way(c, (x0 + 2.13, 2.75), (x0 + 2.6, 2.75), color=GREY, width=1.2)
            words(c, x0 + 2.35, 4.85, str(k + 1), color=GREY)


@figure("p9-12-check-follow-the-atom", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Five panels, each with one excited oxygen atom. Atom 1 flies to a nitrogen molecule, atom 2 to a water molecule, atom 3 to an oxygen molecule, atom 4 to a nitrogen molecule. Atom 5 is in a dark sky far up with nobody near. Around the first four stand five molecules of the crowd, four of nitrogen and one of oxygen.")
def follow(c):
    """P9, Chapter 12, fig:chp-check-follow."""
    page(c, FULL, 2.4)
    for k, who in enumerate(("N$_2$", "H$_2$O", "O$_2$", "N$_2$", "")):
        x0 = 0.2 + 2.65 * k
        card(c, x0, 2.3, x0 + 2.45, 5.8, fill=tint("#1E3A6F", 0.95 if k < 4 else 0.55), color=GREY)
        words(c, x0 + 0.35, 5.45, "\\textbf{" + str(k + 1) + "}")
        atom(c, x0 + 0.65, 4.75, 0.25, excited=True)
        if k < 4:
            c.arrow((x0 + 0.95, 4.5), (x0 + 1.4, 4.05), color=INK, width=1.2)
            x, y = x0 + 1.65, 3.6
            if k == 1:
                water(c, x, y, 0.25, who)
            else:
                pair(c, x, y, 0.25, who, color=NIT if k != 2 else OXYGEN, turn=0.4)
        else:
            words(c, x0 + 1.25, 3.7, "far up,")
            words(c, x0 + 1.25, 3.25, "nobody near")
    words(c, 0.2, 1.3, "the crowd around 1 to 4", pos="right")
    for j in range(5):
        pair(c, 5.6 + 1.3 * j, 1.3, 0.22, color=OXYGEN if j == 3 else NIT)
        words(c, 5.6 + 1.3 * j, 0.7, "O$_2$" if j == 3 else "N$_2$")


def bow(c, p, q, rise, color=INK, width=1.6):
    """A bent arrow from p to q over the height rise."""
    t = np.linspace(0, 1, 40)
    x = p[0] + (q[0] - p[0]) * t
    y = p[1] + (q[1] - p[1]) * t + rise * 4 * t * (1 - t)
    c.path(list(zip(x[:-4], y[:-4], strict=True)), color=color, width=width)
    c.arrow((x[-6], y[-6]), q, color=color, width=width)


@figure("p9-12-quick-family", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A frame with O and O3 and two bent arrows between them. From O3 to O: light, after 23 minutes. From O to O3: O2, after 0.03 seconds. From the left a hard photon breaks O2 and brings two new members. On the right two members are lost. All ozone is made anew after 2.4 days of full sun.")
def family(c):
    """P9, Chapter 12, fig:chp-quick-family."""
    page(c, FULL, 2.9)
    card(c, 4.0, 1.3, 9.6, 6.2, fill=tint(STAR, 0.93), color=STAR, width=1.3)
    words(c, 6.8, 6.65, "the family at 30 km", color=STAR)
    atom(c, 5.0, 3.75, 0.36)
    words(c, 5.0, 3.05, "O")
    bent(c, 8.45, 3.7, 0.33)
    words(c, 8.45, 2.85, "O$_3$")
    bow(c, (8.1, 4.4), (5.2, 4.4), 0.75, color=uv(300))
    bow(c, (5.2, 2.7), (8.05, 2.6), -0.6, color=INK)
    words(c, 6.75, 5.6, "light, after 23 min", color=uv(300))
    words(c, 6.75, 1.62, "O$_2$, after 0.03 s")
    words(c, 6.75, 3.95, "fast", color=GREY)
    c.arrow((0.5, 5.6), (1.35, 4.35), color=uv(200), width=2.2)
    words(c, 1.35, 5.45, "below 242 nm", pos="right")
    pair(c, 1.75, 3.9, 0.3)
    words(c, 1.75, 3.2, "O$_2$")
    way(c, (2.45, 3.9), (3.9, 3.9), color=GREY, width=1.8)
    words(c, 3.1, 4.25, "2 new", color=INK)
    words(c, 1.9, 2.3, "slow", color=GREY)
    way(c, (9.7, 3.9), (11.0, 3.9), color=GREY, width=1.8)
    words(c, 10.3, 4.25, "2 lost")
    pair(c, 11.75, 4.05, 0.28)
    pair(c, 12.75, 3.75, 0.28)
    words(c, 12.25, 3.05, "2 O$_2$")
    words(c, 11.75, 2.3, "slow", color=GREY)
    words(c, 6.8, 0.65, "All ozone is made anew after 2.4 days of full sun.")


@figure("p9-12-catalyst-in-the-round", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="At the top NO takes an oxygen atom from O3, and NO2 is made. Two arrows lead on. Left, NO2 meets an atom O and gives NO and O2, and two members are gone. Right, a violet photon breaks NO2 into NO and O, and nothing is lost. Below, four bars for the rounds that end ozone: 89 percent at 50 kilometres, 58 at 40, 7 at 30 and 0.35 at 20.")
def catalyst(c):
    """P9, Chapter 12, fig:chp-catalyst."""
    page(c, FULL, 3.6)
    card(c, 4.1, 7.6, 9.4, 8.9, fill=tint(GREY, 0.9))
    words(c, 6.75, 8.25, "NO + O$_3$ gives NO$_2$ + O$_2$")
    way(c, (5.2, 7.5), (3.6, 6.8), color=BAD, width=1.8)
    way(c, (8.3, 7.5), (9.9, 6.8), color=DONE, width=1.8)
    card(c, 0.3, 4.45, 6.4, 6.7, fill=tint(BAD, 0.93), color=BAD)
    atom(c, 0.95, 6.0, 0.25)
    words(c, 1.45, 6.0, "an atom O comes", pos="right")
    words(c, 0.6, 5.4, "NO$_2$ + O gives NO + O$_2$", pos="right")
    words(c, 0.6, 4.85, "two of the family are gone", pos="right", color=BAD)
    card(c, 7.1, 4.45, 13.2, 6.7, fill=tint(DONE, 0.93), color=DONE)
    photon(c, (7.35, 6.25), (8.2, 5.8), 400, 2.2)
    words(c, 8.4, 6.0, "a violet photon comes", pos="right")
    words(c, 7.4, 5.4, "NO$_2$ gives NO + O", pos="right")
    words(c, 7.4, 4.85, "nothing is lost", pos="right", color=DONE)
    words(c, 0.3, 3.75, "Of a hundred rounds, so many end ozone", pos="right")
    for k, (z, s) in enumerate(((50, 89), (40, 58), (30, 7), (20, 0.35))):
        y = 3.0 - 0.75 * k
        words(c, 1.9, y, f"{z} km", pos="left")
        box(c, 2.2, y - 0.28, 2.2 + 0.095 * s, y + 0.28, fill=tint(BAD, 0.5), color=BAD, width=0.8)
        box(c, 2.2 + 0.095 * s, y - 0.28, 11.7, y + 0.28, fill=tint(DONE, 0.8), color=DONE, width=0.8)
        words(c, 11.95, y, f"{s:g}", pos="right", color=BAD)


@figure("p9-12-check-first-photon", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A table of four events with their price in kilojoules per mole: O2 breaks into two atoms 498, O3 gives an excited atom and excited O2 390, NO2 gives NO and O 306, O3 breaks into plain pieces 107. Below stand four photons with 200, 300, 380 and 600 nanometres.")
def first(c):
    """P9, Chapter 12, fig:chp-check-first."""
    page(c, FULL, 2.7)
    grid(c, (0.4, 8.6), 6.35, ("event", "price, kJ/mol"), (("O$_2$ breaks into two atoms", "498"), ("O$_3$ gives an excited atom and excited O$_2$", "390"), ("NO$_2$ gives NO and an atom", "306"), ("O$_3$ breaks into plain pieces", "107")), 0.75, first=0.8)
    for k, nm in enumerate((200, 300, 380, 600)):
        x = 0.6 + 3.2 * k
        ink = hue(nm) if nm > 340 else uv(nm)
        c.arrow((x, 1.6), (x + 1.5, 1.6), color=ink, width=2.6)
        words(c, x + 0.7, 1.0, f"{nm} nm", color=ink)


def cross(c, x0, y0, x1, y1):
    c.segment((x0, y0), (x1, y1), color=BAD, width=3.0, layer=MARK)
    c.segment((x0, y1), (x1, y0), color=BAD, width=3.0, layer=MARK)


@figure("p9-12-error-a-wall-with-a-hole", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, crossed out in red: a brick wall in the air throws arrows back, and through a gap one arrow gets to the ground. Right: four colours for a normal day and for thin ozone of 100 Dobson units. 250 nanometres ends at 45 and at 40 kilometres, 280 at 41 and at 34, 300 at 27 and at 3, and 330 reaches the ground both times.")
def wall(c):
    """P9, Chapter 12, fig:chp-error-wall. Thin ozone is 100 Dobson units with the same profile."""
    page(c, FULL, 3.0)
    box(c, 0.2, 0.6, 5.4, 1.0, fill=tint(SOIL, 0.55), layer=BACK)
    for x0, x1 in ((0.2, 2.3), (3.3, 5.4)):
        box(c, x0, 3.3, x1, 4.1, fill=tint(BAD, 0.7), color=INK, width=0.8)
        c.segment((x0, 3.7), (x1, 3.7), color=INK, width=0.6, layer=MARK)
        for k in range(1, 4):
            c.segment((x0 + 0.52 * k, 3.7), (x0 + 0.52 * k, 4.1), color=INK, width=0.6, layer=MARK)
            c.segment((x0 + 0.52 * k - 0.26, 3.3), (x0 + 0.52 * k - 0.26, 3.7), color=INK, width=0.6, layer=MARK)
    for x in (0.7, 3.8):
        c.arrow((x, 6.1), (x + 0.45, 4.15), color=uv(280), width=1.8)
        c.arrow((x + 0.5, 4.15), (x + 1.0, 6.1), color=uv(280), width=1.8)
    c.arrow((2.8, 6.1), (2.8, 1.05), color=uv(280), width=1.8)
    cross(c, 0.5, 1.4, 5.1, 6.0)
    words(c, 2.8, 6.75, "a wall with a gap", color=BAD)
    share = 100 * 2.687e16 / above(0)
    y = lambda z: 1.0 + 5.1 * z / 60
    for title, x0, ozone in (("normal ozone", 7.1, 1.0), ("thin ozone", 10.6, share)):
        box(c, x0, 0.6, x0 + 2.6, 1.0, fill=tint(SOIL, 0.55), layer=BACK)
        for k in range(20):
            a = 60 * k / 20
            g = ozone * float(np.interp(a + 1.5, Z, OZONE, right=0)) / OZONE.max()
            box(c, x0, y(a), x0 + 2.6, y(a + 3), fill=tint(OZO, 1 - 0.4 * g), layer=BACK)
        for k, nm in enumerate((250, 280, 300, 330)):
            z = floor(nm, ozone)
            x = x0 + 0.38 + 0.62 * k
            c.arrow((x, 6.1), (x, y(z) if z else 1.02), color=uv(nm), width=2.4)
            words(c, x, 6.35, str(nm), size="footnotesize", color=uv(nm))
        words(c, x0 + 1.3, 6.85, title)
    for z in (0, 20, 40, 60):
        words(c, 6.95, y(z), str(z), pos="left", size="footnotesize")
    words(c, 6.95, 6.6, "km", pos="left", size="footnotesize")


@figure("p9-12-problem-three-strips", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table of three strips of light. Photons at 40 kilometres: A 2 times ten to the 13, B 5 times ten to the 13, C 5 times ten to the 13. At the ground: A 0, B ten to the 12, C 5 times ten to the 13. Shadow: A ten to the minus 18, B ten to the minus 19, C ten to the minus 20 square centimetres. Yield: A 1, B 0.5, C 0.1.")
def three_strips(c):
    """P9, Chapter 12, fig:chp-problem-strips. Invented."""
    page(c, FULL, 2.1)
    rows = (("A", "2 $\\times$ 10$^{13}$", "0", "10$^{-18}$", "1"), ("B", "5 $\\times$ 10$^{13}$", "10$^{12}$", "10$^{-19}$", "0.5"), ("C", "5 $\\times$ 10$^{13}$", "5 $\\times$ 10$^{13}$", "10$^{-20}$", "0.1"))
    words(c, 2.4, 4.85, "photons for each cm$^2$ and second", pos="right", color=GREY)
    words(c, 9.0, 4.85, "for one molecule of gas", pos="right", color=GREY)
    grid(c, (0.4, 2.4, 5.4, 9.0, 11.8), 4.25, ("strip", "at 40 km", "at the ground", "shadow, cm$^2$", "yield"), rows, 0.85, first=0.85)
    for k, nm in enumerate((290, 305, 330)):
        box(c, 0.95, 3.15 - 0.85 * k, 1.75, 3.65 - 0.85 * k, fill=uv(nm))
    words(c, 13.2, 0.45, "invented", pos="left", color=GREY)


@figure("p9-12-summary-each-colour-its-floor", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Heights from 0 to 50 kilometres with five colours that end on their floors, and a reaction beside each: 250 nanometres at 45 kilometres, ozone breaks and warms the air. 200 at 30 kilometres, oxygen breaks and new ozone begins. 300 at 27 kilometres and in part at the ground, ozone gives an excited atom. 330 and 380 at the ground, nitrogen dioxide breaks.")
def summary(c):
    """P9, Chapter 12, fig:chp-summary."""
    page(c, FULL, 3.6)
    y = lambda z: 1.05 + 6.6 * z / 55
    sky(c, 1.0, y(0), 13.2, y(55), dark=0.72)
    box(c, 1.0, 0.45, 13.2, y(0), fill=tint(SOIL, 0.55), layer=BACK)
    for z in range(0, 51, 10):
        words(c, 0.85, y(z), str(z), pos="left", size="footnotesize")
        c.segment((0.92, y(z)), (1.0, y(z)), color=INK, width=0.7)
    words(c, 0.1, 8.55, "height, km", pos="right")
    d = {nm: np.exp(-depth(nm)) for nm in (250, 200, 300, 330)}
    for nm, x in ((250, 1.9), (200, 2.9), (300, 3.9), (330, 4.9)):
        k = [(z, s) for z, s in zip(HEIGHTS, d[nm], strict=True) if s > 0.012 and z <= 55]
        c.polygon([(x - 0.35 * s, y(z)) for z, s in k] + [(x + 0.35 * s, y(z)) for z, s in k[::-1]], fill=uv(nm), color=None, layer=FILL)
        words(c, x, 8.05, str(nm), color=uv(nm))
    box(c, 5.55, y(0), 6.25, y(55), fill=hue(385))
    words(c, 5.9, 8.05, "380", color=hue(385))
    words(c, 6.6, 8.05, "nm", pos="right")
    for z, a, b in ((47, "O$_3$ breaks,", "and the air gets warmer"), (33, "O$_2$ breaks, and with it", "new ozone begins"), (17, "O$_3$ gives an excited atom,", "and it makes radicals with water"), (5, "NO$_2$ breaks, and ozone", "is made in the street")):
        words(c, 6.75, y(z) + 0.23, a, pos="right")
        words(c, 6.75, y(z) - 0.23, b, pos="right")
