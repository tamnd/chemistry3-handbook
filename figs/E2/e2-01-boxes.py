"""E2, Chapter 1, Section 1 and the opening: the drop, the map of the volume, the four boxes, and one part in a billion."""

from _e2_01 import (
    AIR,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    card,
    drop,
    figure,
    flow,
    ground,
    house,
    lines,
    math,
    np,
    page,
    sign,
    store,
    tint,
    way,
    words,
)


def cow(c, x, y, s=1.0):
    """A cow that stands on (x, y) and looks to the left."""
    for a in (-0.42, -0.26, 0.3, 0.46):
        c.segment((x + a * s, y + 0.42 * s), (x + a * s, y), color=INK, width=1.8)
    c.rounded_rect(x - 0.52 * s, y + 0.34 * s, x + 0.55 * s, y + 0.84 * s, 0.14 * s, color=INK, fill="white", width=1.0)
    c.polygon([(x - 0.05 * s, y + 0.42 * s), (x + 0.28 * s, y + 0.46 * s), (x + 0.24 * s, y + 0.74 * s), (x - 0.0 * s, y + 0.7 * s)], fill="#4B5563", color=None)
    c.polygon([(x - 0.98 * s, y + 0.66 * s), (x - 0.9 * s, y + 0.56 * s), (x - 0.62 * s, y + 0.66 * s), (x - 0.44 * s, y + 0.72 * s), (x - 0.56 * s, y + 0.98 * s), (x - 0.72 * s, y + 0.98 * s)], fill="white", color=INK, width=1.0)
    c.path([(x + 0.54 * s, y + 0.78 * s), (x + 0.66 * s, y + 0.6 * s), (x + 0.64 * s, y + 0.34 * s)], color=INK, width=1.0)


@figure("e2-01-opening-a-drop-arrives", size=(FULL, 3.0), kind="story",
        alt="In the middle an open hand with one drop of rain above it. Round it four scenes with arrows to the drop: a cloud over the sea, a tree, a wet field, and the air. A question mark stands beside the air.")
def opening(c):
    page(c, FULL, 3.0)
    x, y = 6.73, 3.3
    # the hand, from the side: a palm, a thumb and a sleeve
    c.path([(x - 1.5, y - 0.75), (x - 0.7, y - 0.95), (x + 0.4, y - 0.95), (x + 1.3, y - 0.7), (x + 2.3, y - 0.9), (x + 2.3, y - 1.6), (x + 1.2, y - 1.62), (x - 0.2, y - 1.45),
            (x - 1.4, y - 1.05)], closed=True, color=INK, width=1.2, fill="#F3D9C4", smooth=False)
    c.path([(x + 1.1, y - 0.78), (x + 0.75, y - 0.45), (x + 0.45, y - 0.32), (x + 0.4, y - 0.5), (x + 0.65, y - 0.8), (x + 0.8, y - 0.95)], color=INK, width=1.2, fill="#F3D9C4")
    c.polygon([(x + 2.2, y - 0.75), (x + 3.0, y - 0.7), (x + 3.0, y - 1.8), (x + 2.2, y - 1.72)], fill="#CBD5E1", color=INK, width=1.0)
    drop(c, x - 0.35, y - 0.45, 0.4)
    # the four places
    sign(c, "air", 2.0, 6.4, 0.75)
    words(c, 2.0, 5.55, "the air", AIR)
    words(c, 3.5, 6.45, r"\Large\textbf{?}", STUFF)
    for k in range(3):
        c.path([(9.6 + t / 12 * 1.0, 6.05 - 0.3 * k + 0.1 * math.sin(math.pi * t / 6)) for t in range(37)], color=WATER, width=1.5)
    words(c, 11.1, 7.0 - 0.35, "the sea", WATER)
    ground(c, 0.4, 3.4, 1.0)
    for a in np.linspace(0.7, 3.1, 7):
        c.segment((a, 1.0), (a - 0.08, 1.55), color=LIFE, width=1.2)
        c.segment((a, 1.0), (a + 0.12, 1.4), color=LIFE, width=1.2)
    words(c, 1.9, 0.4, "a wet field", SOIL)
    ground(c, 10.4, 13.1, 1.0)
    c.polygon([(11.65, 1.0), (11.85, 1.0), (11.82, 2.0), (11.68, 2.0)], fill="#A16207", color=INK, width=0.7)
    for a, b, r in ((11.35, 2.3, 0.5), (12.15, 2.3, 0.5), (11.75, 2.8, 0.55)):
        c.circle((a, b), r, color=LIFE, fill=tint(LIFE, 0.55), width=1.0)
    words(c, 11.75, 0.4, "a tree", LIFE)
    for p, q in (((3.0, 5.7), (5.75, 3.75)), ((9.4, 5.2), (6.95, 3.9)), ((3.3, 2.0), (5.4, 3.0)), ((10.5, 3.65), (7.35, 3.4))):
        c.arrow(p, q, color=GREY, width=1.3)


