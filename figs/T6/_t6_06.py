"""Shared by the figures of T6, Chapter 6: heat that is made in the volume and leaves through the wall.

The model is invented and stands for no substance: a barrier of 80 kJ/mol, and 1 W made in each litre at 300 K. A cube of 10 cm loses 0.6 W for each
litre and each degree, through a wall that passes 10 W/(m² K). Nothing is used up. Heat made is red and plain, heat removed blue and wavy.
`same` compares each number with the one that the chapter prints.
"""

import math

from _t6 import GREY, MADE, MARK, REMOVED, cross, curve, hook, plot, rect, root, tint, words

BAR, COOL = 80000 / 8.314, 300
STEP = COOL ** 2 / BAR
THROUGH = 10                                                 # W/(m² K), the wall in still air
SMALL = 0.6                                                  # W/(L K), the cube of 10 cm
EDGE = 1 / math.e


def same(a, b, digits):
    assert abs(a - b) <= 0.5000001 * 10 ** -digits, (a, b)


same(STEP, 9.35, 2)
same(6 / 0.1 * THROUGH / 1000, SMALL, 6)


def fast(t):
    """The heat made in one litre at the temperature t, in W."""
    return math.exp(-BAR * (1 / t - 1 / COOL))


def takes(edge):
    """What the wall of a cube with this edge (in cm) takes, in W for each litre and degree."""
    return 6 * SMALL / 6 * 10 / edge


def crossings(slope, wall=COOL, high=420):
    """The temperatures at which the vessel makes as much heat as the wall takes: two or none."""
    f = lambda t: fast(t) - slope * (t - wall)
    low = root(lambda t: fast(t) * BAR / t ** 2 - slope, 200, high)      # here the curve is as steep as the line
    if f(low) > 0:
        return []
    return [root(f, wall, low), root(f, low, high)]


# the line that touches: the curve is as steep as the line, and both have the same height
TOUCH = root(lambda t: (t - COOL) * BAR / t ** 2 - 1, COOL, COOL + 30)
LAST = fast(TOUCH) / (TOUCH - COOL)
same(TOUCH - COOL, 10.0, 1)


def hump(x):
    return x * math.exp(-x)


def low(psi):
    """The rise in steps at which a vessel with this number stands."""
    return root(lambda x: hump(x) - psi, 0, 1)


def high(psi):
    return root(lambda x: hump(x) - psi, 1, 40)


def history(psi, end=6, stop=12, step=0.002, start=0.0):
    """The rise against the time, in steps and in units of the time to the end without a wall."""
    rows, t, x = [(0, start)], 0, start
    f = lambda x: math.exp(x) - x / psi
    while t < end and x < stop:
        h = min(step, 0.05 / max(f(x), 1e-9)) if f(x) > 0 else step
        a = f(x)
        b = f(x + h * a / 2)
        d = f(x + h * b / 2)
        e = f(x + h * d)
        x += h / 6 * (a + 2 * b + 2 * d + e)
        t += h
        rows.append((t, x))
    return rows


# ------------------------------------------------------------------------------------------ the drawing
def wavy(c, p, q, colour=REMOVED, width=2.0, size=0.045, layer=MARK - 1, dash="solid"):
    """A straight line from p to q with small waves: heat that is taken away."""
    d = math.dist(p, q)
    n = max(3, round(d / 0.36))
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    pts = []
    for i in range(12 * n + 1):
        s, o = i / (12 * n), size * math.sin(2 * math.pi * i / 12)
        pts.append((p[0] + (q[0] - p[0]) * s - uy * o, p[1] + (q[1] - p[1]) * s + ux * o))
    c.path(pts, color=colour, width=width, layer=layer, dash=dash)


def heats(c, box, ts=(295, 335), tt=(300, 310, 320, 330), top=18, yy=(0, 5, 10, 15), xlabel="temperature of the mixture, K", ylabel="heat for each litre, W"):
    return plot(c, box, ts, (0, top), tt, yy, xlabel, ylabel)


