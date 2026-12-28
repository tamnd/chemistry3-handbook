"""M3, Chapter 8: the opening, the moments of atoms, their order and the heat against it."""

import math

from _m3 import CERAMIC, GREY, LINE, PULL, arrow, curve, dot, mark, page, panel, plot, rect, says, words
from _m3_08 import COBALT, CURIE, DOWN, FERRITE, IRON, KB, MU0, NEO, UP, moment, order
from _micro import cells, grains, middle, starts

from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

ND = r"Nd\textsubscript{2}Fe\textsubscript{14}B"
SM = r"SmCo\textsubscript{5}"


def cube(c, x, y, s, colour, d=0.32):
    """A cube with its front square at (x, y) and the edge s."""
    a, b = s * d * 1.1, s * d * 0.8
    c.polygon([(x, y + s), (x + a, y + s + b), (x + s + a, y + s + b), (x + s, y + s)], fill=tint(colour, 0.7), color=colour, width=1.2)
    c.polygon([(x + s, y), (x + s + a, y + b), (x + s + a, y + s + b), (x + s, y + s)], fill=tint(colour, 0.35), color=colour, width=1.2)
    rect(c, x, y, x + s, y + s, colour=colour, width=1.2, fill=tint(colour, 0.82))


def speaker(c, x, y, s, magnet="#FFFFFF"):
    """A small speaker, cut in the middle, with its axis at x and its back at y. s is its half width."""
    iron, k = tint(LINE, 0.55), s / 2.6
    rect(c, x - 1.9 * k, y, x + 1.9 * k, y + 0.45 * k, colour=LINE, width=1.0, fill=iron)
    for q in (-1, 1):
        a, b = sorted((x + q * 1.9 * k, x + q * 1.45 * k))
        rect(c, a, y + 0.45 * k, b, y + 2.0 * k, colour=LINE, width=1.0, fill=iron)
    rect(c, x - 1.0 * k, y + 0.45 * k, x + 1.0 * k, y + 1.45 * k, colour=NEO, width=1.4, fill=magnet)
    rect(c, x - 1.0 * k, y + 1.45 * k, x + 1.0 * k, y + 2.0 * k, colour=LINE, width=1.0, fill=iron)
    for q in (-1, 1):
        u = x + q * 1.225 * k
        for j in range(4):
            c.circle((u, y + (1.3 + 0.24 * j) * k), 0.09 * k, fill=tint(CERAMIC, 0.3), color=CERAMIC, width=0.7, layer=MARK)
        c.segment((u, y + 2.05 * k), (u, y + 2.6 * k), color=LINE, width=1.2)
    dome = [(x + 1.225 * k * math.cos(math.pi * i / 24), y + (2.6 + 0.55 * math.sin(math.pi * i / 24)) * k) for i in range(25)]
    c.path(dome, color=PULL, width=2.0)
    for q in (-1, 1):
        c.path([(x + q * 1.225 * k, y + 2.6 * k), (x + q * 1.75 * k, y + 2.95 * k), (x + q * 2.6 * k, y + 2.75 * k)], color=PULL, width=2.0)
        c.path([(x + q * 1.9 * k, y + 1.0 * k), (x + q * 2.6 * k, y + 1.0 * k), (x + q * 2.6 * k, y + 2.75 * k)], color=LINE, width=1.4)


@figure("m3-08-opening-four-rivals", size=(FULL, 2.55), kind="drawing",
        alt="Four cubes stand in a row: iron with 2.15 tesla, a ferrite with 0.47, samarium cobalt with 1.07 and neodymium iron boron with 1.61. Beside them stands a small speaker, "
            "cut in the middle, and the place of its magnet is empty, with a question mark.")