@figure("e2-01-look-here-first", size=(FULL, 3.2), kind="drawing",
        alt="A map of the volume. A wide box, air, lies above three boxes in a row: water, soil and living things. Pairs of arrows go between the air and each of them: rain and vapour, dust and rain, breath in and out. From soil to water goes a river, from soil to life goes food, and an arrow below goes from water to life.")
def look(c):
    page(c, FULL, 3.2)
    store(c, 0.4, 6.2, 13.06, 7.7, "air", "air")
    names = (("water", "water", 0.4, 3.9), ("soil", "soil", 4.98, 8.48), ("life", "living things", 9.56, 13.06))
    for what, name, x0, x1 in names:
        store(c, x0, 1.9, x1, 3.7, what, name)
    for (_, _, x0, x1), down, up in zip(names, ("rain", "rain, dust", r"CO$_2$"), ("vapour", "gases, dust", "oxygen"), strict=True):
        way(c, (x0 + 0.95, 6.1), (x0 + 0.95, 3.8), colour=GREY)
        way(c, (x1 - 0.95, 3.8), (x1 - 0.95, 6.1), colour=GREY)
        words(c, x0 + 0.95, 6.6, down)
        words(c, x1 - 0.85, 6.6, up)
    way(c, (4.93, 2.6), (3.95, 2.6), colour=GREY)
    words(c, 4.44, 3.0, "river", size=FINE)
    way(c, (8.53, 2.6), (9.51, 2.6), colour=GREY)
    words(c, 9.02, 3.0, "roots", size=FINE)
    c.path([(2.15, 1.85), (2.15, 1.0), (11.31, 1.0)], color=GREY, width=1.6)
    way(c, (11.31, 0.98), (11.31, 1.8), colour=GREY)
    words(c, 6.73, 0.6, "drink, and food from the sea")


@figure("e2-01-four-boxes", size=(FULL, 1.5), kind="drawing",
        alt="Four boxes in a row. Air has the sign of a cloud, water that of waves, soil a hatch below a line, and living things a leaf.")
def four(c):
    page(c, FULL, 1.5)
    for k, (what, name, ink) in enumerate((("air", "air", AIR), ("water", "water", WATER), ("soil", "soil", SOIL), ("life", "living things", LIFE))):
        x0 = 0.3 + 3.3 * k
        c.rounded_rect(x0, 0.3, x0 + 2.95, 3.5, 0.16, color=ink, width=1.5, fill=tint(ink, 0.92))
        sign(c, what, x0 + 1.475, 2.2, 0.75)
        words(c, x0 + 1.475, 0.85, name, ink)


@figure("e2-01-check-which-box", size=(FULL, 2.0), kind="drawing",
        alt="Four scenes, numbered 1 to 4: a lake with a river in and a river out, a cloud of soot from a stove above a village, a cow in the air of the earth, and a winter road with white salt beside a green field.")
