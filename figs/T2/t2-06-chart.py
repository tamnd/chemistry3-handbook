"""T2, Chapter 6, the pictures of the second section: the chart, the walk through it, the rough walls and the width."""

from _t2_06 import (AMBER, BLUE, FULL, GREEN, GREY, MARK, ROSE, STILL, dot, factor, graph, math, page, pipe, random, rect, rough_points, says,
                    smooth_points, ten, tint, tube, valve, words)

from chb.figlib import figure

LOG = math.log10
OLD = (("507", 1014, BLUE), ("252", 504, GREEN), ("126", 252, AMBER), ("60", 120, ROSE), ("30.6", 61, STILL), ("15", 30, "#465B73"))


def flat(across):
    """The law of Nikuradse for the flat part, for so many grains across the pipe."""
    return (1.74 + 2 * LOG(across / 2)) ** -2


def loglog(c, where, xs, ys, xname="", yname="", **kw):
    """Both axes in powers of ten. `ys` is a list of numbers with a tick each."""
    return graph(c, where, (LOG(xs[0]), LOG(xs[-1])), (LOG(ys[0]), LOG(ys[-1])), [LOG(x) for x in xs], [LOG(y) for y in ys], xname, yname,
                 xticklabels=[ten(round(LOG(x))) for x in xs], yticklabels=[f"{y:g}" for y in ys], **kw)


@figure("t2-06-friction-chart", size=(FULL, 3.5), kind="graph",
        alt="The friction factor of polished pipes against the Reynolds number, both in powers of ten. The points fall along a straight line "
            "from 6 at 10 to 0.03 near 2000. There they jump up a little, and then they follow a curve that falls more and more slowly, from "
            "0.04 at 4000 to 0.007 at 30 million.")
def chart(c):
    page(c, FULL, 3.5)
    g = loglog(c, (1.6, 1.4, 12.9, 7.9), [10**k for k in range(1, 9)], [0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 8], "Reynolds number Re", "friction factor $f$")
    c.path([g(1, LOG(6.4)), g(LOG(3000), LOG(64 / 3000))], color="ink", width=1.3)
    c.path([g(3.45 + 4.35 * k / 80, LOG(factor(10 ** (3.45 + 4.35 * k / 80)))) for k in range(81)], color=ROSE, width=1.6)
    for name, re, f in smooth_points():
        dot(c, *g(LOG(re), LOG(f)), 0.065, BLUE, hollow=name == "Oregon")
    words(c, *g(2.55, LOG(0.42)), "$f = 64/\\mathrm{Re}$", pos="right")
    words(c, *g(2.0, LOG(0.045)), ["smooth", "flow"], colour=GREY)
    words(c, *g(5.6, LOG(0.045)), "rough flow, full of eddies", colour=ROSE)
    words(c, *g(3.75, LOG(0.12)), ["here it jumps,", "between 2300 and 4000"], colour="ink", pos="right")
    c.arrow(g(3.72, LOG(0.12)), g(3.5, LOG(0.045)), color="ink", width=0.7)
    dot(c, *g(5.2, LOG(2.4)), 0.065, BLUE, hollow=True)
    words(c, g(5.3, 0)[0], g(0, LOG(2.4))[1], "Oregon", pos="right")
    dot(c, *g(5.2, LOG(1.4)), 0.065, BLUE)
    words(c, g(5.3, 0)[0], g(0, LOG(1.4))[1], "Princeton", pos="right")
    says(c, 13.2, 0.25, "measured")


@figure("t2-06-walk-through-the-chart", size=(FULL, 3.0), kind="graph",
        alt="Four boxes in a row on the left: speed 1.70 metres per second, Reynolds number 25,000, friction factor 0.024, pressure 0.70 bar. "
            "On the right the chart with a way: up from 25,000 to the curve and then to the left to 0.024.")