def opening(c):
    page(c, FULL, 2.55)
    for x, name, t, col in ((0.5, "iron", "2.15 T", IRON), (2.75, "ferrite", "0.47 T", FERRITE), (5.0, SM, "1.07 T", COBALT), (7.25, ND, "1.61 T", NEO)):
        cube(c, x, 2.2, 1.35, col)
        words(c, x + 0.675, 2.87, t)
        words(c, x + 0.8, 1.7, rf"\textbf{{{name}}}")
    c.segment((0.2, 2.2), (9.5, 2.2), color=GREY, width=0.8, layer=BACK)
    speaker(c, 11.6, 2.2, 1.6)
    words(c, 11.6, 2.79, r"\textbf{?}", colour=NEO)
    words(c, 11.6, 1.7, "the job")
    words(c, 6.7, 5.55, "Who gives the magnet that stays?")
    says(c, 13.35, 0.55, "measured values, drawn cubes")


@figure("m3-08-three-views-magnet", size=(FULL, 2.6), kind="three-views",
        alt="Three views of a magnet with neodymium. Left a grey block with a shining coat. In the middle grains of a few micrometres, each with an arrow in the same direction. "
            "Right a tall box for the cell, 0.88 nanometres wide and 1.22 nanometres high, with an arrow along its long axis.")
def three_views(c):
    page(c, FULL, 2.6)
    for a, b, name in ((0.1, 4.3, "what you see"), (4.6, 8.8, "grains"), (9.1, 13.3, "the cell")):
        panel(c, a, 0.7, b, 6.45, name)
    x, y, w, h, d = 0.85, 2.7, 2.1, 1.1, 0.6
    c.polygon([(x, y + h), (x + d, y + h + 0.5), (x + w + d, y + h + 0.5), (x + w, y + h)], fill="#EEF1F5", color=LINE, width=1.4)
    c.polygon([(x + w, y), (x + w + d, y + 0.5), (x + w + d, y + h + 0.5), (x + w, y + h)], fill="#9AA3AF", color=LINE, width=1.4)
    rect(c, x, y, x + w, y + h, colour=LINE, width=1.4, fill="#C9CFD8")
    c.path([(x + 0.25, y + 0.85), (x + 1.2, y + 0.85)], color="#FFFFFF", width=3.0)
    words(c, 2.2, 1.6, ["a skin of nickel,", "grey metal inside"])
    seeds = starts(16, 3.4, 3.4, 5)
    polys = cells(seeds, 3.4, 3.4)
    grains(c, polys, 5.0, 2.15, fill=lambda i: tint(UP, 0.8 + 0.03 * (i % 4)), width=2.2)
    for i, p in enumerate(polys):
        u, v = middle(p)
        moment(c, 5.0 + u, 2.15 + v, 90 + (-9, 5, 0, 8, -5)[i % 5], 0.55)
    words(c, 6.7, 1.45, "a few micrometres each")
    x, y, w, h, d = 10.35, 2.35, 0.88 * 1.75, 1.22 * 1.75, 0.45
    for a, b in (((x + d, y + 0.35), (x + d + w, y + 0.35)), ((x + d, y + 0.35), (x + d, y + 0.35 + h)), ((x, y), (x + d, y + 0.35))):
        c.segment(a, b, color=NEO, width=0.9, dash="dashed")
    rect(c, x, y, x + w, y + h, colour=NEO, width=1.6)
    c.path([(x, y + h), (x + d, y + h + 0.35), (x + d + w, y + h + 0.35), (x + w, y + h)], color=NEO, width=1.6)
    c.path([(x + d + w, y + h + 0.35), (x + d + w, y + 0.35), (x + w, y)], color=NEO, width=1.6)
    moment(c, x + w / 2 + d / 2, y + h / 2 + 0.17, 90, 1.7, UP, 2.6)
    words(c, x - 0.1, y + h / 2, ["1.22", "nm"], pos="left")
    words(c, x + w / 2, y - 0.3, "0.88 nm")
    words(c, 11.2, 1.45, rf"\textbf{{{ND}}}")
    says(c, 13.35, 0.28, "drawn, only the cell is to scale")


@figure("m3-08-how-a-speaker-moves", size=(FULL, 2.75), kind="apparatus",
        alt="A small speaker, cut in the middle. A magnet stands between two pieces of iron. The field goes from the magnet through the iron, across a narrow gap and back through the "
            "iron cup. A coil hangs in the gap on a membrane, and an arrow shows that it moves up and down.")
