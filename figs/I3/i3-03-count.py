"""I3, Chapter 3, Section 5, first half: how many bands. fig:cbo-breathe, fig:cbo-cis-trans, fig:cbo-count, fig:cbo-two-arrows, fig:cbo-angle.

The patterns, places and strengths come from the model of springs and arrows in data/I3/f7-band-counts, the counts from the same table.
cis-and-trans-in-motion is the still picture of interactive/cis-and-trans-in-motion."""

import math

from _i3 import CARBON, EDGE, GIFT, OTHER, OXYGEN, SHORE, bold, ce, page, panel, say
from _i3_03 import ball, bonds, metal, rows
from _i3_octa import CIS, SHAPE, SIX, TRANS, octa, total
from chb.figlib import FULL, figure, tint

COUNTS = {r["shape"]: (int(r["infrared"]), int(r["raman"])) for r in rows("f7-band-counts", "counts.csv")}


@figure("i3-03-six-that-breathe", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Six octahedra with arrows at their corners. In the first three the arrows cancel: all six outward, up and down against the other four, left and right against front and "
            "back. In the last three one end goes outward and the opposite end inward, and the sum is an arrow along this axis.")
def six(c):
    page(c, FULL, 2.0)
    quiet = [dict.fromkeys(SIX, 0.6), {"up": 0.7, "down": 0.7, "left": -0.35, "right": -0.35, "front": -0.35, "back": -0.35},
             {"left": 0.6, "right": 0.6, "front": -0.6, "back": -0.6}]
    loud = [{"up": 0.7, "down": -0.7}, {"right": 0.7, "left": -0.7}, {"front": 0.7, "back": -0.7}]
    for x0, words, group, foot in ((0.1, "the arrows cancel", quiet, "no band in the infrared"), (6.83, "the arrows add", loud, "one pace, one band")):
        panel(c, x0, 0.12, x0 + 6.53, 4.95, words)
        for k, swing in enumerate(group):
            p = (x0 + 1.13 + 2.13 * k, 3.05)
            octa(c, p, 0.52, swing, r=0.1, long=0.42, metal=0.13)
            total(c, (p[0], 1.35), swing, 0.6)
        say(c, x0 + 3.26, 0.5, foot)


@figure("i3-03-cis-and-trans-in-motion", size=(FULL, 3.15), aspect="auto", kind="drawing",
        alt="Two rows of four octahedra with four filled corners for carbon monoxide and two open ones for L. Trans: two patterns whose arrows cancel and two with a sum, both at "
            "1820. Cis: four patterns with a sum, at 1995 weak, 1856, 1835 and 1820 strong.")
def cis_trans(c):
    page(c, FULL, 3.15)
    for y0, name, shape in ((4.05, "trans", TRANS), (0.12, "cis", CIS)):
        panel(c, 0.1, y0, 13.36, y0 + 3.8)
        say(c, 0.3, y0 + 3.42, rf"\textbf{{\textit{{{name}}}}}", pos="right")
        if name == "trans":
            say(c, 13.15, y0 + 3.42, "filled corner: CO. Open corner: L. Thick arrow or dot: the sum.", pos="left", size="small")
        for k, (band, strength, swing) in enumerate(shape):
            x = 1.85 + 3.25 * k
            octa(c, (x - 0.45, y0 + 2.2), 0.68, swing, SHAPE[name], long=0.6)
            total(c, (x + 0.85, y0 + 1.4), swing, 0.85, width=2.0)
            say(c, x, y0 + 0.42, f"{band}: strength {strength:g}" if band else "no band", size="small")


@figure("i3-03-count-of-bands", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Table of seven shapes with the number of bands in the infrared and in the Raman spectrum: all six 1 and 2, five 3 and 4, trans 1 and 2, cis 4 and 4, fac 2 and 2, mer 3 "
            "and 3, the tetrahedron with four 1 and 2.")
def count(c):
    page(c, FULL, 2.3)
    names = (("all six", "all six", "M(CO)6"), ("one L", "five", "M(CO)5L"), ("trans", r"\textit{trans}", "trans-M(CO)4L2"), ("cis", r"\textit{cis}", "cis-M(CO)4L2"),
             ("fac", r"\textit{fac}", "fac-M(CO)3L3"), ("mer", r"\textit{mer}", "mer-M(CO)3L3"), (None, "tetrahedron", "M(CO)4"))
    x = lambda k: 2.95 + 1.6 * k
    c.rounded_rect(0.1, 1.1, 13.36, 1.95, 0.08, color=None, fill=tint(GIFT, 0.88))
    say(c, 0.25, 1.52, bold("infrared"), pos="right")
    say(c, 0.25, 0.62, "Raman", pos="right")
    c.segment((0.1, 2.0), (13.36, 2.0), color="ink", width=0.9)
    for k, (shape, words, row) in enumerate(names):
        p = (x(k), 4.45)
        if shape:
            octa(c, p, 0.56, sides=SHAPE[shape], r=0.15, metal=0.15)
        else:
            for u, v in ((0, 0.75), (-0.62, -0.25), (0.62, -0.25), (-0.12, -0.62)):
                c.segment(p, (p[0] + u, p[1] + v), color="#7B8797", width=1.6)
                c.circle((p[0] + u, p[1] + v), 0.15, fill=GIFT, color=GIFT, width=1.0)
            c.circle(p, 0.15, fill="#CBD5E1", color=EDGE, width=1.0)
        say(c, p[0], 3.2, words, size="small")
        body = row.split("-")[-1]
        say(c, p[0], 2.5, ce(body), size="small")
        a, b = COUNTS[row]
        say(c, p[0], 1.52, bold(str(a)))
        say(c, p[0], 0.62, str(b))
    c.circle((0.35, 4.75), 0.14, fill=GIFT, color=GIFT, width=1.0)
    say(c, 0.6, 4.75, "CO", pos="right")
    c.circle((0.35, 4.15), 0.14, fill="white", color=EDGE, width=1.2)
    say(c, 0.6, 4.15, "L", pos="right")


