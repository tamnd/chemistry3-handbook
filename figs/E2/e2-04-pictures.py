"""E2, Chapter 4: the pictures that tell. The hut, three millimetres, the slips of the lab, the story of the treaty, the wrong idea and the summary."""

from _e2_04 import (
    AIR,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    HELPER,
    INK,
    LIFE,
    LIGHT,
    SOIL,
    STUFF,
    WATER,
    ball,
    card,
    figure,
    ground,
    half_ring,
    house,
    math,
    mix,
    np,
    page,
    person,
    photon,
    room,
    sun,
    tint,
    words,
)

COLOURS = "real"
SNOW = "#F1F5F9"


@figure("e2-04-opening-hut", size=(FULL, 3.1), kind="story",
        alt="A plain of ice under a pale sky with a low sun. A small hut stands on it, and beside it an instrument on three legs that looks up. A person stands next to it. At the right lies an open notebook with a line for each October: 1960 with 300, 1970 with 290, 1975 with 280, 1980 with 230, and 1984 with 190.")
def hut(c):
    page(c, FULL, 3.1)
    room(c, 0.05, 0.05, 13.41, 7.8, "#DCE9F5", None)
    t = np.linspace(0.05, 13.41, 80)
    c.polygon([(0.05, 0.05), (13.41, 0.05)] + [(x, 2.0 + 0.14 * math.sin(0.8 * x) + 0.05 * math.sin(2.3 * x)) for x in t[::-1]], fill=SNOW, color="#94A3B8", width=0.9)
    sun(c, 0.85, 3.9, 0.34)
    y = 1.75
    c.polygon([(1.9, y), (4.7, y), (4.7, y + 1.35), (1.9, y + 1.35)], fill="#A16207", color=INK, width=1.2)
    c.polygon([(1.7, y + 1.35), (4.9, y + 1.35), (4.5, y + 2.05), (2.1, y + 2.05)], fill="#E2E8F0", color=INK, width=1.2)
    c.polygon([(2.3, y), (2.9, y), (2.9, y + 1.0), (2.3, y + 1.0)], fill="#713F12", color=INK, width=0.9)
    c.polygon([(3.5, y + 0.5), (4.2, y + 0.5), (4.2, y + 1.0), (3.5, y + 1.0)], fill="#FDE68A", color=INK, width=0.9)
    x, y = 6.2, 1.7
    for d in (-0.45, 0.0, 0.45):
        c.segment((x, y + 1.0), (x + d, y - 0.06 * (d == 0)), color=INK, width=1.4)
    c.polygon([(x - 0.55, y + 1.0), (x + 0.55, y + 1.0), (x + 0.55, y + 1.4), (x - 0.55, y + 1.4)], fill="#CBD5E1", color=INK, width=1.1)
    c.polygon([(x - 0.12, y + 1.4), (x + 0.12, y + 1.4), (x + 0.12, y + 1.85), (x - 0.12, y + 1.85)], fill="#64748B", color=INK, width=0.9)
    for d in (-0.13, 0.13):
        photon(c, (x + d - 0.5, y + 5.2), (x + d, y + 2.0), color=LIGHT if d < 0 else "#A78BFA", width=1.2, waves=7, high=0.07)
    person(c, 7.45, 1.6, 0.95)
    # the notebook
    c.polygon([(8.6, 0.9), (13.0, 0.9), (13.0, 7.2), (8.6, 7.2)], fill="#FFFBEB", color=INK, width=1.2)
    for k in range(9):
        c.circle((8.62, 1.35 + 0.68 * k), 0.09, fill="white", color=INK, width=0.8)
    words(c, 10.95, 6.65, r"\textbf{October}")
    for k, (year, n) in enumerate(((1960, 300), (1970, 290), (1975, 280), (1980, 230), (1984, 190))):
        v = 5.75 - 0.95 * k
        c.segment((9.0, v - 0.38), (12.7, v - 0.38), color="#BFDBFE", width=0.7)
        words(c, 9.4, v, f"{year}", GREY, pos="right")
        words(c, 12.2, v, rf"\textbf{{{n}}}" if k > 2 else f"{n}", STUFF if k > 2 else INK, pos="left")


@figure("e2-04-three-millimetres", size=(FULL, 2.1), kind="drawing",
        alt="Three slabs on one ground, enlarged to the same scale. The first is 3.0 millimetres high: a mean column of ozone. The second is two coins on top of each other, 1.5 millimetres each. The third is 0.92 millimetres high: the hole of 1994.")