def how(c):
    page(c, FULL, 2.75)
    x, y, s = 5.2, 0.95, 4.0
    k = s / 2.6
    speaker(c, x, y, s, tint(NEO, 0.75))
    moment(c, x, y + 0.95 * k, 90, 1.0, NEO, 2.6)
    for q in (-1, 1):
        way = [(x + q * 0.55 * k, y + 1.1 * k), (x + q * 0.62 * k, y + 1.55 * k), (x + q * 0.8 * k, y + 1.72 * k), (x + q * 1.5 * k, y + 1.72 * k), (x + q * 1.67 * k, y + 1.5 * k),
               (x + q * 1.67 * k, y + 0.5 * k), (x + q * 1.5 * k, y + 0.23 * k), (x + q * 0.7 * k, y + 0.23 * k), (x + q * 0.55 * k, y + 0.6 * k)]
        c.path(way, color=NEO, width=1.2, dash="dashed", arrow="->", layer=MARK)
    c.path([(x, y + 3.35 * k), (x, y + 3.95 * k)], arrow="<->", color=PULL, width=2.2, layer=MARK)
    X = 9.75
    for v, txt, to in ((5.95, "it moves", (x + 0.2, y + 3.75 * k)), (5.1, "membrane", (x + 2.35 * k, y + 2.8 * k)), (3.95, "coil in the gap", (x + 1.33 * k, y + 1.95 * k)), (2.35, "iron cup", (x + 1.9 * k, y + 0.8 * k)),
                       (1.35, "way of the field", (x + 1.55 * k, y + 0.26 * k))):
        c.segment((X, v), to, color=GREY, width=0.7, layer=MARK)
        words(c, X + 0.05, v, txt, pos="right")
    c.segment((x - 0.6 * k, y + 0.8 * k), (x - 2.0 * k, y + 0.35 * k), color=GREY, width=0.7, layer=MARK)
    words(c, x - 2.02 * k, y + 0.35 * k, "magnet", pos="left")
    says(c, 13.35, 0.35, "drawn, not to scale")


@figure("m3-08-moment-of-an-atom", size=(FULL, 2.0), kind="graph",
        alt="Three bars: 2.22 Bohr magnetons for an atom of iron, 1.72 for cobalt and 0.62 for nickel. None of them ends at one of the dashed lines for whole numbers.")
def bars(c):
    page(c, FULL, 2.0)
    x0, k = 2.0, 4.2
    for n in (0, 1, 2):
        c.segment((x0 + k * n, 1.15), (x0 + k * n, 4.7), color=GREY, width=0.9, dash="solid" if n == 0 else "dashed", layer=BACK)
        words(c, x0 + k * n, 0.85, str(n))
    for y, name, v, col in ((3.7, "iron", 2.22, IRON), (2.6, "cobalt", 1.72, COBALT), (1.5, "nickel", 0.62, "#0F766E")):
        rect(c, x0, y, x0 + k * v, y + 0.7, colour=col, width=1.4, fill=tint(col, 0.6))
        words(c, x0 - 0.1, y + 0.35, name, pos="left")
        words(c, x0 + k * v + 0.1, y + 0.35, f"{v:.2f}", pos="right")
    words(c, x0 + k * 1.1, 0.35, "Bohr magnetons for one atom", colour="mutedtext")
    says(c, 13.35, 0.35, "measured")


@figure("m3-08-check-who-has-a-moment", size=(FULL, 2.2), kind="orbital",
        alt="Four ions with their boxes for electrons. Iron three plus has five d boxes with one arrow each. Zinc two plus has five d boxes with a pair in each. Neodymium three plus has seven "
            "f boxes, and three of them have one arrow. Copper one plus has five d boxes with a pair in each.")