def which(c):
    page(c, FULL, 2.0)
    x = [0.2 + 3.32 * k for k in range(4)]
    for k in range(4):
        card(c, x[k], 0.9, x[k] + 3.1, 4.8)
        words(c, x[k] + 0.32, 4.48, rf"\textbf{{{k + 1}}}")
    # a lake
    a = x[0]
    c.polygon([(a + 0.04, 1.2), (a + 0.04, 3.1), (a + 0.75, 3.0), (a + 0.95, 2.2), (a + 2.2, 2.2), (a + 2.4, 2.75), (a + 3.06, 2.65), (a + 3.06, 1.2)], fill=tint(SOIL, 0.75), color=None, layer=FILL)
    c.polygon([(a + 0.75, 3.0), (a + 0.95, 2.2), (a + 2.2, 2.2), (a + 2.4, 2.75), (a + 2.4, 2.9), (a + 0.77, 2.9)], fill=tint(BLUE, 0.2), color=WATER, width=0.9)
    way(c, (a + 0.1, 3.4), (a + 0.95, 3.05), colour=WATER)
    way(c, (a + 2.3, 3.0), (a + 3.02, 2.9), colour=WATER)
    # soot
    a = x[1]
    ground(c, a + 0.04, a + 3.06, 1.5, low=0.3)
    house(c, a + 0.7, 1.5, 0.75, 0.55, chimney=False)
    house(c, a + 2.45, 1.5, 0.75, 0.55, chimney=False)
    u, v = house(c, a + 1.55, 1.5, 0.75, 0.55)
    rng = np.random.default_rng(4)
    for t in np.linspace(0, 1, 60):
        c.point((u - 0.9 * t + rng.normal(0, 0.05 + 0.45 * t), v + 0.12 + 1.0 * t ** 0.6 + rng.normal(0, 0.02 + 0.12 * t)), color="#374151", r=1.0)
    # a cow
    a = x[2]
    ground(c, a + 0.04, a + 3.06, 1.5, LIFE, 0.3)
    cow(c, a + 1.85, 1.5, 1.05)
    way(c, (a + 0.85, 2.55), (a + 0.65, 3.6))
    words(c, a + 0.95, 3.85, r"CH$_4$", STUFF, pos="right")
    # a road
    a = x[3]
    c.polygon([(a + 0.04, 1.2), (a + 1.5, 1.2), (a + 1.05, 3.0), (a + 0.6, 3.0)], fill="#9CA3AF", color=INK, width=0.7)
    c.polygon([(a + 1.5, 1.2), (a + 3.06, 1.2), (a + 3.06, 3.0), (a + 1.05, 3.0)], fill=tint(LIFE, 0.6), color=INK, width=0.7)
    for _ in range(70):
        t, s = rng.random(), rng.random()
        c.point((a + (0.1 + 1.35 * s) * (1 - t) + (0.63 + 0.4 * s) * t, 1.25 + 1.7 * t), color="white", r=1.0)
    words(c, a + 1.55, 3.5, "salt on the road", size=FINE)
    for k, name in enumerate(("a lake", "a village", "the air of the earth", "road and field")):
        words(c, x[k] + 1.55, 0.45, name, size=FINE)


@figure("e2-01-one-in-a-million", size=(FULL, 2.1), kind="drawing",
        alt="On the left a sheet with forty by twenty-five grey dots, and one of them is red. On the right a field of a thousand very small sheets, and one of them is red.")
def million(c):
    page(c, FULL, 2.1)
    card(c, 0.3, 1.1, 6.3, 5.0)
    for i in range(40):
        for j in range(25):
            red = (i, j) == (27, 16)
            if not red:
                c.point((0.5 + 5.6 * i / 39, 1.28 + 3.54 * j / 24), color="#9CA3AF", r=1.0)
    c.point((0.5 + 5.6 * 27 / 39, 1.28 + 3.54 * 16 / 24), color=STUFF, r=2.4)
    for i in range(40):
        for j in range(25):
            u, v = 7.15 + 6.0 * i / 40, 1.1 + 3.9 * j / 25
            red = (i, j) == (11, 8)
            c.polygon([(u, v), (u + 0.115, v), (u + 0.115, v + 0.125), (u, v + 0.125)], color=STUFF if red else "#9CA3AF", fill=STUFF if red else "white", width=1.4 if red else 0.4)
    words(c, 3.3, 0.55, "1 dot in 1000: a share of $10^{-3}$")
    words(c, 10.1, 0.55, "1 dot on 1000 sheets: 1 ppm, $10^{-6}$")


@figure("e2-01-ppb-to-tonnes", size=(FULL, 2.3), kind="drawing",
        alt="Four boxes in the shape of a U. All the air, 5.12 times ten to the 18 kilograms, is divided by 28.97 grams for a mole and gives 1.77 times ten to the 20 moles. Times one billionth this is 1.77 times ten to the 11 moles. Times 16.04 grams for a mole it is 2.84 times ten to the 12 grams, or 2.84 teragrams.")
def tonnes(c):
    page(c, FULL, 2.3)
    boxes = ((2.5, 4.6, "all the air", r"$5.12\times 10^{18}\ \mathrm{kg}$", AIR), (10.96, 4.6, "all molecules of air", r"$1.77\times 10^{20}\ \mathrm{mol}$", AIR),
             (10.96, 1.4, "1 ppb of them", r"$1.77\times 10^{11}\ \mathrm{mol}$", STUFF), (2.5, 1.4, "methane", r"$2.84\times 10^{12}\ \mathrm{g} = 2.84\ \mathrm{Tg}$", STUFF))
    for x, y, name, value, ink in boxes:
        c.rounded_rect(x - 2.2, y - 0.75, x + 2.2, y + 0.75, 0.14, color=ink, width=1.3, fill=tint(ink, 0.92))
        words(c, x, y + 0.3, name, ink)
        words(c, x, y - 0.27, value)
    c.arrow((4.8, 4.6), (8.66, 4.6), color=COMPUTED, width=1.5)
    words(c, 6.73, 5.05, r"$\div\ 28.97\ \mathrm{g/mol}$", COMPUTED)
    words(c, 6.73, 4.15, "mass to moles", size=FINE)
    c.arrow((10.96, 3.75), (10.96, 2.25), color=COMPUTED, width=1.5)
    words(c, 11.15, 3.0, r"$\times\ 10^{-9}$", COMPUTED, pos="right")
    words(c, 10.75, 3.0, "the share", pos="left", size=FINE)
    c.arrow((8.66, 1.4), (4.8, 1.4), color=COMPUTED, width=1.5)
    words(c, 6.73, 1.85, r"$\times\ 16.04\ \mathrm{g/mol}$", COMPUTED)
    words(c, 6.73, 0.95, "moles to mass", size=FINE)


