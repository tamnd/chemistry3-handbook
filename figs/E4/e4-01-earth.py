"""E4, Chapter 1: the figures of the opening and of the first two sections. The cut Earth, the hole, the densities, the waves, the tops."""

import random

from _e4_01 import (
    AIR,
    BACK,
    CORE,
    CRUST,
    EARTH,
    FILL,
    GREY,
    INNER,
    IRON,
    MARK,
    MEAN,
    MELT,
    PALE,
    ROCK,
    STONE,
    TURN,
    WRONG,
    arrow,
    blob,
    card,
    curve,
    dot,
    iron_of_core,
    lead,
    left,
    mark,
    math,
    page,
    planet,
    plot,
    rect,
    says,
    tint,
    turning,
    two_parts,
    words,
)
from chb.figlib import FULL, figure

Q = CORE / EARTH


@figure("e4-01-opening-earth-cut-open", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, a round cut through the Earth to scale: a thin line for the crust, a wide green mantle, a violet outer core and a small darker inner core. Right, three bars of the same length for crust, mantle and core. Violet marks the iron: 5.6 percent, 6.3 percent and 87.5 percent.")
def opening(c):
    """E4, Chapter 1, fig:wtc-opening."""
    page(c, FULL, 3.0)
    x, y, r = 3.35, 3.85, 3.2
    planet(c, x, y, r, Q, INNER / EARTH)
    words(c, x, y + 2.45, "mantle")
    words(c, x, y + 1.2, "outer core")
    words(c, x, y, "inner", colour="#ffffff", line=0.36)
    words(c, x, 0.25, "crust: the line around it")
    x0, x1 = 7.6, 13.3
    left(c, x0, 7.2, "iron in 100 kg of each part")
    for yy, name, w, where, rest in ((5.75, "crust", 5.63, "from samples", 0), (3.75, "mantle", 6.30, "from samples", 0),
                                     (1.75, "core", iron_of_core(0.325), "from a sum", 5.75)):
        left(c, x0, yy + 0.55, name)
        words(c, x1, yy + 0.55, where, pos="left", colour="mutedtext", gap=0)
        rect(c, x0, yy - 0.3, x1, yy + 0.3, colour=GREY, width=0.8, fill=tint(ROCK, 0.8) if not rest else tint(GREY, 0.85), layer=BACK)
        a = x0 + (x1 - x0) * w / 100
        rect(c, x0, yy - 0.3, a, yy + 0.3, colour=IRON, width=0.8, fill=tint(IRON, 0.45), layer=FILL)
        if rest:
            words(c, (x0 + a) / 2, yy, f"{w:.1f}")
            b = a + (x1 - x0) * rest / 100
            rect(c, a, yy - 0.3, b, yy + 0.3, colour=IRON, width=0.8, fill=tint(IRON, 0.75), layer=FILL)
            words(c, 10.9, yy - 0.95, "nickel 5.8", pos="left", gap=0)
            lead(c, (10.95, yy - 0.8), ((a + b) / 2, yy - 0.33))
            words(c, x1, yy - 0.95, "open 6.7", pos="left", gap=0)
            lead(c, (12.9, yy - 0.72), ((b + x1) / 2, yy - 0.33))
        else:
            left(c, a + 0.15, yy, f"{w:.1f}")


def meteorite(c, x, y, r, rng):
    """The cut face of an iron meteorite with its crossed bands."""
    pts = blob(x, y, r, 0.86 * r, rng, 0.05)
    c.polygon(pts, fill="#C9CCD2", color="#4B5563", width=1.4, layer=BACK)

    def width_at(px, py, t):
        """How far a line from (px, py) with the angle t stays inside."""
        inside = [s for s in (i * r / 60 for i in range(-75, 76)) if math.hypot((px + s * math.cos(t) - x) / r, (py + s * math.sin(t) - y) / (0.86 * r)) < 0.9]
        return (min(inside), max(inside)) if len(inside) > 8 else None

    for t in (0.12, 0.12 + math.pi / 3, 0.12 + 2 * math.pi / 3):
        for d in (-0.72, -0.42, -0.1, 0.2, 0.55, 0.8):
            d += rng.uniform(-0.06, 0.06)
            px, py = x - d * r * math.sin(t), y + d * r * math.cos(t)
            span = width_at(px, py, t)
            if span:
                a, b = span
                cut = rng.uniform(0, 0.35) * (b - a)
                a, b = (a + cut, b) if rng.random() < 0.5 else (a, b - cut)
                c.segment((px + a * math.cos(t), py + a * math.sin(t)), (px + b * math.cos(t), py + b * math.sin(t)),
                          color=rng.choice(("#8D939E", "#A9AEB7", "#EEF0F3")), width=rng.uniform(2.2, 4.0), layer=FILL)


@figure("e4-01-three-views-iron", size=(FULL, 2.35), aspect="auto", kind="three-views",
        alt="Three panels. Left, the cut face of an iron meteorite, grey with bands that cross in three directions. In the middle, violet balls close together in rows, and a few of them are green for nickel. Right, a bar of 326.8 kilograms of iron that is split into a small green part in the rocks and a large violet part in the core.")
def three_views(c):
    """E4, Chapter 1, fig:wtc-three-views."""
    page(c, FULL, 2.35)
    for x0, x1, head in ((0.1, 4.3, "what you can see"), (4.6, 8.8, "its atoms"), (9.1, 13.4, "the balance")):
        card(c, x0, 0.75, x1, 5.8, colour=PALE)
        words(c, (x0 + x1) / 2, 0.35, head)
    meteorite(c, 2.2, 3.3, 1.75, random.Random(4))
    r = 0.31
    nickel = {(1, 2), (4, 4), (2, 5)}
    for j in range(7):
        for i in range(6 if j % 2 == 0 else 5):
            x, y = 5.15 + (2 * i + j % 2) * r, 1.95 + j * r * math.sqrt(3)
            colour = "#1F8A70" if (i, j) in nickel else IRON
            c.circle((x, y), r, fill=tint(colour, 0.35), color=colour, width=0.9)
    words(c, 6.7, 1.15, "violet iron, green nickel")
    words(c, 11.25, 5.35, "1000 kg of Earth have")
    x0, x1 = 9.4, 13.1
    rect(c, x0, 4.15, x1, 4.85, colour=IRON, fill=tint(IRON, 0.6), layer=FILL)
    words(c, 11.25, 4.5, "326.8 kg of iron")
    cut = x0 + (x1 - x0) * 42.5 / 326.8
    rect(c, x0, 2.4, cut, 3.1, colour=ROCK, fill=tint(ROCK, 0.6), layer=FILL)
    rect(c, cut, 2.4, x1, 3.1, colour=IRON, fill=tint(IRON, 0.45), layer=FILL)
    for u, v in ((x0, x0), (x1, x1)):
        c.segment((u, 4.12), (v, 3.13), color=GREY, width=0.7, dash="dashed")
    words(c, (cut + x1) / 2, 2.75, "284.3 kg")
    words(c, (cut + x1) / 2, 2.0, "in the core")
    left(c, x0, 1.35, "42.5 kg in the rocks", colour=ROCK)
    lead(c, (x0 + 0.25, 1.6), (x0 + 0.25, 2.37))


@figure("e4-01-the-deepest-hole", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Left, a tall narrow column from the surface to the centre of the Earth, 6371 kilometres, with a green mantle and a violet core. The hole is a tiny scratch at its top. Right, the uppermost 50 kilometres one hundred times larger, with the hole as a thin line that ends at 12.3 kilometres and a dashed line at 7 kilometres.")
def hole(c):
    """E4, Chapter 1, fig:wtc-deepest-hole."""
    page(c, FULL, 3.2)
    top, high = 7.0, 6.4
    km = high / EARTH

    def deep(d, scale=1):
        return top - d * km * scale

    rect(c, 2.6, deep(EARTH - CORE), 4.0, top, colour=ROCK, fill=tint(ROCK, 0.72), layer=BACK)
    rect(c, 2.6, deep(EARTH), 4.0, deep(EARTH - CORE), colour=IRON, fill=tint(IRON, 0.45), layer=BACK)
    rect(c, 2.6, deep(EARTH), 4.0, deep(EARTH - INNER), colour=IRON, fill=tint(IRON, 0.15), layer=FILL)
    for d, s in ((0, "0 km"), (EARTH - CORE, "2890 km"), (EARTH, "6371 km")):
        words(c, 2.5, deep(d), s, pos="left")
    words(c, 3.3, deep(1445), "mantle")
    words(c, 3.3, deep(4000), "core")
    words(c, 3.3, 7.5, "the whole way")
    c.segment((3.3, top), (3.3, deep(12.262)), color=WRONG, width=2.6, layer=MARK)
    x0, x1 = 7.6, 12.0
    bottom = deep(50, 100)
    rect(c, x0, bottom, x1, top, colour=CRUST, fill=tint(CRUST, 0.75), layer=BACK)
    for u, v in (((4.02, top), (x0, top)), ((4.02, deep(50)), (x0, bottom))):
        c.segment(u, v, color=GREY, width=0.7, dash="dashed")
    c.segment((x0, deep(7, 100)), (x1, deep(7, 100)), color=AIR, width=1.2, dash="dashed")
    c.segment((9.0, top), (9.0, deep(12.262, 100)), color=WRONG, width=2.6, layer=MARK)
    left(c, 9.2, deep(12.262, 100), "12.3 km, the end")
    left(c, 9.2, deep(3.3, 100), "the hole", colour=WRONG)
    for d in (0, 10, 20, 30, 40, 50):
        c.segment((x1, deep(d, 100)), (x1 + 0.1, deep(d, 100)), width=0.8)
        left(c, x1 + 0.2, deep(d, 100), f"{d} km")
    words(c, 9.8, deep(27, 100), ["no drill has", "ever been here"], colour="mutedtext")
    words(c, 9.8, 7.5, "the uppermost 50 km, 100 times larger")
    words(c, 9.8, bottom - 0.45, "blue: the border that the waves had shown", colour=AIR)


@figure("e4-01-densities-side-by-side", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Five bars. Granite 2700, basalt 2900, olivine 3220, the whole Earth 5513 and iron 7870 kilograms in a cubic metre. The bar of the Earth lies between the stones and the iron.")
def densities(c):
    """E4, Chapter 1, fig:wtc-densities."""
    page(c, FULL, 2.6)
    olivine, iron = 140.69 / 43.65 * 1000, 55.845 / 7.092 * 1000
    assert abs(olivine - 3223) < 1 and abs(iron - 7874) < 2
    x0, x1 = 3.4, 12.2
    for i, (name, v, colour, how) in enumerate((("granite", 2700, STONE, "2700"), ("basalt", 2900, STONE, "2900"), ("olivine, a crystal", olivine, ROCK, "3220"),
                                               ("the whole Earth", MEAN, MELT, "5513"), ("iron", iron, IRON, "7870"))):
        y = 5.75 - i * 0.98
        words(c, x0 - 0.15, y, name, pos="left", gap=0)
        rect(c, x0, y - 0.32, x0 + (x1 - x0) * v / 8500, y + 0.32, colour=colour, fill=tint(colour, 0.5), layer=FILL)
        left(c, x0 + (x1 - x0) * v / 8500 + 0.15, y, how)
    c.segment((x0, 1.35), (x0, 6.2), width=1.0)
    left(c, x0, 0.75, "density in kg/m³, at the surface or as a mean", colour="mutedtext")


def tilted(c, x, y, r, colour, text):
    c.circle((x, y), r, fill=tint(colour, 0.7), color=colour, width=1.4, layer=BACK)
    words(c, x, y, text)


@figure("e4-01-check-which-planet-is-hollow", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three balls A, B and C, drawn to scale, with their numbers. A: 2.0 times ten to the 24 kilograms, 4500 kilometres. B: 2.9 times ten to the 24 kilograms, 6200 kilometres. C: 0.6 times ten to the 24 kilograms, 4200 kilometres.")
def check_hollow(c):
    """E4, Chapter 1, fig:wtc-check-hollow."""
    page(c, FULL, 2.5)
    for x, name, m, r in ((3.9, "A", "2.0", 4500), (7.9, "B", "2.9", 6200), (11.9, "C", "0.6", 4200)):
        tilted(c, x, 4.35, r / 6200 * 1.75, STONE, name)
        words(c, x, 1.75, m + r" $\times\ 10^{24}$ kg")
        words(c, x, 1.05, f"{r} km")
    left(c, 0.1, 1.75, "mass")
    left(c, 0.1, 1.05, "radius")
    c.segment((0.1, 1.4), (13.5, 1.4), color=PALE, width=0.8)
    c.segment((0.1, 2.12), (13.5, 2.12), color=PALE, width=0.8)
    says(c, 13.35, 0.35, "invented")


def bend(p, q, r, n=40):
    """A bent line from p over the control point q to r."""
    return [tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * d for a, b, d in zip(p, q, r, strict=True)) for t in (i / n for i in range(n + 1))]


@figure("e4-01-waves-that-bend", size=(FULL, 3.15), aspect="auto", kind="drawing",
        alt="A cut through the Earth with an earthquake at the top. On the right half, blue lines of P waves go through the mantle, and others enter the violet core, bend at its border and come out below. On the left half, red lines of S waves go through the mantle, and those that meet the core end there.")
def waves(c):
    """E4, Chapter 1, fig:wtc-waves."""
    page(c, FULL, 3.15)
    x, y, r = 6.85, 3.95, 3.45
    planet(c, x, y, r, Q, INNER / EARTH, stone=0.86, metal=0.7)

    def on(deg, part=1.0):
        t = math.radians(90 - deg)
        return x + part * r * math.cos(t), y + part * r * math.sin(t)

    source = on(0)
    for end, dip in ((38, 0.80), (70, 0.66), (96, 0.585)):
        for side, colour in ((1, AIR), (-1, WRONG)):
            c.path(bend(source, on(side * end / 2, 2 * dip - math.cos(math.radians(end / 2))), on(side * end)), color=colour, width=1.7, arrow="->")
    for enter, leave in ((36, 112), (22, 137)):
        out = enter + leave
        p, q = on(enter, Q), on(leave, Q)
        c.path(bend(source, on(0.55 * enter, 0.79), p), color=AIR, width=1.7)
        c.path([p, q], color=AIR, width=1.7)
        c.path(bend(q, on(out - 0.55 * enter, 0.79), on(out)), color=AIR, width=1.7, arrow="->")
        s = on(-enter, Q)
        c.path(bend(source, on(-0.55 * enter, 0.79), s), color=WRONG, width=1.7)
        c.segment((s[0] - 0.13, s[1]), (s[0] + 0.13, s[1]), color=WRONG, width=3.0, layer=MARK)
    star = [(source[0] + (0.26 if i % 2 == 0 else 0.11) * math.sin(i * math.pi / 5), source[1] + (0.26 if i % 2 == 0 else 0.11) * math.cos(i * math.pi / 5)) for i in range(10)]
    c.polygon(star, fill=MELT, color=MELT, width=0.6, layer=MARK)
    words(c, 9.1, 7.65, "earthquake")
    lead(c, (8.15, 7.6), (7.15, 7.45))
    left(c, 10.75, 5.9, "P waves:", colour=AIR)
    left(c, 10.75, 5.45, "push and pull", colour=AIR)
    left(c, 10.75, 1.6, "through solid", colour=AIR)
    left(c, 10.75, 1.15, "and liquid", colour=AIR)
    left(c, 0.1, 5.9, "S waves:", colour=WRONG)
    left(c, 0.1, 5.45, "to the side", colour=WRONG)
    left(c, 0.1, 1.6, ["through solid", "only"], colour=WRONG)
    words(c, x - 1.05, y - 0.85, ["liquid", "core{}"])
    says(c, 13.35, 0.25, "drawn, not computed")


def turn_arrow(c, x, y, rx, ry, a0, a1, colour, width):
    pts = [(x + rx * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a))) for a in (a0 + (a1 - a0) * i / 40 for i in range(41))]
    c.path(pts, color=colour, width=width, arrow="->", layer=MARK)


@figure("e4-01-two-tops", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two balls of the same size on an axis. The left one is of one green material, and a short arrow shows that it turns slowly; its number is 0.4. The right one is pale outside with a violet heavy centre, and a longer arrow shows that it turns faster; its number is 0.3307. The same push arrow runs along the front of both.")
def two_tops(c):
    """E4, Chapter 1, fig:wtc-two-tops."""
    page(c, FULL, 2.7)
    for x, core, name, k in ((3.5, None, "the same all through", "0.4"), (10.2, Q, "heavy in the middle", "0.3307")):
        c.segment((x, 1.45), (x, 5.95), color=GREY, width=1.4, layer=BACK)
        planet(c, x, 3.65, 1.75, core, stone=0.55 if core is None else 0.82, metal=0.3)
        arrow(c, (x - 1.9, 2.3), (x + 0.75, 2.3), colour=MELT, width=2.6, layer=MARK)       # along the front, not at the axis
        words(c, x - 2.45, 2.3, "push", colour=MELT)
        turn_arrow(c, x, 5.85, 0.95, 0.36, 200, 200 + (145 if core else 145 * TURN / 0.4), AIR, 2.0)
        words(c, x, 6.45, name)
        words(c, x, 0.95, f"$k = {k}$")
    left(c, 4.65, 5.65, "slower", colour=AIR)
    left(c, 11.35, 5.65, "faster", colour=AIR)
    words(c, 6.85, 0.3, "same mass, same size, same push", colour="mutedtext")


@figure("e4-01-a-heavy-middle", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The turning number on the upright axis falls in a straight line from 0.4 to 0.26, while the share of the mass in the core grows from 16 to 60 percent. A dashed line at 0.3307 meets the model at 37 percent. A filled dot at 32.5 percent shows the measured Earth, a little below the model.")
def heavy_middle(c):
    """E4, Chapter 1, fig:wtc-heavy-middle."""
    page(c, FULL, 2.9)
    at = plot(c, (1.7, 1.35, 9.2, 6.3), (10, 62), (0.24, 0.42), (20, 30, 40, 50, 60), (0.25, 0.30, 0.35, 0.40), "share of the mass in the core, in percent",
              "turning number $k$", grid=True, ytick=lambda v: f"{v:.2f}")
    even = 100 * Q**3
    curve(c, at, lambda x: turning(x / 100, Q), even, 60, colour=IRON, width=2.0)
    c.segment(at(10, TURN), at(62, TURN), color=MELT, width=1.1, dash="dashed")
    found = 100 * two_parts(TURN, Q)[1] * Q**3
    assert abs(found - 37.0) < 0.05
    mark(c, *at(found, TURN), colour=IRON)
    dot(c, *at(32.5, TURN), colour="ink")
    mark(c, *at(even, 0.4), colour=ROCK)
    left(c, at(even, 0)[0] + 0.25, at(0, 0.409)[1], "the same all through", colour=ROCK)
    words(c, *at(52, 0.301), "model", colour=IRON)
    left(c, 9.75, at(0, TURN)[1] + 0.35, "the Earth turns", colour=MELT)
    left(c, 9.75, at(0, TURN)[1] - 0.1, "with 0.3307", colour=MELT)
    left(c, 9.75, 2.5, ["dot: measured, 32.5", "square: this model,", "37.0"])
    says(c, 13.35, 0.3, "model with two parts")


@figure("e4-01-two-shells-two-equations", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Left, four boxes with the measured numbers: mass, radius, radius of the core, turning number. In the middle, two sums: the mass is core plus mantle, and the turning is core plus mantle with the distance squared. Right, two results: mantle 4150 and core 12,500 kilograms in a cubic metre.")
def two_equations(c):
    """E4, Chapter 1, fig:wtc-two-equations."""
    page(c, FULL, 2.9)
    words(c, 1.75, 7.0, "four numbers go in")
    for i, (sym, val) in enumerate((("$M$", "the mass"), ("$R$", "the radius"), ("$a$", "the core's radius"), ("$k$", "the turning"))):
        y = 6.05 - 1.4 * i
        card(c, 0.1, y - 0.45, 3.5, y + 0.45, colour=AIR)
        words(c, 0.5, y, sym, colour=AIR)
        left(c, 0.85, y, val)
    words(c, 6.9, 7.0, "two sums")
    for y, head, power, sym in ((5.1, "all the mass", 3, "$M$"), (2.4, "all the turning", 5, "$k$")):
        card(c, 4.55, y - 1.15, 9.25, y + 1.15, head, colour=GREY)
        planet(c, 5.4, y - 0.2, 0.62, Q)
        left(c, 6.25, y, "core")
        words(c, 8.4, y, f"$q^{power}$", colour=IRON)
        left(c, 6.25, y - 0.55, "mantle")
        words(c, 8.4, y - 0.55, f"$1 - q^{power}$", colour=ROCK)
    for y in (5.4, 3.75, 2.2):
        arrow(c, (3.6, y), (4.45, y), colour=AIR)
    for y in (5.1, 2.4):
        arrow(c, (9.35, y), (10.15, y), colour=GREY)
    words(c, 11.9, 7.0, "two densities come out")
    s, k = two_parts(TURN, Q)
    assert round(s * MEAN, -1) == 4150 and round(k * MEAN, -2) == 12500
    card(c, 10.25, 3.95, 13.35, 6.25, "mantle", colour=ROCK, share=0.85)
    words(c, 11.8, 4.95, "4150 kg/m³")
    card(c, 10.25, 1.25, 13.35, 3.55, "core", colour=IRON, share=0.8)
    words(c, 11.8, 2.25, "12,500 kg/m³")
    says(c, 13.35, 0.4, "computed with one density for each part")


@figure("e4-01-check-which-number-fits", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="Three cut balls of the same size. A has a large middle that is only a little darker than the rest. B has one colour all through. C is pale and has a small, dark middle.")
def check_number(c):
    """E4, Chapter 1, fig:wtc-check-number."""
    page(c, FULL, 2.25)
    for x, name, core, out, inside in ((2.4, "A", 0.66, 0.68, 0.42), (6.85, "B", None, 0.58, 0), (11.3, "C", 0.36, 0.8, 0.0)):
        c.circle((x, 3.35), 1.8, fill=tint(IRON, out), color=IRON, width=1.2, layer=BACK)
        if core:
            c.circle((x, 3.35), 1.8 * core, fill=tint(IRON, inside), color=IRON, width=0.8, layer=FILL)
        words(c, x, 0.95, name)
    words(c, 5.6, 0.3, "same mass and size; darker is denser", colour="mutedtext")
    says(c, 13.35, 0.3, "invented")

