"""E2, Chapter 10: the pipes of Flint and the wells of Bangladesh. The skin of a lead pipe in four steps, the years of Flint, two wells,
a grain of rust that dissolves, and four wells of a problem.

The four steps of the skin are the same numbers as in interactive/skin-goes/figure.js. They are a drawing of the idea and no measurement."""

from _e2_05 import fade
from _e2_10 import (
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    PHOSPHATE,
    RUST,
    SOIL,
    STUFF,
    WATER,
    WET,
    card,
    figure,
    house,
    leaf,
    lines,
    math,
    np,
    page,
    pump,
    spread,
    stone,
    tint,
    words,
)

METAL, SKIN = "#9CA3AF", "#E7C79A"
# the skin in four steps: its thickness at 13 places, as a share of the water room, then the number of phosphates and of lead dots
STEPS = (("with phosphate", (0.50, 0.54, 0.48, 0.52, 0.55, 0.50, 0.47, 0.53, 0.51, 0.49, 0.54, 0.50, 0.52), 7, 1),
         ("after the switch", (0.30, 0.34, 0.24, 0.30, 0.36, 0.28, 0.20, 0.26, 0.32, 0.25, 0.33, 0.30, 0.27), 0, 5),
         ("half a year later", (0.16, 0.20, 0.0, 0.0, 0.15, 0.18, 0.05, 0.0, 0.0, 0.10, 0.17, 0.0, 0.06), 0, 13),
         ("phosphate again", (0.24, 0.27, 0.10, 0.10, 0.22, 0.25, 0.14, 0.09, 0.10, 0.18, 0.24, 0.10, 0.15), 8, 4))
# places in the water, from (0, 0) at the lower left to (1, 1)
LEADS = ((0.22, 0.42), (0.71, 0.30), (0.46, 0.66), (0.88, 0.62), (0.10, 0.75), (0.33, 0.15), (0.60, 0.12), (0.79, 0.86), (0.30, 0.90), (0.93, 0.16), (0.08, 0.22), (0.55, 0.40), (0.62, 0.92))
SALTS = ((0.12, 0.55), (0.36, 0.72), (0.60, 0.80), (0.84, 0.44), (0.50, 0.22), (0.92, 0.86), (0.18, 0.90), (0.70, 0.60))


def triangle(c, x, y, r=0.13, color=PHOSPHATE):
    c.polygon([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in (90, 210, 330)], color=color, fill=color, width=0.5)


def wall(c, x0, y0, x1, y1, skin, salts, leads, flakes=False, metal=1.0, thick=1.0):
    """The wall of the pipe below and the water above. skin has the thickness at places along the wall, in units of `thick` centimetres."""
    c.polygon([(x0, y0), (x1, y0), (x1, y0 + metal), (x0, y0 + metal)], color=None, fill=METAL, layer=FILL)
    c.polygon([(x0, y0 + metal), (x1, y0 + metal), (x1, y1), (x0, y1)], color=None, fill=WET, layer=FILL)
    u = np.linspace(x0, x1, len(skin))
    fine = np.linspace(x0, x1, 80)
    top = y0 + metal + thick * np.interp(fine, u, skin)
    c.polygon([(x0, y0 + metal), *zip(fine, top, strict=True), (x1, y0 + metal)], color=None, fill=SKIN, layer=FILL)
    c.path(list(zip(fine, top, strict=True)), color=SOIL, width=0.9)
    low = y0 + metal + thick * 0.6 + 0.15
    for a, b in SALTS[:salts]:
        triangle(c, x0 + a * (x1 - x0), low + b * (y1 - low - 0.12))
    for a, b in LEADS[:leads]:
        c.point((x0 + a * (x1 - x0), low + b * (y1 - low - 0.12)), color=STUFF, r=2.2)
    if flakes:
        for a, b, t in ((0.24, 0.18, 20), (0.63, 0.1, -25), (0.44, 0.45, 50)):
            q = (x0 + a * (x1 - x0), y0 + metal + 0.25 + b * (y1 - low))
            d = (0.17 * math.cos(math.radians(t)), 0.17 * math.sin(math.radians(t)))
            c.polygon([(q[0] - d[0], q[1] - d[1]), (q[0] - 0.4 * d[1], q[1] + 0.4 * d[0]), (q[0] + d[0], q[1] + d[1]), (q[0] + 0.4 * d[1], q[1] - 0.4 * d[0])], color=SOIL, fill=SKIN, width=0.7)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=INK, width=1.0)