def ions(c):
    page(c, FULL, 2.2)
    for (x, y), name, boxes in (((0.4, 3.15), r"$\mathrm{Fe^{3+}}$, 3d", "uuuuu"), ((7.0, 3.15), r"$\mathrm{Zn^{2+}}$, 3d", "22222"),
                                ((0.4, 0.95), r"$\mathrm{Nd^{3+}}$, 4f", "uuu----"), ((7.0, 0.95), r"$\mathrm{Cu^{+}}$, 3d", "22222")):
        words(c, x, y + 1.3, r"\strut " + name, pos="right", gap=0)
        for i, b in enumerate(boxes):
            u = x + 0.8 * i
            rect(c, u, y, u + 0.8, y + 0.9, colour=LINE, width=1.0, fill="#FFFFFF")
            if b == "u":
                moment(c, u + 0.4, y + 0.45, 90, 0.62)
            if b == "2":
                moment(c, u + 0.27, y + 0.45, 90, 0.62)
                moment(c, u + 0.53, y + 0.45, -90, 0.62, DOWN)
    says(c, 13.35, 0.35, "counted, only the outer shell of each ion")


@figure("m3-08-agree-or-disagree", size=(FULL, 2.2), kind="particles",
        alt="Three nets of arrows. In the first all arrows point up. In the second each arrow points against its neighbours and the sum is zero. In the third long arrows point up and "
            "short ones down, and a rest stays.")
def three_orders(c):
    page(c, FULL, 2.2)
    for x0, name, rest, rule in ((0.4, "all agree", "the sum is large", lambda i, j: (1, 0.62)), (4.95, "neighbours cancel", "the sum is zero", lambda i, j: (1 if (i + j) % 2 else -1, 0.62)),
                                 (9.5, "two groups, unequal", "a rest stays", lambda i, j: (1, 0.62) if (i + j) % 2 else (-1, 0.32))):
        panel(c, x0 - 0.2, 0.65, x0 + 3.75, 5.45, name)
        for i in range(4):
            for j in range(4):
                s, l = rule(i, j)
                u, v = x0 + 0.42 + 0.9 * i, 1.75 + 0.85 * j
                c.circle((u, v), 0.3, fill="#FFFFFF", color=GREY, width=0.7, layer=FILL)
                moment(c, u, v, 90 * s, l, UP if s > 0 else DOWN, 2.0)
        words(c, x0 + 1.77, 1.02, rest)
    says(c, 13.35, 0.3, "drawn")


@figure("m3-08-two-forces-compared", size=(FULL, 1.75), kind="graph",
        alt="A line of temperatures in powers of ten from 0.1 to 10000 kelvin. The magnetism of two neighbouring atoms of iron stands at 0.4 kelvin, a warm room at 294, and the temperature "
            "at which iron loses its order at 1043 kelvin.")
def two_forces(c):
    page(c, FULL, 1.75)
    m = 2.169 * 9.2740e-24
    small = MU0 * m * m / (2 * math.pi * 248.2e-12**3) / KB
    assert abs(small - 0.384) < 0.002 and abs(CURIE["iron"] / small - 2720) < 15
    x0, k, y = 1.2, 2.2, 1.55

    def at(t):
        return x0 + k * (math.log10(t) + 1)
    c.path([(x0, y), (x0 + 5 * k + 0.4, y)], arrow="->", width=1.2)
    for p, w in zip(range(-1, 5), ("0.1", "1", "10", "100", "1000", r"10\,000")):
        c.segment((at(10**p), y - 0.12), (at(10**p), y), width=0.9)
        words(c, at(10**p), y - 0.42, w)
        if p < 4:
            for j in range(2, 10):
                c.segment((at(j * 10**p), y - 0.06), (at(j * 10**p), y), width=0.6)
    for t, h, w, col, pos in ((small, 0.7, ["two atoms of iron as magnets,", "0.4 K"], UP, "center"), (294, 0.7, ["a warm room,", "294 K"], GREY, "left"), (1043, 1.0, ["iron loses its order,", "1043 K"], "#B91C1C", "center")):
        c.path([(at(t), y + h + 0.45), (at(t), y + 0.05)], arrow="->", color=col, width=2.2)
        words(c, at(t) + (0.25 if pos == "left" else 0.6 if t < 1 else 0.7), y + h + 0.95, w, pos=pos)
    words(c, x0 + 2.5 * k, 0.4, "energy divided by the constant of Boltzmann, in kelvin", colour="mutedtext")
    c.path([(at(small), y + 0.35), (at(1043), y + 0.35)], arrow="<->", color=GREY, width=0.9)
    words(c, at(8), y + 0.65, "2700 times", colour="mutedtext")