def walk(c):
    page(c, FULL, 3.0)
    u, re, f, p = pipe(3.0e-4, 0.015, 30)
    for k, (name, value) in enumerate((("1 speed", f"{u:.2f} m/s"), ("2 Reynolds number", "25,000"), ("3 friction factor", f"{f:.3f}"), ("4 pressure", f"{p / 1e5:.2f} bar"))):
        y = 6.2 - 1.45 * k
        c.rounded_rect(0.5, y - 0.48, 5.3, y + 0.48, 0.12, color=ROSE if k == 2 else GREY, width=1.3 if k == 2 else 0.8, fill=tint(ROSE if k == 2 else GREY, 0.9))
        words(c, 0.7, y, name, pos="right")
        words(c, 5.1, y, value, pos="left")
        if k < 3:
            c.arrow((2.9, y - 0.5), (2.9, y - 0.95), color="ink", width=1.2)
    g = loglog(c, (7.3, 1.5, 12.9, 6.6), [1e3, 1e4, 1e5, 1e6], [0.01, 0.02, 0.05, 0.1], "Re", "$f$")
    c.path([g(3, LOG(0.064)), g(LOG(2300), LOG(64 / 2300))], color="ink", width=1.3)
    c.path([g(LOG(4000) + (6 - LOG(4000)) * k / 50, LOG(factor(10 ** (LOG(4000) + (6 - LOG(4000)) * k / 50)))) for k in range(51)], color=BLUE, width=1.8)
    a, b = LOG(re), LOG(f)
    c.path([g(a, -2), g(a, b)], color=ROSE, width=1.6, arrow="->")
    c.path([g(a, b), g(3, b)], color=ROSE, width=1.6, arrow="->")
    dot(c, *g(a, b), 0.1, ROSE)
    words(c, g(a, 0)[0] + 0.15, g(0, LOG(0.0125))[1], "25,000", pos="right", colour=ROSE)
    words(c, g(3.1, 0)[0], g(0, b)[1] - 0.3, "0.024", pos="right", colour=ROSE)
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-roughness-under-a-lens", size=(FULL, 2.7), kind="drawing",
        alt="Three round lenses with a piece of wall at the same scale. The wall of plastic is a straight line. The wall of steel has bumps that "
            "one can just see. The wall of concrete has hills of a millimetre and more.")
def lens(c):
    page(c, FULL, 2.7)
    rng, r = random.Random(4), 1.75                                    # 1 cm of the page is 1 mm of the wall
    for x, name, size, says_, step in ((2.4, "plastic", 0.0015, "0.0015 mm", 0.1), (6.73, "steel", 0.046, "0.046 mm", 0.07), (11.06, "concrete", 1.3, "0.3 to 3 mm", 0.42)):
        y, pts = 4.0, []
        n = round(2 * r / step)
        for k in range(n + 1):
            a = -r + 2 * r * k / n
            pts.append([a, -0.55 + (size * rng.uniform(0.25, 1.0) if k % 2 else 0)])
        pts = [(a, min(b, math.sqrt(max(r * r - a * a, 0)))) for a, b in pts]
        inside = [(a, b) for a, b in pts if a * a + b * b <= r * r]
        a0, a1 = math.atan2(inside[0][1], inside[0][0]), math.atan2(inside[-1][1], inside[-1][0])
        a0 = a0 if a0 > 0 else a0 + 2 * math.pi
        a1 = a1 if a1 > 0 else a1 + 2 * math.pi
        a1 = a1 if a1 > a0 else a1 + 2 * math.pi
        ring = [(r * math.cos(a0 + (a1 - a0) * k / 60), r * math.sin(a0 + (a1 - a0) * k / 60)) for k in range(61)]
        c.circle((x, y), r, fill=tint(BLUE, 0.86), color=None, width=0)
        c.path([(x + a, y + b) for a, b in inside + ring[::-1]], closed=True, color=STILL, width=0.9, fill=tint(STILL, 0.65))
        c.circle((x, y), r, fill=None, color=GREY, width=3.0, layer=MARK)
        words(c, x, 1.6, name)
        words(c, x, 1.15, says_, colour=STILL)
        words(c, x, y + 0.95, "water", colour=BLUE)
    c.segment((5.73, 0.62), (6.73 + 1.0, 0.62), color="ink", width=1.4)
    words(c, 7.95, 0.62, "2 mm, in all three", pos="right")


@figure("t2-06-rough-pipes", size=(FULL, 3.4), kind="graph",
        alt="The friction factor of six pipes with sand on the wall against the Reynolds number. At first all lie on one line. Then row after row "
            "leaves it and becomes level: at 0.060 with 30 grains across the pipe, and at 0.019 with 1014 grains.")
def rough(c):
    page(c, FULL, 3.4)
    g = loglog(c, (1.6, 1.4, 11.2, 7.7), [1e3, 1e4, 1e5, 1e6], [0.01, 0.02, 0.03, 0.05, 0.08], "Reynolds number Re", "friction factor $f$")
    c.path([g(3, LOG(0.064)), g(LOG(2300), LOG(64 / 2300))], color="ink", width=1.0)
    c.path([g(3.55 + 2.45 * k / 50, LOG(factor(10 ** (3.55 + 2.45 * k / 50)))) for k in range(51)], color="ink", width=1.0)
    rows = rough_points()
    for key, across, col in OLD:
        for k, re, f in rows:
            if k == key:
                dot(c, *g(re, f), 0.05, col)
        y = LOG(flat(across))
        c.segment(g(5.0, y), g(6, y), color=col, width=0.9)
        words(c, 11.35, g(0, y)[1], str(across), pos="right", colour=col)
    words(c, 11.35, 8.1, ["grains", "across"], pos="right")
    words(c, *g(5.05, LOG(0.0125)), "polished", pos="left")
    says(c, 13.2, 0.25, "measured")


FOUR = [(d, pipe(10 / 3600, d / 1000, 1000, 4.5e-5)[3] / 1000) for d in (50, 63, 80, 100)]