def key(c, x, y, salts=True):
    c.point((x, y), color=STUFF, r=2.2)
    words(c, x + 0.2, y, "lead in the water", pos="right", size=FINE)
    if salts:
        triangle(c, x + 4.1, y - 0.02)
        words(c, x + 4.35, y, "phosphate", pos="right", size=FINE)
    c.polygon([(x + 7.0, y - 0.13), (x + 7.45, y - 0.13), (x + 7.45, y + 0.13), (x + 7.0, y + 0.13)], color=SOIL, fill=SKIN, width=0.7)
    words(c, x + 7.6, y, "the skin", pos="right", size=FINE)


@figure("e2-10-pipe-with-a-skin", size=(FULL, 2.5), kind="drawing",
        alt="Left, a round pipe cut across, with a thick grey wall, a thin pale skin inside and water in the middle. Right, a part of the wall, enlarged: grey lead metal below, a pale skin of lead with phosphate and carbonate on it, and water above with many triangles for phosphate and one dot for lead.")
def skin(c):
    page(c, FULL, 2.5)
    x, y = 2.35, 3.35
    c.circle((x, y), 1.95, color=INK, fill=METAL, width=1.1)
    c.circle((x, y), 1.32, color=SOIL, fill=SKIN, width=0.7)
    c.circle((x, y), 1.2, color=WATER, fill=WET, width=0.7)
    words(c, x, y, "water", WATER)
    words(c, x, 0.8, "the pipe, cut across")
    c.polygon([(x + 0.95, y - 0.35), (x + 1.75, y - 0.35), (x + 1.75, y + 0.35), (x + 0.95, y + 0.35)], color=STUFF, width=1.2)
    for a, b in ((y + 0.35, 5.6), (y - 0.35, 1.2)):
        c.segment((x + 1.75, a), (5.5, b), color=STUFF, width=0.6, dash="dashed")
    wall(c, 5.5, 1.2, 9.6, 5.6, STEPS[0][1], 7, 1, metal=1.5, thick=1.25)
    for v, name, small, color in ((4.75, "water", "with phosphate in it", WATER), (3.35, "the skin", "lead with phosphate or carbonate", SOIL), (1.75, "the metal", "lead", INK)):
        c.segment((9.65, v if v != 3.35 else 3.05), (9.95, v), color=GREY, width=0.7)
        words(c, 10.05, v, name, color, pos="right")
        for k, line in enumerate((small,) if len(small) < 25 else ("lead with phosphate", "or carbonate")):
            words(c, 10.05, v - 0.42 * (k + 1), line, pos="right", size="scriptsize")
    c.point((6.0, 0.7), color=STUFF, r=2.2)
    words(c, 6.2, 0.7, "lead", pos="right", size=FINE)
    triangle(c, 7.7, 0.68)
    words(c, 7.95, 0.7, "phosphate", pos="right", size=FINE)


@figure("e2-10-skin-goes", size=(FULL, 2.7), kind="drawing",
        alt="Four pictures of the wall of a pipe. With phosphate: a thick skin and one lead dot in the water. After the switch: a thinner skin, no phosphate, five dots. Half a year later: the skin has gaps, flakes swim in the water, 13 dots. With phosphate again: a thin skin that covers the wall, four dots.")
def goes(c):
    page(c, FULL, 2.7)
    for k, (name, thick, salts, leads) in enumerate(STEPS):
        x0 = 0.18 + 3.32 * k
        words(c, x0 + 1.6, 6.45, f"{k + 1}", GREY)
        words(c, x0 + 1.6, 5.95, name, size=FINE)
        wall(c, x0, 1.2, x0 + 3.2, 5.55, thick, salts, leads, flakes=k == 2, metal=0.95, thick=1.1)
        words(c, x0 + 1.6, 1.66, "lead metal", size=FINE)
    key(c, 1.6, 0.5)


