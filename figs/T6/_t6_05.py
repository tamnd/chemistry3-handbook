"""Shared by the figures of T6, Chapter 5: the tank with two states, its S, its line, its edges and its roads.

The tank is invented: a constant of 0.010 per second at 350 K, a barrier of 80 kJ/mol, a rise of 120 K and a space time of 100 s. Heat is given in
kelvins, as in Chapter 4. Heat made is red and plain, heat removed blue and wavy. `same` compares each number with the one that the chapter prints.
"""

import math

from _t6 import BACK, GREY, MADE, MARK, REMOVED, curve, plot, tint, words

RISE, TAU, BAR = 120, 100, 80000 / 8.314


def same(a, b, digits):
    assert abs(a - b) <= 0.5000001 * 10 ** -digits, (a, b)


def speed(t):
    """The constant of the reaction, in 1/s."""
    return 0.010 * math.exp(-BAR * (1 / t - 1 / 350))


def share(t, tau=TAU):
    """The conversion of the tank at the temperature t."""
    return speed(t) * tau / (1 + speed(t) * tau)


def made(t, tau=TAU, rise=RISE):
    return rise * share(t, tau)


def steep(t, tau=TAU, rise=RISE):
    """The slope of the S."""
    return rise * share(t, tau) * (1 - share(t, tau)) * BAR / t ** 2


def zeros(f, a, b, n=4000):
    """All places between a and b where f changes its sign."""
    out, h = [], (b - a) / n
    for i in range(n):
        p, q = a + i * h, a + (i + 1) * h
        if f(p) * f(q) < 0:
            up = f(p) > 0
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if (f(m) > 0) == up else (p, m)
            out.append((p + q) / 2)
    return out


def states(feed, w=0, wall=0, tau=TAU, rise=RISE):
    """The steady temperatures for a feed, with a wall that takes w times as much as the stream."""
    low = min(feed, wall) if w else feed
    return zeros(lambda t: made(t, tau, rise) - (t - feed) - w * (t - wall), low - 0.01, feed + rise + 1)


COLD, RIDGE, HOT = states(300)
BENDS = zeros(lambda t: steep(t) - 1, 280, 460)
LIGHTS, OUT = (t - made(t) for t in BENDS)
for u, v, n in ((COLD, 301.4, 1), (RIDGE, 342.5, 1), (HOT, 418.7, 1), (LIGHTS, 312.1, 1), (OUT, 271.5, 1)):
    same(u, v, n)


def feedof(t):
    """The feed that belongs to a steady temperature."""
    return t - made(t)


def road(t, x, seconds, feed=300, w=0, wall=300, tau=TAU, rise=RISE, step=0.5):
    """The road of the tank from a start, as rows of time, temperature and conversion. The feed can be a function of the time."""
    f = feed if callable(feed) else lambda s: feed

    def slope(s, t, x):
        r = speed(t) * (1 - x)
        return (f(s) - t - w * (t - wall)) / tau + rise * r, r - x / tau

    rows, s = [(0, t, x)], 0
    for _ in range(round(seconds / step)):
        a = slope(s, t, x)
        b = slope(s + step / 2, t + step / 2 * a[0], x + step / 2 * a[1])
        d = slope(s + step / 2, t + step / 2 * b[0], x + step / 2 * b[1])
        e = slope(s + step, t + step * d[0], x + step * d[1])
        t += step / 6 * (a[0] + 2 * b[0] + 2 * d[0] + e[0])
        x += step / 6 * (a[1] + 2 * b[1] + 2 * d[1] + e[1])
        s += step
        rows.append((s, t, x))
    return rows


def ridge(step=0.5):
    """The border on the map for a feed of 300 K: the road that runs into the middle state, followed backwards in both directions."""
    sides = []
    for sign in (-1, 1):
        t, x = RIDGE + 0.05 * sign, share(RIDGE) + 0.05 * sign * (1 - share(RIDGE)) * BAR / RIDGE ** 2
        pts = [(t, x)]
        while 0 < x < 1:
            def back(t, x):
                r = speed(t) * (1 - x)
                return (t - 300) / TAU - RISE * r, x / TAU - r
            a = back(t, x)
            b = back(t + step / 2 * a[0], x + step / 2 * a[1])
            t, x = t + step * b[0], x + step * b[1]
            pts.append((t, x))
        (p, q), (u, v) = pts[-2:]
        z = 0 if x <= 0 else 1
        pts[-1] = (p + (u - p) * (z - q) / (v - q), z)
        sides.append(pts)
    return [*sides[0][::-1], (RIDGE, share(RIDGE)), *sides[1]]