@figure("i3-03-two-arrows-add", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Two panels with one metal and two carbon monoxide at an angle of 80 degrees. In step both arrows point outward, and the sum points up between them, length 1.53. Against "
            "each other one arrow points inward, and the sum lies at a right angle to the first one, length 1.29.")
def two(c):
    page(c, FULL, 2.1)
    half = math.radians(40)
    u, v = (-math.sin(half), math.cos(half)), (math.sin(half), math.cos(half))
    for x0, title, signs, foot in ((0.1, "in step", (1, 1), r"$2\cos(\theta/2)$"), (6.83, "against each other", (-1, 1), r"$2\sin(\theta/2)$")):
        panel(c, x0, 0.12, x0 + 6.53, 5.22, title)
        m = (x0 + 2.0, 1.2)
        for w, s in ((u, signs[0]), (v, signs[1])):
            at = lambda d, w=w, m=m: (m[0] + d * w[0], m[1] + d * w[1])
            bonds(c, m, at(0.95), 1, width=2.2)
            bonds(c, at(0.95), at(1.7), 3, gap=0.08, width=1.1)
            ball(c, at(0.95), 0.22, CARBON, "C")
            ball(c, at(1.7), 0.24, OXYGEN, "O")
            a, b = at(2.0), at(2.75)
            c.arrow(*((a, b) if s > 0 else (b, a)), color=OTHER, width=2.0)
        metal(c, m, r=0.32)
        c.path([(m[0] + 0.55 * math.sin(half * k / 10), m[1] + 0.55 * math.cos(half * k / 10)) for k in range(-10, 11)], color="ink", width=0.9)
        say(c, m[0], m[1] + 0.78, r"$\theta$")
        p = (x0 + 5.2, 1.75)                                           # the two arrows one after the other, and their sum
        q = (p[0] + 1.25 * signs[0] * u[0], p[1] + 1.25 * signs[0] * u[1])
        e = (q[0] + 1.25 * v[0], q[1] + 1.25 * v[1])
        if signs[0] < 0:
            p, q, e = ((a[0] - 0.55, a[1] + 1.0) for a in (p, q, e))
        c.arrow(p, q, color=OTHER, width=1.5)
        c.arrow(q, e, color=OTHER, width=1.5)
        c.arrow(p, e, color=GIFT, width=3.2)
        say(c, x0 + 5.0, 1.05, bold("sum") + " " + foot)


@figure("i3-03-strength-tells-the-angle", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="The strength in step divided by the strength against each other, against the angle from 70 to 180 degrees. The curve falls from 2.04 through 1 at 90 degrees, 0.70 at 100 "
            "degrees, 0.50 at 109.5 degrees and 0.33 at 120 degrees to 0 at 180 degrees.")
def angle(c):
    page(c, FULL, 2.35)
    x0, x1, y0, y1 = 1.4, 12.9, 1.15, 5.35
    x = lambda a: x0 + (a - 70) / 112 * (x1 - x0)
    y = lambda s: y0 + s / 2.1 * (y1 - y0)
    share = lambda a: 1 / math.tan(math.radians(a / 2)) ** 2
    c.polygon([(x(80), y0), (x(110), y0), (x(110), y1), (x(80), y1)], fill=tint(GIFT, 0.9), color=None)
    c.arrow((x0, y0), (x1 + 0.1, y0), color="ink", width=1.0)
    c.arrow((x0, y0), (x0, y1 + 0.15), color="ink", width=1.0)
    for a in range(80, 181, 20):
        c.segment((x(a), y0), (x(a), y0 - 0.1), color="ink", width=0.9)
        say(c, x(a), y0 - 0.33, rf"${a}°$", size="small")
    for s in (0, 0.5, 1, 1.5, 2):
        c.segment((x0, y(s)), (x0 - 0.1, y(s)), color="ink", width=0.9)
        say(c, x0 - 0.17, y(s), f"${s:.1f}$", pos="left", size="small")
    say(c, x0 + 0.15, y1 + 0.3, "strength in step divided by strength against each other", pos="right", size="small")
    say(c, (x0 + x1) / 2, y0 - 0.8, r"angle $\theta$ between the two carbon monoxide", size="small")
    c.path([(x(70.5 + k * 1.095), y(share(70.5 + k * 1.095))) for k in range(101)], color=GIFT, width=2.2)
    for a, words, up in ((90, "right angle: 1.00", 0.24), (100, "100°: 0.70", 0.24), (109.47, "tetrahedron: 0.50", 0.34), (120, "120°: 0.33", 0.16)):
        c.circle((x(a), y(share(a))), 0.09, fill=OTHER, color=OTHER, width=1.0)
        say(c, x(a) + 0.2, y(share(a)) + up, words, pos="right", size="small")
    c.segment((x0, y(0.7)), (x(100), y(0.7)), color=SHORE, width=1.0, dash="dashed")
    c.segment((x(100), y(0.7)), (x(100), y0), color=SHORE, width=1.0, dash="dashed")
    c.circle((x(180), y(0)), 0.09, fill=OTHER, color=OTHER, width=1.0)
    say(c, x(180) + 0.05, y(0) + 0.35, "in one line: 0", pos="left", size="small")