@figure("e2-10-check-pipe", size=(FULL, 2.4), kind="drawing",
        alt="Two pictures of the same wall of a lead pipe. Left: a thick skin on the metal, triangles in the water and one red dot. Right: the skin has gaps, there are no triangles, and 13 red dots are in the water.")
def check(c):
    page(c, FULL, 2.4)
    for k, j in enumerate((0, 2)):
        x0 = 0.6 + 6.4 * k
        _, thick, salts, leads = STEPS[j]
        wall(c, x0, 1.05, x0 + 5.8, 5.2, thick, salts, leads, metal=1.0, thick=1.15)
        words(c, x0 + 2.9, 5.6, f"water {k + 1}")
        words(c, x0 + 2.9, 1.52, "lead metal", size=FINE)
    key(c, 1.6, 0.45)


@figure("e2-10-flint-time-line", size=(FULL, 3.5), kind="graph",
        alt="A line from April 2014 to January 2016. Above it: 25 April 2014, the water comes from the river; summer 2014, three notices to boil the water; 16 October 2015, back to the water of the lake; December 2015, more phosphate. Below it: May 2014, people complain of colour and taste; October 2014, a car factory leaves the river water; February 2015, 104 micrograms of lead per litre in one house; August 2015, 20 percent of 120 samples above 15 micrograms per litre.")
def flint(c):
    page(c, FULL, 3.5)
    at = lambda t: 0.9 + (t - 2014.25) / 1.83 * 11.9
    y = 4.85
    c.segment((at(2014.25), y), (at(2016.08), y), color=INK, width=1.0)
    c.segment((at(2014.315), y), (at(2015.79), y), color=tint(STUFF, 0.45), width=6.0, layer=BACK)
    words(c, at(2015.33), y + 0.36, "water from the river", STUFF, size=FINE)
    for t, name in ((2015, "2015"), (2016, "2016")):
        c.segment((at(t), y - 0.14), (at(t), y + 0.14), color=INK, width=1.0)
        words(c, at(t), y - 0.4, name, size=FINE)
    above = ((2014.315, 7.75, ("25 April 2014: the water", "comes from the river"), "right"), (2014.6, 6.35, ("summer 2014: three notices", "to boil the water, for germs"), "right"),
             (2015.79, 6.35, ("16 October 2015: back", "to the water of the lake"), "left"), (2015.95, 7.75, ("December 2015:", "more phosphate"), "left"))
    below = ((2014.37, 1.15, ("May 2014: complaints of", "the colour and the taste"), "right"), (2014.79, 2.85, ("October 2014:", "a car factory leaves", "the river water"), "right"),
             (2015.13, 3.75, ("February 2015:", "104 µg/L of lead", "in one house"), "right"), (2015.64, 3.75, ("August 2015: 20 percent", "of 120 samples", "above 15 µg/L"), "right"))
    for group, color in ((above, COMPUTED), (below, STUFF)):
        for t, v, texts, pos in group:
            up = v > y
            c.segment((at(t), y), (at(t), v + (0.2 if up else 0.24 - 0.44 * len(texts))), color=GREY, width=0.8)
            c.point((at(t), y), color=color, r=2.6)
            s = 0.13 if pos == "right" else -0.13
            lines(c, at(t) + s, v, texts, 0.44, pos=pos, size=FINE)
    words(c, 12.9, 0.35, "above: the works and the town. below: what people saw", GREY, pos="left", size=FINE)


@figure("e2-10-shallow-and-deep-well", size=(FULL, 3.6), kind="drawing",
        alt="A cut through the ground to a depth of 200 metres. Two pumps stand beside houses. One tube ends at 40 metres in young sand with dark pieces of old plants and red dots for arsenic in the water. The other tube goes down to 170 metres into old sand, where there is one red dot. Marks at the side: between 10 and 70 metres end most wells with much arsenic, below 150 metres there is usually little.")
