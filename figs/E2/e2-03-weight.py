"""E2, Chapter 3: the opening, a thousand molecules, and the weight of the air."""

from _e2_03 import (
    AIR,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    NITROGEN,
    OXYGEN,
    SOIL,
    STUFF,
    WATER,
    air,
    car,
    card,
    ch,
    cloud,
    figure,
    flame,
    ground,
    house,
    lines,
    math,
    molecules,
    page,
    room,
    spread,
    sun,
    tint,
    words,
)

COLOURS = "real"


@figure("e2-03-opening-two-gases", size=(FULL, 3.1), kind="story",
        alt="A kitchen. At the left a stove with a pot over a small blue flame. In the air of the room fly many molecules of oxygen and three of methane. A card asks: methane and two oxygen could become carbon dioxide and two water. Why are they still here?")
def opening(c):
    page(c, FULL, 3.1)
    room(c, 0.15, 0.45, 13.3, 7.7, tint(AIR, 0.93), INK, 1.2)
    c.segment((0.15, 0.45), (13.3, 0.45), color=SOIL, width=2.4)
    # the stove with its pot
    c.polygon([(0.6, 0.47), (3.4, 0.47), (3.4, 2.5), (0.6, 2.5)], fill="#E5E7EB", color=INK, width=1.1)
    c.polygon([(1.0, 0.8), (3.0, 0.8), (3.0, 1.85), (1.0, 1.85)], fill="white", color=INK, width=0.8)
    for x in (1.1, 1.7, 2.3, 2.9):
        c.circle((x, 2.18), 0.1, fill=INK, color=INK, width=0.4)
    for x in (1.5, 1.85, 2.2, 2.55):
        flame(c, x, 2.52, 0.36)
    c.segment((0.95, 3.02), (3.05, 3.02), color=INK, width=1.6)
    c.polygon([(1.2, 3.06), (2.8, 3.06), (2.8, 4.15), (1.2, 4.15)], fill="#9CA3AF", color=INK, width=1.1)
    c.segment((1.1, 4.2), (2.9, 4.2), color=INK, width=2.0)
    c.circle((2.0, 4.32), 0.1, fill=INK, color=INK, width=0.4)
    for s in (-1, 1):
        c.segment((2.0 + 0.8 * s, 3.8), (2.0 + 1.1 * s, 3.8), color=INK, width=2.2)
    words(c, 2.0, 4.85, "a fast way", GREY, size=FINE)
    # the air of the room
    places = [p for p in spread(27, 4.2, 2.75, 12.8, 7.2, 5, 0.95)]
    few = [min(places, key=lambda p, q=q: math.dist(p, q)) for q in ((6.2, 6.3), (8.4, 3.6), (11.8, 5.3))]
    molecules(c, "O2", [p for p in places if not any(p is q for q in few)], 0.2, 3)
    molecules(c, "CH4", few, 0.2, 4)
    card(c, 4.2, 0.75, 13.0, 2.25)
    ch.molecule(c, (5.0, 1.5), "CH4", r=0.2, turn=20, show="none")
    words(c, 5.7, 1.5, "+")
    for y in (1.25, 1.78):
        ch.molecule(c, (6.35, y), "O2", r=0.17, turn=10, show="none")
    c.arrow((7.1, 1.5), (8.25, 1.5), color=INK, width=1.4)
    words(c, 7.65, 1.86, "?", STUFF)
    ch.molecule(c, (9.05, 1.5), "CO2", r=0.2, turn=0, show="none")
    words(c, 9.95, 1.5, "+")
    for y in (1.28, 1.8):
        ch.molecule(c, (10.6, y), "H2O", r=0.17, turn=0, show="none")
    words(c, 11.2, 1.5, "slowly", GREY, pos="right", size=FINE)


@figure("e2-03-look-here-first", size=(FULL, 2.9), kind="particles",
        alt="A thousand dots in fifty columns of twenty. The first 781 are pale blue: nitrogen. The next 209 are red: oxygen. The last column has nine rings for argon, and one black square for all the other gases together.")
