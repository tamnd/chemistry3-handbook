"""P10, Chapter 1: the drawings of the first two sections. The drawer, the controls, the three rays, the tube with helium."""

import random

from _p10_fog import (
    ALPHA,
    BACK,
    BETA,
    COPPER,
    DAUGHTER,
    FILL,
    GAMMA,
    GLASS,
    GREY,
    INK,
    LAMP,
    MARK,
    METAL,
    MOTHER,
    PALE,
    SALT,
    WOOD,
    alpha_ball,
    beta_ball,
    blob,
    bold,
    box,
    card,
    cross,
    crust,
    hook,
    lamp,
    lead,
    lines,
    math,
    np,
    nucleus,
    page,
    plus,
    table,
    tint,
    wavy,
    way,
    words,
)
from chb.figlib import FULL, figure

PLATE = "#ECE9E1"                        # a developed plate where no ray came


@figure("p10-01-opening-cross-in-the-drawer", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Left, an open wooden drawer seen from above with a black wrapped plate in it. On the plate lies a copper cross, and a yellow crust of salt covers most of it. Right, the developed plate: a black patch with the outline of the crust, and in it a dark grey cross.")
def opening(c):
    """P10, Chapter 1, fig:fog-opening."""
    page(c, FULL, 3.1)
    box(c, 0.3, 1.0, 6.5, 7.0, fill=tint(WOOD, 0.45), color=WOOD, width=1.4, layer=BACK)
    box(c, 0.65, 1.35, 6.15, 6.65, fill=tint("#3B2C1C", 0.35), color=WOOD, width=0.9, layer=BACK)
    c.circle((3.4, 1.17), 0.11, color=INK, fill=METAL, width=0.7)
    box(c, 1.2, 1.8, 5.0, 6.2, fill="#26262A", color="#000000", width=0.8, layer=BACK)
    c.polygon(plus(3.1, 4.0, 3.4, 0.62), fill=tint(COPPER, 0.15), color="#7A3E1B", width=0.9, layer=FILL)
    c.polygon(blob(3.1, 4.0, 1.42, 1.42, 3), fill=SALT, color=SALT, width=0.8, opacity=0.62, layer=FILL)
    words(c, 3.4, 7.5, "in the dark drawer")
    way(c, (6.8, 4.0), (7.9, 4.0))
    words(c, 7.35, 4.45, "days")
    box(c, 8.2, 1.8, 12.0, 6.2, fill=PLATE, color=GREY, width=0.9)
    pts = blob(10.1, 4.0, 1.42, 1.42, 3)
    c.polygon(pts, fill="#17171A", color=None)
    inner = plus(10.1, 4.0, 2.62, 0.62)
    c.polygon(inner, fill="#6E6E74", color=None)
    words(c, 10.1, 7.5, "the plate, developed")
    for text, x, p in (("copper cross", 1.7, (3.0, 2.45)), ("crust of salt", 4.9, (3.95, 3.2))):
        lead(c, (x, 0.68), p)
        words(c, x, 0.42, text)
    for text, x, p in (("less black", 8.9, (10.0, 3.0)), ("black", 11.4, (10.95, 3.4))):
        lead(c, (x, 0.68), p)
        words(c, x, 0.42, text)


@figure("p10-01-three-views-first-decay", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. Left, a pale plate with a black patch. In the middle, a full disc with the letters Ra sends out a small packet of four balls with an arrow, and leaves an open ring with the letters Rn. Right, the equation of the decay of radium-226 with its two sums, 226 is 222 plus 4 and 88 is 86 plus 2.")
def three_views(c):
    """P10, Chapter 1, fig:fog-three-views."""
    page(c, FULL, 2.3)
    for x0, x1, head in ((0.1, 3.7, "what you can see"), (4.0, 8.6, "one nucleus"), (8.9, 13.36, "the equation")):
        card(c, x0, 0.75, x1, 5.7, color=PALE)
        words(c, (x0 + x1) / 2, 0.35, head)
    box(c, 0.6, 1.3, 3.2, 5.15, fill=PLATE, color=GREY, width=0.9)
    c.polygon(blob(1.9, 3.25, 0.85, 1.0, 5), fill="#17171A", color=None)
    nucleus(c, 5.0, 4.45, 0.55, "Ra")
    way(c, (5.0, 3.7), (5.0, 2.75), color=GREY)
    nucleus(c, 5.0, 2.0, 0.53, "Rn", new=True)
    way(c, (5.6, 2.4), (6.95, 3.3), color=ALPHA, width=2.0)
    alpha_ball(c, 7.3, 3.55, 0.17)
    words(c, 7.3, 4.15, "alpha", color=ALPHA)
    words(c, 11.13, 4.2, r"$^{226}_{\ 88}$Ra $\rightarrow$ $^{222}_{\ 86}$Rn $+$ $^{4}_{2}$He", size="large")
    words(c, 11.13, 2.75, "226 = 222 + 4")
    words(c, 11.13, 2.1, "88 = 86 + 2")


def star5(c, x, y, r, fill, color):
    pts = [((r if k % 2 == 0 else 0.45 * r) * math.cos(math.pi / 2 + k * math.pi / 5) + x, (r if k % 2 == 0 else 0.45 * r) * math.sin(math.pi / 2 + k * math.pi / 5) + y) for k in range(10)]
    c.polygon(pts, fill=fill, color=color, width=1.0, layer=FILL)


@figure("p10-01-the-drawer-and-the-sun", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two rows with four times: in the light, at once in the dark, after an hour, after days. The star on a ceiling has ten bright rays at once in the dark, three short ones after an hour and none after days. The salt has the same seven arrows at all four times.")
def drawer_and_sun(c):
    """P10, Chapter 1, fig:fog-drawer-and-sun."""
    page(c, FULL, 2.75)
    xs = (4.0, 6.75, 9.45, 12.0)
    box(c, 5.4, 0.15, 13.4, 6.2, fill="#E3E5EA", layer=BACK)
    for x, s in zip(xs, ("in the light", "dark, at once", "after an hour", "after days"), strict=True):
        words(c, x, 6.6, s)
    lines(c, 0.1, 4.85, ["the star", "on a ceiling"])
    lines(c, 0.1, 1.75, ["the salt", "of uranium"])
    c.segment((0.1, 3.05), (13.4, 3.05), color=GREY, width=0.7)
    lamp(c, 2.45, 5.55, 0.24)
    way(c, (2.85, 5.35), (3.3, 5.08), color=LAMP)
    for x, n, long in zip(xs, (10, 10, 10, 0), (0.42, 0.42, 0.13, 0), strict=True):
        star5(c, x, 4.45, 0.42, tint("#7FB77E", 0.15 if n and long > 0.3 else 0.6 if n else 0.92), "#3F7D4E")
        for k in range(n):
            t = math.pi / 2 + 2 * math.pi * (k + 0.5) / n
            a = 0.5
            c.segment((x + a * math.cos(t), 4.45 + a * math.sin(t)), (x + (a + long) * math.cos(t), 4.45 + (a + long) * math.sin(t)), color="#3F7D4E", width=1.8 if long > 0.3 else 1.0)
    for x in xs:
        crust(c, x, 1.0, 0.62, 0.3, 4, grains=16)
        for k in range(7):
            t = math.radians(20 + 140 * k / 6)
            way(c, (x + 0.75 * math.cos(t), 1.05 + 0.5 * math.sin(t)), (x + 1.15 * math.cos(t), 1.05 + 1.2 * math.sin(t)), color=INK, width=1.1)


@figure("p10-01-four-changes-one-result", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table with four rows. Light and time: old salts, year after year. Cold: radium in liquid air. The partners in the salt: the metal and eleven compounds. For these three the rays of the source are the same. What lies between: glass or thicker metal. The source gives the same, but less gets through.")
def four_changes(c):
    """P10, Chapter 1, fig:fog-four-changes."""
    page(c, FULL, 2.7)
    ys = table(c, (1.3, 5.0, 10.0), 6.5, ("The change", "How it was tried", "The source gave"), [
        ("light and time", "old salts, year after year", "the same"),
        ("cold", "radium in liquid air", "the same"),
        ("the partners in the salt", ("the metal and", "eleven compounds"), ("the same for each", "gram of uranium")),
        ("what lies between", ("glass, or a", "thicker metal"), ("the same, but less", "got through")),
    ], 1.5, first=1.1)
    a, b, d, e = ys
    lamp(c, 0.65, a, 0.2)
    c.rounded_rect(0.56, b - 0.3, 0.74, b + 0.5, 0.09, color=INK, width=0.9, fill="white", layer=FILL)
    c.circle((0.65, b - 0.38), 0.17, color=INK, fill="#3B82C4", width=0.9, layer=FILL)
    c.segment((0.65, b - 0.35), (0.65, b - 0.1), color="#3B82C4", width=2.0, layer=MARK)
    c.circle((0.48, d), 0.24, color=MOTHER, fill=MOTHER, width=0.9, layer=FILL)
    c.circle((0.88, d), 0.17, color=GREY, fill=tint(GREY, 0.6), width=0.9, layer=FILL)
    box(c, 0.6, e - 0.45, 0.74, e + 0.45, fill=tint(GLASS, 0.5), color=GLASS, width=0.9)
    way(c, (0.1, e), (0.55, e), width=1.8)
    way(c, (0.78, e), (1.18, e), width=0.8)
    for y in ys:
        hook(c, 9.62, y, 0.15)


@figure("p10-01-what-the-plate-can-say", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four squares of one plate after 1, 2, 3 and 4 days, each under the same three arrows. The number of black grains grows from 15 to 30, 45 and 60. The old grains stay in their places.")
def plate_can_say(c):
    """P10, Chapter 1, fig:fog-plate-can-say."""
    page(c, FULL, 2.2)
    rng, spots = random.Random(11), []
    while len(spots) < 60:
        p = (rng.uniform(0.12, 2.38), rng.uniform(0.12, 2.38))
        if all(math.hypot(p[0] - u, p[1] - v) > 0.2 for u, v in spots):
            spots.append(p)
    for k in range(4):
        x = 0.35 + 3.4 * k
        box(c, x, 1.15, x + 2.5, 3.65, fill=PLATE, color=GREY, width=0.9)
        for j, (u, v) in enumerate(spots[: 15 * (k + 1)]):
            new = j >= 15 * k
            c.circle((x + u, 1.15 + v), 0.075, color="#111111", fill="#111111" if new else "#4B4B50", width=0.4, layer=MARK)
        for u in (0.6, 1.25, 1.9):
            way(c, (x + u, 4.75), (x + u, 3.95), width=1.2)
        words(c, x + 1.25, 5.2, "day 1" if k == 0 else f"day {k + 1}")
        words(c, x + 1.25, 0.72, f"{15 * (k + 1)} grains")
        if k:
            words(c, x - 0.45, 2.4, "+", size="large")
    words(c, W2, 0.25, "each day adds 15, and no grain goes away")


W2 = 6.73


@figure("p10-01-check-which-control", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four trials from the side. Each has a plate below, black paper on it and salt on top. A stands under the Sun. B stands under the Sun with a glass pane between salt and paper. C lies in a closed box in a drawer. D stands under the Sun with a coin between salt and paper.")
def check_control(c):
    """P10, Chapter 1, fig:fog-check-control."""
    page(c, FULL, 2.6)
    for k, (name, what) in enumerate((("A", "nothing between"), ("B", "a pane of glass"), ("C", "a drawer, no Sun"), ("D", "a coin between"))):
        x = 1.75 + 3.32 * k
        words(c, x, 6.2, bold(name), size="large")
        box(c, x - 1.15, 1.5, x + 1.15, 1.85, fill="#D8D3C4", color=GREY, width=0.8)
        c.path([(x - 1.25, 1.42), (x - 1.25, 1.95), (x + 1.25, 1.95), (x + 1.25, 1.42)], closed=True, color="#111111", width=2.2)
        y = 2.02
        if name == "B":
            box(c, x - 1.0, y, x + 1.0, y + 0.18, fill=tint(GLASS, 0.6), color=GLASS, width=0.9)
            y += 0.22
        if name == "D":
            box(c, x - 0.5, y, x + 0.5, y + 0.16, fill=tint(METAL, 0.35), color=INK, width=0.8)
            y += 0.18
        top = [(x - 0.85 + 1.7 * s, y + 0.38 * math.sin(math.pi * s) ** 0.6 + 0.05 * math.sin(17 * s)) for s in np.linspace(0.001, 0.999, 40)]
        c.polygon([(x - 0.85, y), *top, (x + 0.85, y)], fill=tint(SALT, 0.35), color="#8A7A14", width=0.8, layer=FILL)
        if name == "C":
            box(c, x - 1.5, 1.15, x + 1.5, 3.3, fill=tint(WOOD, 0.8), color=WOOD, width=2.0, layer=BACK)
            c.circle((x, 3.05), 0.1, color=INK, fill=METAL, width=0.7)
            words(c, x, 4.9, "dark")
        else:
            lamp(c, x, 4.9, 0.28)
            way(c, (x, 4.2), (x, 3.3), color=LAMP, width=1.2)
        words(c, x, 0.65, what)
        words(c, x, 0.2, "a picture came", color=GREY, size="footnotesize")
    words(c, 0.55, 2.95, "salt")
    lead(c, (0.8, 2.8), (1.3, 2.3))
    words(c, 2.85, 2.95, "plate in paper")
    lead(c, (2.8, 2.75), (2.75, 2.0))


@figure("p10-01-three-rays-in-a-magnet", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="A block of lead with a hole holds a source. Three rays leave upwards into a field that points at the reader. The gamma ray goes straight up as a wave. The alpha ray bends a little to the right. The beta ray turns sharply to the left in an arc.")
def magnet(c):
    """P10, Chapter 1, fig:fog-magnet."""
    page(c, FULL, 3.0)
    x0 = 6.4
    box(c, 2.2, 1.75, 11.3, 7.2, fill="#F1F3F6", color=PALE, width=0.8, layer=BACK)
    for i in range(9):
        for j in range(5):
            x, y = 2.75 + 1.0 * i, 2.35 + 1.08 * j
            if (i, j) in ((2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (2, 1), (4, 2)):
                continue
            c.circle((x, y), 0.1, color="#9AA3AF", fill="white", width=0.8, layer=BACK)
            c.circle((x, y), 0.03, color=None, fill="#9AA3AF", layer=BACK)
    box(c, x0 - 0.9, 0.25, x0 - 0.13, 1.7, fill=tint(METAL, 0.35), color=INK, width=0.9)
    box(c, x0 + 0.13, 0.25, x0 + 0.9, 1.7, fill=tint(METAL, 0.35), color=INK, width=0.9)
    box(c, x0 - 0.9, 0.12, x0 + 0.9, 0.45, fill=tint(METAL, 0.35), color=INK, width=0.9)
    c.circle((x0, 0.58), 0.1, color=INK, fill=SALT, width=0.8, layer=MARK)
    c.segment((x0, 0.75), (x0, 1.75), color=GAMMA, width=1.5)
    wavy(c, (x0, 1.75), (x0, 6.85), width=1.7)
    r = 13.0
    t = np.linspace(0, math.asin(5.0 / r), 40)
    pts = [(x0 + r * (1 - math.cos(u)), 1.75 + r * math.sin(u)) for u in t]
    c.path([(x0 + 0.08, 0.75), *[(u + 0.08 * max(0, 1 - (v - 1.75) / 1.5), v) for u, v in pts]], color=ALPHA, width=2.4)
    way(c, pts[-2], pts[-1], color=ALPHA, width=2.4)
    r = 1.6
    t = np.linspace(0, math.radians(172), 50)
    pts = [(x0 - 0.08 - r * (1 - math.cos(u)), 1.75 + r * math.sin(u)) for u in t]
    c.path([(x0 - 0.08, 0.75), *pts], color=BETA, width=2.0)
    way(c, pts[-7], pts[-1], color=BETA, width=2.0)
    words(c, 7.75, 6.55, r"alpha, $\alpha$", pos="right", color=ALPHA)
    words(c, 6.1, 6.55, r"gamma, $\gamma$", pos="left", color=GAMMA)
    words(c, 4.8, 3.78, r"beta, $\beta$", color=BETA)
    lines(c, 11.45, 5.2, ["the field", "points", "at you"])
    lines(c, 7.5, 1.15, ["a source in a", "block of lead"])


ROWS = ((r"alpha", ALPHA), (r"beta", BETA), (r"gamma", GAMMA))


@figure("p10-01-sort-the-ray", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three rays go from left to right towards three gates: a sheet of paper, a sheet of aluminium and a block of lead. The alpha ray ends in the paper. The beta ray goes through the paper and ends in the aluminium. The gamma ray goes through both and comes out of the lead thin and pale.")
def sort_the_ray(c):
    """P10, Chapter 1, fig:fog-sort: the still picture of interactive/sort-the-ray."""
    page(c, FULL, 2.6)
    gates = ((4.0, 4.12, "paper", "#FFFFFF", GREY), (6.9, 7.25, "aluminium", "#D5DAE1", METAL), (9.9, 11.1, "lead", "#8D949F", "#4B5563"))
    for a, b, name, fill, edge in gates:
        box(c, a, 0.4, b, 5.5, fill=fill, color=edge, width=1.0, layer=BACK)
        words(c, (a + b) / 2, 5.95, name)
    for k, (name, hue) in enumerate(ROWS):
        y = 4.7 - 1.75 * k
        words(c, 0.15, y, name + (r", $\alpha$", r", $\beta$", r", $\gamma$")[k], pos="right", color=hue)
        if k == 0:
            c.segment((1.9, y), (4.0, y), color=hue, width=2.8)
            cross(c, 4.06, y, 0.16, color=hue)
            words(c, 4.4, y, "ends here", pos="right")
        elif k == 1:
            c.segment((1.9, y), (7.05, y), color=hue, width=2.0)
            cross(c, 7.05, y, 0.16, color=hue)
            words(c, 7.45, y, "ends here", pos="right")
        else:
            wavy(c, (1.9, y), (10.0, y), color=hue, width=2.2, tip=False)
            wavy(c, (10.0, y), (11.1, y), color=hue, width=1.4, tip=False, step=0.27)
            wavy(c, (11.1, y), (13.3, y), color=hue, width=0.8)
            words(c, 12.2, y - 0.5, "a part is left")


@figure("p10-01-helium-in-the-tube", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="An inner glass tube with a thin wall holds the gas of radium as dots. Small packets of four balls fly through the wall into an outer glass vessel. At the top of the outer vessel two wires lead a current through the space, and it glows. A label says light of helium.")
def helium_tube(c):
    """P10, Chapter 1, fig:fog-helium."""
    page(c, FULL, 3.0)
    x = 6.4
    c.rounded_rect(x - 0.42, 4.6, x + 0.42, 7.2, 0.2, color=GLASS, width=2.6, fill="#F7E3B5", layer=BACK)
    c.rounded_rect(x - 1.9, 0.6, x + 1.9, 5.3, 0.5, color=GLASS, width=2.6, fill="#F4F8FB", layer=BACK)
    box(c, x - 0.375, 5.2, x + 0.375, 5.42, fill="#F7E3B5", layer=BACK)
    c.rounded_rect(x - 0.55, 0.95, x + 0.55, 4.3, 0.3, color=GLASS, width=0.9, fill="#E6F0EC", layer=FILL)
    rng, spots = random.Random(8), []
    while len(spots) < 22:
        p = (rng.uniform(x - 0.42, x + 0.42), rng.uniform(1.15, 4.1))
        if all(math.hypot(p[0] - u, p[1] - v) > 0.24 for u, v in spots):
            spots.append(p)
            c.circle(p, 0.07, color=DAUGHTER, fill=DAUGHTER, width=0.4, layer=MARK)
    for y, s in ((1.6, 1), (2.5, -1), (3.3, 1), (3.9, -1)):
        way(c, (x + s * 0.4, y), (x + s * 1.2, y + 0.12), color=ALPHA, width=1.7)
        alpha_ball(c, x + s * 1.48, y + 0.15, 0.09)
    for y in (5.55, 6.95):
        c.path([(x + 0.12, y), (x + 1.7, y)], color=INK, width=1.4, layer=MARK)
        c.circle((x + 0.1, y), 0.09, color=INK, fill=INK, width=0.5, layer=MARK)
    words(c, x + 1.85, 6.25, "a current", pos="right")
    for dy in (0.0, 0.4):
        for s in (-1,):
            wavy(c, (x + s * 0.55, 6.0 + dy), (x + s * 1.75, 6.05 + dy), color=LAMP, width=1.2, amp=0.06, step=0.28)
    words(c, x - 1.95, 6.25, "light of helium", pos="left")
    lines(c, 1.0, 3.4, ["the gas", "from radium"])
    lead(c, (3.0, 3.15), (x - 0.25, 2.95))
    lines(c, 9.3, 3.3, ["alpha particles", "go through", "the thin wall"])
    lead(c, (9.2, 3.0), (x + 1.65, 1.8))
    lines(c, 9.3, 1.3, ["the outer vessel,", "empty at first"])
    lead(c, (9.2, 1.1), (x + 1.95, 1.0))


@figure("p10-01-mass-and-charge", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table of five kinds of radiation. Alpha is a helium nucleus with mass 4.0015 and charge plus 2. Beta is an electron with mass 0.00055 and charge minus 1. The positron has the mass 0.00055 and charge plus 1. Gamma is a photon with mass 0 and charge 0. The neutron has mass 1.0087 and charge 0.")
def mass_and_charge(c):
    """P10, Chapter 1, fig:fog-mass-and-charge."""
    page(c, FULL, 2.7)
    ys = table(c, (1.5, 4.7, 9.4, 11.9), 6.5, ("The ray", "What it is", "Mass", "Charge"), [
        (r"alpha, $\alpha$", "a nucleus of helium", "4.0015", "$+2$"),
        (r"beta, $\beta$", "an electron", "0.00055", "$-1$"),
        (r"positron, $\beta^{+}$", "an electron, but positive", "0.00055", "$+1$"),
        (r"gamma, $\gamma$", "a photon", "0", "0"),
        (r"neutron, n", "a part of many nuclei", "1.0087", "0"),
    ], 1.18, first=1.05)
    alpha_ball(c, 0.7, ys[0], 0.17)
    beta_ball(c, 0.7, ys[1], 0.1)
    c.circle((0.7, ys[2]), 0.1, color=BETA, fill="white", width=1.5, layer=MARK)
    wavy(c, (0.2, ys[3]), (1.2, ys[3]), width=1.5)
    c.circle((0.7, ys[4]), 0.17, color=GREY, fill=tint(GREY, 0.7), width=1.0, layer=MARK)


@figure("p10-01-check-name-the-ray", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table with four rays A to D and three tests. A: paper stops it, and in the field it bends slightly to the right. B: it goes through paper, aluminium stops it, and it bends sharply to the left. C: it goes through paper and aluminium and flies on straight. D: as B, but it bends sharply to the right.")
def check_ray(c):
    """P10, Chapter 1, fig:fog-check-ray."""
    page(c, FULL, 2.7)
    ys = table(c, (0.4, 1.7, 5.2, 8.9), 6.5, ("", "Paper", "Aluminium", "In the field"), [
        (bold("A"), "stops it", "not tried", ""),
        (bold("B"), "lets it through", "stops it", ""),
        (bold("C"), "lets it through", "lets it through", ""),
        (bold("D"), "lets it through", "stops it", ""),
    ], 1.48, first=1.15)
    for y, bend, text in zip(ys, (0.18, -1, 0, 1), ("slightly right", "sharply left", "straight", "sharply right"), strict=True):
        x, low = 9.75, y - 0.6
        if bend == 0:
            way(c, (x, low), (x, y + 0.62), width=1.8)
        else:
            r, end = (4.0, math.asin(1.2 / 4.0)) if abs(bend) < 1 else (0.42, math.radians(170))
            s = 1 if bend > 0 else -1
            pts = [(x + s * r * (1 - math.cos(u)), low + (0 if r > 1 else 0.3) + r * math.sin(u)) for u in np.linspace(0, end, 40)]
            c.path([(x, low), *pts], color=INK, width=1.8)
            way(c, pts[-10], pts[-1], width=1.8)
        words(c, 11.0, y, text, pos="right")