def wells(c):
    page(c, FULL, 3.6)
    top, k = 7.1, 6.5 / 200
    y = lambda d: top - k * d
    x0, x1 = 1.9, 9.0
    fade(c, x0, x1, y(200), y(150), "#EBCB93", "#EBCB93", 1)
    fade(c, x0, x1, y(150), y(90), "#EBCB93", "#D8D3C4", 30)
    c.polygon([(x0, y(90)), (x1, y(90)), (x1, y(0)), (x0, y(0))], color=None, fill="#D8D3C4", layer=BACK)
    c.segment((x0, y(0)), (x1, y(0)), color=SOIL, width=1.4)
    house(c, 5.4, y(0), 1.1, 0.75, chimney=False)
    for x, d, head in ((3.5, 40, STUFF), (7.2, 170, COMPUTED)):
        c.polygon([(x - 0.07, y(d)), (x + 0.07, y(d)), (x + 0.07, y(0)), (x - 0.07, y(0))], color=INK, fill="white", width=0.8)
        for j in range(3):
            c.segment((x - 0.07, y(d) + 0.07 + 0.09 * j), (x + 0.07, y(d) + 0.07 + 0.09 * j), color=INK, width=0.6)
        pump(c, x, y(0), 0.75, tint(head, 0.3))
    for a, b, t in ((2.4, 28, 10), (4.6, 24, -15), (6.0, 47, 12), (8.2, 34, -8), (2.6, 62, -10), (5.0, 70, 5), (7.95, 66, 14)):
        t = math.radians(t)
        for s in (-1, 0, 1):
            c.segment((a - 0.35 * math.cos(t), y(b) - 0.35 * math.sin(t) + 0.07 * s), (a + 0.35 * math.cos(t), y(b) + 0.35 * math.sin(t) + 0.07 * s), color="#57534E", width=1.2)
    for a, b in spread(26, 2.1, y(72), 8.8, y(12), 4, 0.42):
        if min(abs(a - 3.5), abs(a - 7.2)) > 0.2:
            c.point((a, b), color=STUFF, r=1.8)
    c.point((4.4, y(172)), color=STUFF, r=1.8)
    for d in (0, 50, 100, 150, 200):
        c.segment((x0 - 0.1, y(d)), (x0, y(d)), color=INK, width=0.6)
        words(c, x0 - 0.18, y(d), f"{d} m", pos="left", size=FINE)
    words(c, 4.9, y(97), "young sand, mud, old plants")
    words(c, 4.6, y(188), "old sand")
    for a, b, texts, color in ((10, 70, ("10 to 70 m:", "here end most wells", "with much arsenic"), STUFF), (150, 200, ("below 150 m:", "usually little"), COMPUTED)):
        c.path([(9.15, y(a)), (9.35, y(a)), (9.35, y(b)), (9.15, y(b))], color=color, width=1.2)
        m = y((a + b) / 2) + 0.23 * (len(texts) - 1)
        lines(c, 9.55, m, texts, 0.46, color=color, size=FINE)
    c.point((9.65, y(110)), color=STUFF, r=1.8)
    words(c, 9.85, y(110), "arsenic in the water", pos="right", size=FINE)