def three(c):
    page(c, FULL, 2.1)
    k, y = 0.95, 1.35                                     # centimetres for one millimetre
    ground(c, 0.3, 13.16, y)
    for x, high, fill, colour in ((0.9, 3.0, "#A7C7EE", WATER), (9.5, 0.92, "#A7C7EE", WATER)):
        c.polygon([(x, y), (x + 3.0, y), (x + 3.0, y + k * high), (x, y + k * high)], fill=fill, color=colour, width=1.2, layer=FILL)
        c.arrow((x - 0.25, y), (x - 0.25, y + k * high), color=INK, width=0.9, both=True)
    words(c, 2.4, y + 1.42, "3.0 mm")
    words(c, 11.0, y + 0.43, "0.92 mm")
    for j in (0, 1):
        a = y + 1.5 * k * j
        zig = [(8.2 + 0.12 * (-1) ** i, a + 1.5 * k * i / 6) for i in range(7)]
        c.polygon([(5.2, a), *zig, (5.2, a + 1.5 * k)], fill="#D9A441", color=INK, width=1.1, layer=FILL)
        for i in range(6):
            u = 5.45 + 0.42 * i
            c.segment((u, a + 0.25), (u, a + 1.5 * k - 0.25), color="#8A5A12", width=0.7)
    for x, a, b in ((2.4, "all the ozone overhead,", "300 DU"), (6.7, "the edge of two coins,", "1.5 mm each"), (11.0, "the hole of 1994,", "92 DU")):
        words(c, x, 0.72, a)
        words(c, x, 0.25, b, GREY)


def slip(c, x, y, said, colour, back=False, w=1.05, h=0.78):
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill=mix(colour, 0.82) if back else "white", color=colour, width=1.3, layer=FILL)
    words(c, x, y, said, colour)


@figure("e2-04-lab-slips", size=(FULL, 3.2), kind="drawing",
        alt="Left the three kinds of slips with front and back: twenty with O3 and O2, twenty with O and O2, one with Cl and ClO. Right one round in two steps. First step: the Cl slip lies at an O3 slip; both are turned over and show ClO and O2. Second step: the ClO slip lies at an O slip; both are turned over and show Cl and O2.")
def lab(c):
    page(c, FULL, 3.2)
    card(c, 0.1, 0.3, 5.0, 7.8)
    words(c, 1.0, 7.3, "how many", GREY, size=FINE)
    words(c, 2.45, 7.3, "front", GREY, size=FINE)
    words(c, 4.05, 7.3, "back", GREY, size=FINE)
    red, green = "#B91C1C", HELPER
    for y, n, a, b, colour in ((6.1, 20, "O$_3$", "O$_2$", red), (4.05, 20, "O", "O$_2$", red), (2.0, 1, "Cl", "ClO", green)):
        words(c, 1.0, y, rf"\textbf{{{n}}}")
        slip(c, 2.45, y, a, colour)
        slip(c, 4.05, y, b, colour, True)
        half_ring(c, 3.25, y + 0.05, 0.72, 140, 45, GREY, 1.1)
    for y0, name, left, right in ((4.2, "first step", (("Cl", green, False), ("O$_3$", red, False)), (("ClO", green, True), ("O$_2$", red, True))),
                                  (0.3, "second step", (("ClO", green, True), ("O", red, False)), (("Cl", green, False), ("O$_2$", red, True)))):
        card(c, 5.4, y0, 13.35, y0 + 3.6)
        words(c, 5.7, y0 + 3.1, rf"\textbf{{{name}}}", pos="right")
        for x, pair in ((7.0, left), (11.7, right)):
            for d, (said, colour, back) in zip((-0.56, 0.56), pair, strict=True):
                slip(c, x + d, y0 + 1.65, said, colour, back)
        c.arrow((8.75, y0 + 1.65), (9.95, y0 + 1.65), color=INK, width=1.6)
        words(c, 9.35, y0 + 2.05, "turn both", GREY, size=FINE)
        words(c, 7.0, y0 + 0.7, "lay together", GREY, size=FINE)
        words(c, 11.7, y0 + 0.7, "one ozone gone" if y0 > 1 else "the chlorine is free", GREY, size=FINE)