def thousand(c):
    page(c, FULL, 2.9)
    d = 0.255
    at = lambda i: (0.45 + d * (i // 20), 6.75 - d * (i % 20))
    for i in range(1000):
        if i < 781:
            c.point(at(i), color=NITROGEN, r=2.3)
        elif i < 990:
            c.point(at(i), color=OXYGEN, r=2.9)
        elif i < 999:
            c.point(at(i), color=INK, r=2.4, hollow=True)
        else:
            x, y = at(i)
            c.polygon([(x - 0.1, y - 0.1), (x + 0.1, y - 0.1), (x + 0.1, y + 0.1), (x - 0.1, y + 0.1)], fill=INK, color=INK, width=0.4)
    for x, n, said, ink in ((0.45 + d * 19, 781, "nitrogen", "#3B5B96"), (0.45 + d * 43.6, 209, "oxygen", OXYGEN)):
        words(c, x, 1.4, rf"\textbf{{{n}}} {said}", ink)
    x, y = at(994)
    c.segment((x, 7.0), (x, 6.86), color=INK, width=0.7)
    words(c, x + 0.1, 7.15, r"\textbf{9} argon", pos="left")
    x, y = at(999)
    c.path([(x, y - 0.16), (x, 0.55), (x - 0.4, 0.55)], color=INK, width=0.7)
    words(c, x - 0.5, 0.55, r"\textbf{1} place for all the others: carbon dioxide has less than half of it", pos="left")


@figure("e2-03-column-of-air", size=(FULL, 3.4), kind="story",
        alt="Left a tall column of air on one square metre of ground, dark below and pale above, without an upper edge. Right a pile of ten small cars on one square metre. Between them stands: the same force. Under both: about ten tonnes.")
def column(c):
    page(c, FULL, 3.4)
    base = 1.35
    ground(c, 0.4, 13.0, base)
    air(c, 2.6, 4.4, base + 0.12, 8.3, 0.34, 7.5, 70, dark=0.85)
    for x in (2.6, 4.4):
        c.segment((x, base + 0.12), (x, 7.5), color=AIR, width=0.9)
        c.segment((x, 7.5), (x, 8.3), color=AIR, width=0.9, dash="dashed")
    c.polygon([(2.5, base), (4.5, base), (4.5, base + 0.12), (2.5, base + 0.12)], fill=INK, color=INK, width=0.5)
    lines(c, 4.75, 7.9, ["The air has no upper edge.", "It gets thinner and thinner."], size=FINE, color=GREY)
    for k in range(10):
        car(c, 9.8, base + 0.12 + 0.64 * k, 1.5, "#94A3B8" if k % 2 else "#CBD5E1")
    c.polygon([(8.8, base), (10.8, base), (10.8, base + 0.12), (8.8, base + 0.12)], fill=INK, color=INK, width=0.5)
    words(c, 6.75, 4.0, "the same force", STUFF)
    words(c, 6.75, 3.5, "on the ground", STUFF)
    words(c, 3.5, 0.75, "one square metre")
    words(c, 9.8, 0.75, "one square metre")
    words(c, 3.5, 0.28, r"\textbf{10.3 tonnes} of air", AIR)
    words(c, 9.8, 0.28, r"\textbf{10 tonnes} of cars")


@figure("e2-03-weigh-the-earth-s-air", size=(FULL, 2.25), kind="story",
        alt="Four pictures in a row with arrows between them. A barometer: 98,300 pascals of dry air. Divided by 9.81 newtons for a kilogram it is a column of 10,020 kilograms on one square metre. Times 5.1 times ten to the 14 square metres it is the earth with 5.1 times ten to the 18 kilograms of air. Divided by 0.02897 kilograms for a mole it is 1.8 times ten to the 20 moles.")
def weigh(c):
    c.view(0, 2.54 * FULL, 0.6, 0.6 + 2.54 * 2.25)
    xs = (1.55, 5.0, 8.45, 11.9)
    y = 3.9
    for x in xs:
        card(c, x - 1.35, 2.0, x + 1.35, 5.6)
    c.circle((xs[0], y), 1.0, fill=tint(AIR, 0.85), color=INK, width=1.4)
    for k in range(9):
        a = math.radians(225 - 270 * k / 8)
        c.segment((xs[0] + 0.8 * math.cos(a), y + 0.8 * math.sin(a)), (xs[0] + 0.93 * math.cos(a), y + 0.93 * math.sin(a)), color=INK, width=1.0)
    a = math.radians(70)
    c.segment((xs[0] - 0.2 * math.cos(a), y - 0.2 * math.sin(a)), (xs[0] + 0.72 * math.cos(a), y + 0.72 * math.sin(a)), color=STUFF, width=1.8)
    c.point((xs[0], y), color=INK, r=2.2)
    air(c, xs[1] - 0.5, xs[1] + 0.5, 2.75, 5.35, 0.14, 7.5, 40, dark=0.85, layer=FILL)
    ground(c, xs[1] - 1.0, xs[1] + 1.0, 2.75)
    c.circle((xs[2], y), 1.2, fill=tint(AIR, 0.72), color=None, layer=FILL)
    c.circle((xs[2], y), 1.08, fill="#BFDBFE", color=WATER, width=0.8)
    for land in (((-0.75, 0.35), (-0.45, 0.8), (0.0, 0.85), (-0.1, 0.45), (-0.4, 0.15), (-0.5, -0.1)), ((-0.35, -0.05), (0.0, -0.1), (0.05, -0.45), (-0.2, -0.9), (-0.35, -0.5)),
                 ((0.3, 0.6), (0.7, 0.55), (0.85, 0.1), (0.6, -0.45), (0.4, -0.1), (0.2, 0.2))):
        c.polygon([(xs[2] + u, y + v) for u, v in land], fill="#BBD29A", color="#4D7C0F", width=0.6)
    for k, (u, v) in enumerate(((-0.7, 0.75), (0.1, 1.05), (0.8, 0.5), (-0.4, -0.05), (0.45, -0.35), (-0.75, -0.85), (0.8, -1.0), (0.05, 0.4), (-0.05, -1.1))):
        ch.molecule(c, (xs[3] + u, y + v), "O2" if k in (2, 5) else "N2", r=0.17, turn=47 * k, show="none")
    for k, said in enumerate((r"$\div\,9.81$ N/kg", r"$\times\,5.1\times10^{14}$ m$^2$", r"$\div\,0.02897$ kg/mol")):
        x = (xs[k] + xs[k + 1]) / 2
        c.arrow((x - 0.34, y), (x + 0.36, y), color=INK, width=1.6)
        words(c, x, 5.95, said, COMPUTED, size=FINE)
    for x, top, low in zip(xs, ("98,300 Pa", "10,020 kg", r"$5.1\times10^{18}$ kg", r"$1.8\times10^{20}$ mol"),
                           ("the dry air", "on one square metre", "on the whole earth", "of all molecules"), strict=True):
        words(c, x, 1.5, rf"\textbf{{{top}}}" if "$" not in top else top)
        words(c, x, 0.95, low, GREY, size=FINE)


@figure("e2-03-three-views-air", size=(FULL, 2.8), kind="three-views",
        alt="Three panels. What you see: a blue sky with sun and clouds over a hill with a house. What the particles do: twelve molecules of nitrogen and three of oxygen, far apart, with arrows for their motion. What we write: 78 percent nitrogen, 21 percent oxygen, 0.9 percent argon, and p equals m g over A, so ten tonnes on a square metre.")
def views(c):
    page(c, FULL, 2.8)
    for x0, said in ((0.1, "What you see"), (4.6, "What the molecules do"), (9.1, "What we write")):
        words(c, x0 + 2.13, 6.75, rf"\textbf{{{said}}}")
        card(c, x0, 0.3, x0 + 4.25, 6.35)
    room(c, 0.16, 0.36, 4.29, 6.29, "#CFE3F5", None)
    hill = [(0.16 + 4.13 * t / 40, 1.2 + 1.3 * math.exp(-((t - 25) / 11) ** 2)) for t in range(41)]
    c.polygon([(0.16, 0.36)] + hill + [(4.29, 0.36)], fill="#BBD29A", color=None, layer=FILL)
    c.path(hill, color="#4D7C0F", width=1.2)
    house(c, 2.75, 2.42, 0.6, 0.42)
    sun(c, 1.0, 5.3, 0.36)
    cloud(c, 3.1, 4.9, 0.7)
    cloud(c, 1.5, 3.85, 0.45)
    room(c, 4.66, 0.36, 8.79, 6.29, tint(AIR, 0.95), None)
    places = spread(15, 5.05, 0.75, 8.4, 5.9, 12, 1.0)
    for k, p in enumerate(places):
        a = math.radians(77 * k + 20)
        if not (4.8 < p[0] + 0.8 * math.cos(a) < 8.65 and 0.5 < p[1] + 0.8 * math.sin(a) < 6.15):
            a += math.pi
        c.arrow((p[0] + 0.3 * math.cos(a), p[1] + 0.3 * math.sin(a)), (p[0] + 0.75 * math.cos(a), p[1] + 0.75 * math.sin(a)), color=GREY, width=0.8)
        ch.molecule(c, tuple(p), "O2" if k in (2, 7, 11) else "N2", r=0.2, turn=math.degrees(a) + 90, show="none")
    for y, name, share in ((5.6, "$\\mathrm{N_2}$", "78 \\%"), (5.0, "$\\mathrm{O_2}$", "21 \\%"), (4.4, "Ar", "0.9 \\%")):
        words(c, 10.0, y, name, pos="right")
        words(c, 12.5, y, share, pos="left")
    c.segment((9.5, 3.85), (12.95, 3.85), color=GREY, width=0.6)
    words(c, 11.2, 3.05, r"$p = \dfrac{mg}{A}$")
    words(c, 11.2, 1.9, r"$\dfrac{m}{A} = \dfrac{p}{g}$")
    words(c, 11.2, 0.85, "ten tonnes on 1 m$^2$", AIR)


@figure("e2-03-check-column", size=(FULL, 2.7), kind="story",
        alt="A landscape in section. Left the sea and a coast at sea level, with a column of air above it marked 1010 hPa. Right a high plateau with a shorter column above it, marked 620 hPa. Both columns reach up to the same height, where the air ends without an edge.")
def check(c):
    page(c, FULL, 2.7)
    c.polygon([(0.2, 0.2), (3.0, 0.2), (3.0, 0.95), (0.2, 0.95)], fill="#BFDBFE", color=None, layer=FILL)
    c.segment((0.2, 0.95), (2.6, 0.95), color=WATER, width=1.2)
    land = [(2.2, 0.6), (3.0, 1.05), (5.6, 1.15), (6.6, 1.7), (7.4, 2.8), (8.2, 3.12), (13.2, 3.17)]
    c.polygon([(2.2, 0.2)] + land + [(13.2, 0.2)], fill=tint(SOIL, 0.65), color=None, layer=FILL)
    c.path(land, color=SOIL, width=1.4)
    for x, y, p, where, up in ((4.3, 1.12, 1010, "the coast", 1.7), (10.6, 3.15, 620, "the plateau", 0.95)):
        z = (y - 1.12) / 0.56
        air(c, x - 0.55, x + 0.55, y, 6.3, 0.56, 7.5, 40, dark=0.8 * math.exp(-z / 7.5) if y > 2 else 0.8)
        for u in (x - 0.55, x + 0.55):
            c.segment((u, y), (u, 5.7), color=AIR, width=0.9)
            c.segment((u, 5.7), (u, 6.3), color=AIR, width=0.9, dash="dashed")
        words(c, x + 0.75, y + up, rf"\textbf{{{p} hPa}}", pos="right")
        words(c, x + 0.75, y + up - 0.5, where, GREY, pos="right", size=FINE)
    words(c, 7.45, 6.1, "thinner and thinner", GREY, size=FINE)