def microbe(c, x, y, s=0.26, turn=0.0):
    a = math.radians(turn)
    t = np.linspace(0, 2 * math.pi, 40)
    p = [(1.0 * s * math.copysign(abs(math.cos(v)) ** 0.7, math.cos(v)), 0.5 * s * math.copysign(abs(math.sin(v)) ** 0.9, math.sin(v))) for v in t]
    c.polygon([(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in p], color=LIFE, fill=tint(LIFE, 0.5), width=1.0)


@figure("e2-10-rust-lets-go", size=(FULL, 2.8), kind="drawing",
        alt="Three panels with a brown grain of rust in water. First: a large grain with nine red dots of arsenic on its surface, a leaf beside it. Second: microbes sit on a smaller grain, iron ions are in the water, and four red dots are free. Third: a small rest of the grain, more iron ions, and eight of the nine red dots are free.")
def rust(c):
    page(c, FULL, 2.8)
    ways = ((1.15, 9, 0, ()), (0.8, 5, 4, ((-1.4, 0.6, 30), (1.2, -0.75, -40), (0.9, 1.0, 65))), (0.32, 1, 8, ((-0.75, -0.3, 20), (0.6, 0.5, -30))))
    free = ((-1.55, 1.45), (1.6, 1.5), (-1.6, -1.2), (1.65, -1.45), (0.1, 1.65), (-0.45, -1.55), (1.6, 0.15), (-1.7, 0.1))
    irons = ((-0.75, 1.65), (0.75, -1.65), (1.55, 0.72), (-1.55, -0.55), (0.35, 1.05), (-0.75, -0.95), (0.95, -0.7))
    for k, (r, held, loose, bugs) in enumerate(ways):
        x0 = 0.18 + 4.42 * k
        m, y = x0 + 2.13, 4.0
        card(c, x0, 1.55, x0 + 4.26, 6.4, fill=WET)
        stone(c, m, y, r, 4, fill=tint(RUST, 0.35), color=RUST, width=1.1, rough=0.06)
        for j in range(held):
            a = math.radians(40 * j + 15) if held > 1 else 1.0
            c.point((m + (r + 0.07) * math.cos(a), y + (r + 0.07) * math.sin(a)), color=STUFF, r=2.6)
        for a, b in free[:loose]:
            c.point((m + a, y + b), color=STUFF, r=2.6)
        for a, b in irons[:(0, 3, 7)[k]]:
            words(c, m + a, y + b, r"$\mathrm{Fe^{2+}}$", RUST, size="scriptsize")
        for a, b, t in bugs:
            microbe(c, m + a * (0.85 if k == 1 else 1), y + b * (0.85 if k == 1 else 1), 0.27, t)
        if k == 0:
            leaf(c, m - 1.5, 2.2, 0.4)
            leaf(c, m + 1.45, 2.3, 0.36, SOIL)
        words(c, m, 6.75, ("rust holds the arsenic", "microbes breathe with it", "the arsenic is in the water")[k], size=FINE)
    c.point((1.0, 0.75), color=STUFF, r=2.6)
    words(c, 1.2, 0.75, "arsenic", pos="right", size=FINE)
    microbe(c, 3.9, 0.75, 0.25)
    words(c, 4.3, 0.75, "microbe", pos="right", size=FINE)
    leaf(c, 7.1, 0.75, 0.26, SOIL)
    words(c, 7.5, 0.75, "old plant", pos="right", size=FINE)
    stone(c, 10.4, 0.75, 0.22, 4, fill=tint(RUST, 0.35), color=RUST)
    words(c, 10.75, 0.75, "rust, iron(III)", pos="right", size=FINE)


@figure("e2-10-problem-four-wells", size=(FULL, 3.0), kind="drawing",
        alt="Four pumps with their tubes on one scale of depth. 25 metres deep and 150 micrograms of arsenic per litre, 40 metres and 8, 45 metres and 18, 170 metres and 4. The numbers are invented.")
def four(c):
    page(c, FULL, 3.0)
    top, k = 5.4, 4.6 / 200
    y = lambda d: top - k * d
    x0, x1 = 1.7, 12.9
    c.polygon([(x0, y(200)), (x1, y(200)), (x1, y(0)), (x0, y(0))], color=None, fill="#EFE3CF", layer=BACK)
    c.segment((x0, y(0)), (x1, y(0)), color=SOIL, width=1.4)
    for d in (0, 50, 100, 150, 200):
        c.segment((x0 - 0.1, y(d)), (x0, y(d)), color=INK, width=0.6)
        words(c, x0 - 0.18, y(d), f"{d} m", pos="left", size=FINE)
    for j, (d, a) in enumerate(((25, 150), (40, 8), (45, 18), (170, 4))):
        x = 3.1 + 2.7 * j
        c.segment((x, y(d)), (x, y(0)), color=INK, width=3.0)
        c.segment((x, y(d) + 0.03), (x, y(0)), color="white", width=1.6)
        c.point((x, y(d)), color=STUFF, r=3.0, hollow=True)
        pump(c, x, y(0), 0.7)
        words(c, x, 6.95, f"{a} µg/L", STUFF)
        words(c, x + 0.25, y(d) - 0.03, f"{d} m", pos="right", size=FINE)
    words(c, 12.7, 1.15, "invented", GREY, pos="left", size=FINE)