STATIONS = (("1957", ("Halley Bay:", "measuring begins"), "sky"), ("1974", ("two groups", "warn of chlorine"), "sky"), ("1985", ("a first treaty;", "the hole is seen"), "sky"),
            ("1987", ("Montreal: CFCs", "down to a half"), "law"), ("1990", ("London: CFCs", "down to nothing"), "law"), ("1992", ("Copenhagen:", "faster, more gases"), "law"),
            ("2010", ("CFC production", "ends everywhere"), "law"), ("2016", ("Kigali: the HFCs", "are on the list"), "law"), ("2018", ("CFC-11 falls", "too slowly"), "sky"),
            ("2022", ("assessment: the", "chlorine goes down"), "sky"))


@figure("e2-04-story-of-the-treaty", size=(FULL, 2.7), kind="story",
        alt="A road in two rows with ten stations. 1957 measuring begins at Halley Bay. 1974 two groups warn of chlorine. 1985 a first treaty, and the hole is seen. 1987 Montreal. 1990 London. 1992 Copenhagen. 2010 CFC production ends everywhere. 2016 Kigali. 2018 CFC-11 falls too slowly. 2022 the assessment: the chlorine goes down.")
def story(c):
    page(c, FULL, 2.7)
    xs = [1.4 + 2.67 * k for k in range(5)]
    c.path([(0.2, 5.3), (13.3, 5.3)], color=tint(GREY, 0.6), width=7)
    c.path([(0.2, 2.1), (13.3, 2.1)], color=tint(GREY, 0.6), width=7)
    c.arrow((13.0, 2.1), (13.42, 2.1), color=GREY, width=1.6)
    for k, (year, said, kind) in enumerate(STATIONS):
        x, y = xs[k % 5], 5.3 if k < 5 else 2.1
        colour = AIR if kind == "sky" else STUFF
        c.circle((x, y), 0.2, fill="white", color=colour, width=2.2)
        words(c, x, y + 0.62, rf"\textbf{{{year}}}", colour)
        for j, line in enumerate(said):
            words(c, x, y - 0.6 - 0.42 * j, line, size=FINE)
    for x, colour, said in ((3.3, AIR, "somebody measures or computes"), (9.0, STUFF, "the states decide")):
        c.circle((x - 0.3, 0.3), 0.12, fill="white", color=colour, width=1.8)
        words(c, x, 0.3, said, colour, pos="right", size=FINE)


@figure("e2-04-error-hole-warms", size=(FULL, 2.9), kind="drawing",
        alt="Two panels. Left: ultraviolet light comes down from the sun, and most of it stops at a layer of ozone high up; one thin ray gets through. Right: heat rays go up from the warm ground; carbon dioxide and other gases take in many of them and send a part back down.")
def error(c):
    page(c, FULL, 2.9)
    for x0, title in ((0.1, "less ozone: more sunburn"), (6.9, "more greenhouse gas: more warmth")):
        room(c, x0, 0.35, x0 + 6.45, 6.55, "#EAF2FA", None)
        words(c, x0 + 3.22, 6.95, rf"\textbf{{{title}}}")
        c.polygon([(x0, 0.35), (x0 + 6.45, 0.35), (x0 + 6.45, 0.95), (x0, 0.95)], fill=tint(SOIL, 0.55), color=None, layer=FILL)
        c.segment((x0, 0.95), (x0 + 6.45, 0.95), color=SOIL, width=1.4)
        house(c, x0 + 5.6, 0.97, 0.7, 0.5)
    sun(c, 0.95, 5.85, 0.34)
    c.polygon([(0.1, 3.7), (6.55, 3.7), (6.55, 4.35), (0.1, 4.35)], fill=tint(STUFF, 0.72), color=None, layer=FILL)
    for k in range(4):
        ball(c, 0.75 + 1.65 * k, 4.02, "O3", 0.13, turn=40 * k)
    for k in range(4):
        x = 1.7 + 1.0 * k
        photon(c, (x, 5.95), (x + 0.25, 4.45), width=1.3, waves=4, high=0.08)
    photon(c, (4.95, 3.6), (5.25, 1.15), width=0.8, waves=6, high=0.06)
    words(c, 3.8, 6.25, "ultraviolet light", LIGHT, size=FINE)
    words(c, 0.4, 3.3, "ozone stops it", STUFF, pos="right", size=FINE)
    heat = "#C2410C"
    for k in range(4):
        x = 7.6 + (0, 1.05, 2.1, 3.5)[k]
        photon(c, (x, 1.1), (x + (0.1 if k != 3 else 0.35), 3.2 if k != 3 else 6.2), color=heat, width=1.3, waves=2 if k != 3 else 5, high=0.13)
    for k, x in enumerate((7.75, 8.85, 9.9)):
        ball(c, x, 3.62, "CO2", 0.16, turn=(15, -20, 35)[k])
    photon(c, (8.25, 3.3), (8.2, 1.35), color=heat, width=1.0, waves=2, high=0.13)
    photon(c, (9.35, 3.3), (9.3, 1.35), color=heat, width=1.0, waves=2, high=0.13)
    words(c, 7.2, 4.75, "carbon dioxide and others", pos="right", size=FINE)
    words(c, 7.2, 4.35, "hold some of it back", pos="right", size=FINE)
    words(c, 11.45, 3.3, "heat rays", heat, pos="right", size=FINE)
    words(c, 11.45, 2.9, "from below", heat, pos="right", size=FINE)