@figure("m3-08-heat-against-order", size=(FULL, 2.7), kind="graph",
        alt="A curve of the share of order against the temperature as a share of the Curie temperature. It starts at one, stays high, is 0.9 at 0.61 and one half at 0.91, and falls to zero at "
            "one. Two measured points, for iron and nickel at room temperature, lie a little below the curve.")
def heat(c):
    page(c, FULL, 2.7)
    assert abs(order(0.611) - 0.9) < 0.002 and abs(order(0.910) - 0.5) < 0.003 and abs(order(293 / 1043) - 0.998) < 0.001
    at = plot(c, (1.5, 1.35, 9.4, 5.75), (0, 1.1), (0, 1.1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.5, 1), "temperature as a share of the Curie temperature", "share of order", grid=True)
    curve(c, at, order, 0, 0.9999, colour="#B91C1C", width=2.4, n=400)
    c.segment(at(0.9999, order(0.9999)), at(1, 0), color="#B91C1C", width=2.4)
    c.segment(at(1, 0), at(1.1, 0), color="#B91C1C", width=2.4)
    for t, m in ((0.611, 0.9), (0.910, 0.5)):
        mark(c, *at(t, m), colour="#B91C1C")
    for t, m in ((294 / 1043, 218.0 / 221.7), (294 / 631, 55.24 / 58.57)):
        dot(c, *at(t, m))
    words(c, *at(0.17, 0.83), ["iron,", "at 21 °C"])
    words(c, *at(0.42, 0.80), ["nickel,", "at 21 °C"])
    for v, w, kind in ((4.9, "measured", "dot"), (4.3, "computed", "mark"), (3.7, "the model", "line")):
        if kind == "dot":
            dot(c, 10.35, v)
        elif kind == "mark":
            mark(c, 10.35, v, colour="#B91C1C")
        else:
            c.segment((10.1, v), (10.6, v), color="#B91C1C", width=2.4)
        words(c, 10.75, v, w, pos="right")
    for x, y, m in ((10.6, 2.3, 0), (11.9, 2.3, 1)):
        for i in range(3):
            for j in range(3):
                a = 90 if m == 0 else (20, 250, 130, 310, 80, 190, 340, 160, 220)[3 * i + j]
                moment(c, x - 0.35 + 0.35 * i, y - 0.35 + 0.35 * j, a, 0.3, UP if m == 0 else GREY, 1.2)
        words(c, x, 1.45, ("cold", "hot")[m])


@figure("m3-08-check-hot-magnet", size=(FULL, 2.7), kind="graph",
        alt="Four curves of the share of order against the temperature in degrees Celsius. The curve of neodymium iron boron ends at 312 degrees, of the ferrite at 469, of samarium cobalt at 747 and "
            "of iron at 770. A dashed line stands at 500 degrees.")
def hot(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.5, 1.35, 12.6, 5.75), (0, 900), (0, 1.1), (0, 100, 200, 300, 400, 500, 600, 700, 800, 900), (0, 0.5, 1), "temperature in °C", "share of order", grid=True)
    for name, word, col, dash, u, v in (("Nd2Fe14B", ND, NEO, "solid", 195, 0.42), ("ferrite", "ferrite", FERRITE, "solid", 385, 0.2), ("SmCo5", SM, COBALT, "dashed", 615, 0.35), ("iron", "iron", IRON, "solid", 805, 0.35)):
        tc = CURIE[name]
        curve(c, at, lambda t, tc=tc: order((t + 273.15) / tc), 0, tc - 273.16, colour=col, width=2.2, dash=dash, n=400)
        c.segment(at(tc - 273.16, order(1 - 0.01 / tc)), at(tc - 273.15, 0), color=col, width=2.2, dash=dash)
        words(c, *at(u, v), word, colour=col)
    c.segment(at(500, 0), at(500, 1.1), color="#B91C1C", width=1.4, dash="dashed")
    says(c, 13.35, 0.5, "computed")