def red(c, at, t0, t1, top=18, width=2.4, colour=MADE):
    """The heat made, up to the top of the graph."""
    t1 = min(t1, root(lambda t: fast(t) - top, 250, 500))
    curve(c, at, fast, t0, t1, colour=colour, width=width, n=140)


def blue(c, at, slope, wall=COOL, top=17, right=334, width=2.0, colour=REMOVED):
    t = min(right, wall + top / slope)
    wavy(c, at(wall, 0), at(t, slope * (t - wall)), colour, width)
    return t, slope * (t - wall)


def hoop(c, p, colour="ink", r=0.13):
    """The sign of a steady state on a graph: a ring that shows what lies under it."""
    c.circle(p, r, color=colour, width=1.5, layer=MARK)


def cube(c, x, y, a, colour, share=0.8, width=1.4, level=1.0):
    """A cube of edge a with its lower left front corner at (x, y), seen a little from above."""
    d = 0.35 * a
    f = tint(colour, share)
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=colour, width=width, fill=f)
    c.path([(x, y + a), (x + d, y + a + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, color=colour, width=width, fill=tint(colour, share + 0.08))
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, color=colour, width=width, fill=tint(colour, share - 0.1))


def glass(c, x, y, h, level, colour, r=0.13):
    """A thermometer with its foot at (x, y); level is the share of the scale that is full."""
    c.rounded_rect(x - r, y, x + r, y + h, r, color="ink", width=1.0, fill="#ffffff", layer=MARK)
    c.path([(x, y + 0.02), (x, y + 0.25 + (h - 0.45) * level)], color=colour, width=3.2, layer=MARK)
    c.circle((x, y), 1.6 * r, fill=colour, color="ink", width=1.0, layer=MARK)


def tag(c, p, lines, dx=0.0, dy=0.0, pos="center", colour="ink"):
    words(c, p[0] + dx, p[1] + dy, lines, pos=pos, colour=colour)


BLUE, RED, PALE = tint(REMOVED, 0.88), tint(MADE, 0.88), tint(GREY, 0.88)


# ------------------------------------------------------------------------------------------ the layers
LAYERS = ("know the danger", "small amount, slow feed", "cooling, with a second source", "alarm and watch", "a way out for the pressure", "people outside who know")
SAYS = {"there": "there", "small": "too small", "missing": "missing", "silent": "report does not say"}
REPORTS = {
    "T2 Laboratories": ("missing", "silent", "small", "silent", "small", "silent"),
    "Seveso": ("small", "silent", "small", "missing", "there", "missing"),
    "Flixborough": ("missing", "missing", "silent", "silent", "silent", "silent"),
}


def state(c, x, y, what, r=0.17):
    """The sign for one layer in one report: a hook, half a disc, a cross or a question mark."""
    if what == "there":
        hook(c, x, y, r)
    elif what == "missing":
        cross(c, x, y, r)
    elif what == "small":
        c.circle((x, y), r, color="ink", width=1.3)
        c.path([(x + r * math.cos(a * math.pi / 20), y + r * math.sin(a * math.pi / 20)) for a in range(20, 41)], closed=True, color="ink", width=1.0, fill="ink")
    else:
        words(c, x, y, "?", colour="mutedtext")


def report(c, name, notes, y0=0.9, step=0.92):
    """One report as a table: the six layers, the sign, and a few words."""
    for k, (layer, what) in enumerate(zip(LAYERS, REPORTS[name])):
        y = y0 + step * (5 - k)
        if k % 2 == 0:
            rect(c, 0.2, y - step / 2, 13.25, y + step / 2, colour=None, width=0, fill=PALE)
        words(c, 0.4, y, layer, pos="right", gap=0)
        state(c, 6.35, y, what)
        words(c, 6.75, y, SAYS[what], pos="right", gap=0, colour="mutedtext" if what == "silent" else "ink")
        words(c, 10.15, y, notes[k], pos="right", gap=0, colour="mutedtext")