@figure("e2-04-summary-ozone", size=(FULL, 3.5), kind="story",
        alt="Five panels. Light makes it: a photon splits O2, below 240 nanometres. Single atoms end it: O and O3, once in 290 days at 30 kilometres. A helper ends it faster: a ring of Cl and ClO, 100,000 rounds. Ice wakes the helper: a grain with Cl2, below 195 kelvin. A treaty takes it away: a tub without a tap, CFC-11 lasts 52 years.")
def summary(c):
    page(c, FULL, 3.5)
    boxes = ((0.1, 4.65, 4.25, "light makes it", "below 240 nm"), (4.6, 4.65, 4.25, "single atoms end it", "290 days at 30 km"), (9.1, 4.65, 4.25, "a helper is faster", "100,000 rounds"),
             (0.1, 0.25, 6.5, "ice wakes the helper up", "below 195 K"), (6.85, 0.25, 6.5, "a treaty takes it away", "CFC-11 lasts for 52 years"))
    for x, y, w, title, number in boxes:
        card(c, x, y, x + w, y + 4.1)
        words(c, x + w / 2, y + 3.65, rf"\textbf{{{title}}}")
        words(c, x + w / 2, y + 0.42, number, STUFF)
    photon(c, (0.6, 7.6), (1.35, 6.9), width=1.3, waves=2)
    ball(c, 1.75, 6.55, "O2", 0.24)
    c.arrow((2.25, 6.55), (2.8, 6.55), color=INK, width=1.3)
    ball(c, 3.2, 6.9, "O", 0.24)
    ball(c, 3.65, 6.25, "O", 0.24)
    ball(c, 5.0, 6.6, "O", 0.24)
    ball(c, 5.95, 6.6, "O3", 0.24)
    c.arrow((6.65, 6.6), (7.2, 6.6), color=INK, width=1.3)
    ball(c, 7.95, 6.95, "O2", 0.24)
    ball(c, 7.95, 6.2, "O2", 0.24)
    half_ring(c, 11.22, 6.55, 0.85, 150, 35, HELPER)
    half_ring(c, 11.22, 6.55, 0.85, -30, -145, HELPER)
    ball(c, 10.3, 6.55, "Cl", 0.24)
    ball(c, 12.1, 6.55, "ClO", 0.24, turn=70)
    pts = [(1.9 + 0.85 * math.cos(math.radians(60 * k + d)), 2.2 + 0.85 * math.sin(math.radians(60 * k + d))) for k in range(6) for d in (-13, 13)]
    c.polygon(pts, fill="#DBEAFE", color=WATER, width=1.3, layer=FILL)
    ball(c, 1.75, 2.2, "HCl", 0.2, turn=30)
    c.arrow((2.85, 2.45), (3.75, 2.75), color=HELPER, width=1.5)
    ball(c, 4.4, 2.85, "Cl2", 0.26, turn=20)
    words(c, 4.4, 2.05, "awake", HELPER, size=FINE)
    t = np.linspace(0, 1, 30)
    x0, y0 = 7.5, 1.2
    c.segment((x0, y0), (x0 + 5.2, y0), color=INK, width=0.8)
    c.path([(x0 + 1.6 * u, y0 + 0.2 + 1.7 * u**2) for u in t], color=COMPUTED, width=1.8)
    c.path([(x0 + 1.6 + 3.5 * u, y0 + 0.2 + 1.7 * math.exp(-1.35 * u)) for u in t], color=COMPUTED, width=1.8)
    c.segment((x0 + 1.6, y0), (x0 + 1.6, y0 + 2.05), color=LIFE, width=1.1, dash="dashed")
    words(c, x0 + 1.75, y0 + 1.95, "the tap is closed", LIFE, pos="right", size=FINE)