# ------------------------------------------------------------------------------------------ the drawing
def wavy(c, p, q, colour=REMOVED, width=2.0, size=0.045, layer=MARK - 1):
    """A straight line from p to q with small waves: heat that is taken away."""
    d = math.dist(p, q)
    n = max(3, round(d / 0.36))
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    pts = []
    for i in range(12 * n + 1):
        s, o = i / (12 * n), size * math.sin(2 * math.pi * i / 12)
        pts.append((p[0] + (q[0] - p[0]) * s - uy * o, p[1] + (q[1] - p[1]) * s + ux * o))
    c.path(pts, color=colour, width=width, layer=layer)


def heats(c, box, ts=(290, 440), tt=(300, 320, 340, 360, 380, 400, 420, 440), top=130, yy=(0, 20, 40, 60, 80, 100, 120), xlabel="temperature of the tank, K", ylabel="heat, in K"):
    """The axes for heat against temperature."""
    return plot(c, box, ts, (0, top), tt, yy, xlabel, ylabel)


def ess(c, at, t0, t1, width=2.4, colour=MADE, **kw):
    curve(c, at, lambda t: made(t, **kw), t0, t1, colour=colour, width=width, n=160)


def line(c, at, feed, high=125, slope=1, width=2.0, colour=REMOVED):
    """The heat removed, from the feed up to the height `high`."""
    wavy(c, at(feed, 0), at(feed + high / slope, high), colour, width)


def hoop(c, p, colour="ink", r=0.13):
    """The sign of a steady state on a graph: a ring that shows what lies under it."""
    c.circle(p, r, color=colour, width=1.5, layer=MARK)


def field(c, at, ts, xs, size=0.42, colour=GREY, feed=300, box=None):
    """Arrows of equal length that say where the tank goes next."""
    for t in ts:
        for x in xs:
            r = speed(t) * (1 - x)
            u, v = (feed - t) / TAU + RISE * r, r - x / TAU
            p, a, b = at(t, x), at(t + u * 1e-3, x + v * 1e-3), 0
            b = math.dist(p, a)
            if b < 1e-9:
                continue
            q = ((a[0] - p[0]) / b * size / 2, (a[1] - p[1]) / b * size / 2)
            c.path([(p[0] - q[0], p[1] - q[1]), (p[0] + q[0], p[1] + q[1])], arrow="->", color=colour, width=0.9)


def loop(c, box, ts=(265, 320), low=255, high=450, tt=(270, 280, 290, 300, 310, 320), yy=(260, 300, 340, 380, 420)):
    """The axes for the temperature of the tank against that of the feed."""
    return plot(c, box, ts, (low, high), tt, yy, "temperature of the feed, K", "temperature of the tank, K")


def branch(c, at, t0, t1, colour, width=2.4, dash="solid"):
    """The steady states from the temperature t0 to t1 of the tank."""
    c.path([at(feedof(t0 + (t1 - t0) * i / 160), t0 + (t1 - t0) * i / 160) for i in range(161)], color=colour, width=width, dash=dash)


def glass(c, x, y, h, level, colour, r=0.13):
    """A thermometer with its foot at (x, y); level is the share of the scale that is full."""
    c.rounded_rect(x - r, y, x + r, y + h, r, color="ink", width=1.0, fill="#ffffff", layer=MARK)
    c.path([(x, y + 0.02), (x, y + 0.25 + (h - 0.45) * level)], color=colour, width=3.2, layer=MARK)
    c.circle((x, y), 1.6 * r, fill=colour, color="ink", width=1.0, layer=MARK)


def tag(c, p, lines, dx=0.0, dy=0.0, pos="center", colour="ink"):
    words(c, p[0] + dx, p[1] + dy, lines, pos=pos, colour=colour)


BLUE, RED = tint(REMOVED, 0.88), tint(MADE, 0.88)
PAPER = BACK