@figure("t2-06-width-and-loss", size=(FULL, 2.9), kind="graph",
        alt="The friction of one kilometre of steel pipe with 10 cubic metres in an hour against the width. The curve falls steeply: 453 "
            "kilopascals at 50 millimetres, 144 at 63, 44 at 80 and 15 at 100.")
def width(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.4, 11.6, 6.2), (45, 120), (0, 500), [50, 60, 70, 80, 90, 100, 110], [0, 100, 200, 300, 400, 500], "inner width in mm", "friction in kPa")
    c.path([g(49 + 70 * k / 80, pipe(10 / 3600, (49 + 70 * k / 80) / 1000, 1000, 4.5e-5)[3] / 1000) for k in range(81)], color=BLUE, width=2.0)
    for (d, p), t in zip(FOUR, ("453", "144", "44", "15")):
        dot(c, *g(d, p), 0.1, BLUE)
        words(c, g(d, p)[0] + 0.15, g(d, p)[1] + 0.3, t, pos="right", colour=BLUE)
    words(c, 9.0, 4.6, ["twice the width:", "a thirtieth of the friction"], colour=ROSE)
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-price-of-a-pipe", size=(FULL, 3.0), kind="graph",
        alt="Four bars for pipes of 50, 63, 80 and 100 millimetres, each in two parts. The part for the pipe grows from 530 to 1500 coins in a "
            "year. The part for friction falls from 3580 to 110. The sum is lowest at 80 millimetres, with 1415.")
def price(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.4, 10.2, 6.5), (0, 4), (0, 4300), [], [0, 1000, 2000, 3000, 4000], "", "coins in a year")
    for k, d in enumerate((50, 63, 80, 100)):
        x = d / 100
        a, b = 1500 * x**1.5, 112 * x**-5
        (x0, y0), (x1, y1), (_, y2) = g(k + 0.2, 0), g(k + 0.8, a), g(0, a + b)
        rect(c, x0, y0, x1, y1, fill=AMBER, k=0.45, width=0.8)
        rect(c, x0, y1, x1, y2, fill=BLUE, k=0.45, width=0.8)
        words(c, (x0 + x1) / 2, 1.0, f"{d} mm")
        words(c, (x0 + x1) / 2, y2 + 0.28, f"{a + b:.0f}", colour=ROSE if d == 80 else "ink")
    words(c, 5.9, 0.4, "inner width")
    for y, col, t in ((5.2, BLUE, "friction"), (4.4, AMBER, "the pipe")):
        rect(c, 10.4, y - 0.18, 10.9, y + 0.18, fill=col, k=0.45, width=0.8)
        words(c, 11.1, y, t, pos="right")
    says(c, 13.2, 0.25, "invented")


@figure("t2-06-bends-and-valves", size=(FULL, 2.9), kind="graph",
        alt="Bars for four parts of a pipe, as the length of straight pipe that takes the same pressure. An open gate valve has 10 widths, a sharp "
            "bend 45, the outlet into a tank 50 and an open globe valve 500.")
def bends(c):
    page(c, FULL, 2.9)
    rows = (("open gate valve", 10), ("sharp bend", 45), ("outlet into a tank", 50), ("open globe valve", 500))
    x0, s = 5.2, 7.2 / 500
    for k, (name, v) in enumerate(rows):
        y = 6.2 - 1.3 * k
        words(c, 4.95, y, name, pos="left")
        rect(c, x0, y - 0.25, x0 + s * v, y + 0.25, fill=BLUE, k=0.4, width=0.8)
        words(c, x0 + s * v + 0.15 if v < 400 else x0 + s * v - 0.15, y, str(v), pos="right" if v < 400 else "left")
        if k == 1:
            c.path([(0.4, y + 0.2), (1.0, y + 0.2), (1.0, y - 0.4)], color=GREY, width=6)
            c.path([(0.4, y + 0.2), (1.0, y + 0.2), (1.0, y - 0.4)], color=tint(BLUE, 0.7), width=4)
        elif k == 2:
            tube(c, 0.2, 0.7, y, 0.2)
            rect(c, 0.7, y - 0.4, 1.3, y + 0.35, fill=BLUE, k=0.8, width=1.0)
        else:
            tube(c, 0.2, 1.3, y, 0.2)
            valve(c, 0.75, y, 0.3)
            if k == 3:
                dot(c, 0.75, y, 0.12)
    c.segment((x0, 1.7), (x0, 6.7), color="ink", width=1.0)
    for v in (0, 100, 200, 300, 400, 500):
        c.segment((x0 + s * v, 1.7), (x0 + s * v, 1.6), color="ink", width=0.8)
        words(c, x0 + s * v, 1.3, str(v))
    c.segment((x0, 1.7), (x0 + s * 520, 1.7), color="ink", width=0.8)
    words(c, x0 + s * 250, 0.7, "as long as so many widths of straight pipe")
    says(c, 13.2, 0.2, "computed")