@figure("e2-01-three-views-a-box", size=(FULL, 2.15), kind="three-views",
        alt="Three pictures side by side. A street with houses that fade in the haze. A cube of air with many grey and blue pairs of balls and one red molecule. The words: change of the store is source minus loss.")
def views(c):
    page(c, FULL, 2.15)
    x = (0.2, 4.68, 9.16)
    for k, name in enumerate(("what you see", "the molecules", "the account")):
        card(c, x[k], 0.95, x[k] + 4.1, 5.2)
        words(c, x[k] + 2.05, 0.5, name)
    a = x[0]
    c.polygon([(a + 0.05, 1.0), (a + 4.05, 1.0), (a + 4.05, 5.15), (a + 0.05, 5.15)], fill="#EFE9DC", color=None, layer=FILL)
    c.polygon([(a + 1.0, 1.0), (a + 3.1, 1.0), (a + 2.2, 2.75), (a + 1.9, 2.75)], fill="#CFC9BD", color=None, layer=FILL)
    for t in range(5, -1, -1):                       # from far to near: smaller, paler
        g, s = 0.28 + 0.115 * t, 0.86 ** t
        shade = tint("#4B5563", min(g, 0.88))
        w, h = 0.85 * s, 2.5 * s - 0.1
        d = 2.0 * 0.6 ** t
        low = 2.75 - 1.75 * 0.6 ** t
        for side in (-1, 1):
            m = a + 2.05 + side * (d * 0.8 + 0.1)
            p0, p1 = (max(a + 0.05, m - w / 2), min(a + 4.05, m + w / 2))
            c.polygon([(p0, low), (p1, low), (p1, low + h), (p0, low + h)], fill=shade, color=None)
    a = x[1] + 0.55
    b, s, e = 1.3, 2.5, 0.65
    c.polygon([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], fill="white", color=INK, width=1.1)
    c.polygon([(a, b + s), (a + e, b + s + e), (a + s + e, b + s + e), (a + s, b + s)], fill="#F3F4F6", color=INK, width=1.1)
    c.polygon([(a + s, b), (a + s + e, b + e), (a + s + e, b + s + e), (a + s, b + s)], fill="#E5E7EB", color=INK, width=1.1)
    rng = np.random.default_rng(12)
    for i in range(6):
        for j in range(6):
            u, v = a + 0.23 + 0.408 * i + rng.uniform(-0.05, 0.05), b + 0.23 + 0.408 * j + rng.uniform(-0.05, 0.05)
            if (i, j) == (3, 2):
                for t in range(4):
                    f = math.radians(45 + 90 * t)
                    c.circle((u + 0.13 * math.cos(f), v + 0.13 * math.sin(f)), 0.065, color=STUFF, fill="white", width=0.7)
                c.circle((u, v), 0.115, color=STUFF, fill=STUFF, width=0.7)
                continue
            f = rng.uniform(0, math.pi)
            ink = "#C2410C" if rng.random() < 0.21 else "#64748B"          # oxygen and nitrogen
            for side in (-1, 1):
                c.circle((u + side * 0.065 * math.cos(f), v + side * 0.065 * math.sin(f)), 0.08, color=ink, fill=tint(ink, 0.6), width=0.6)
    a = x[2] + 2.05
    c.rounded_rect(a - 0.95, 3.0, a + 0.95, 4.3, 0.12, color=AIR, width=1.3, fill=tint(AIR, 0.92))
    words(c, a, 3.65, "store $m$", AIR)
    flow(c, (a - 1.95, 3.65), (a - 1.02, 3.65), 0.2)
    flow(c, (a + 1.02, 3.65), (a + 1.95, 3.65), 0.12, source=False)
    lines(c, a - 1.8, 2.4, ["change of the store", "$=$ source $-$ loss"], step=0.5)
