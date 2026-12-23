"""I1, Chapter 7, the two labs: beans on the paper of ethane and diborane, and five lines with their sum."""

import math

import numpy as np
from _i1_07 import DATA, SMALL, ce, page, rect
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
BEAN = "#EFE7CB"


def bean(c, p, angle=0.0, s=0.17):
    """A bean of the length 2 s: a bent oval."""
    a = math.radians(angle)
    u, n = np.array((math.cos(a), math.sin(a))), np.array((-math.sin(a), math.cos(a)))
    pts = []
    for t in np.linspace(0, 2 * math.pi, 28, endpoint=False):
        x, y = s * math.cos(t), 0.52 * s * math.copysign(abs(math.sin(t)) ** 0.7, math.sin(t))
        pts.append(np.array(p) + x * u + (y + 0.38 * s * (0.4 - (x / s) ** 2)) * n)
    c.polygon(pts, fill=BEAN, color="ink", width=0.5)


def beans(c, p, q, gap=0.27):
    """A pair of beans across the middle of the link from p to q."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array((-u[1], u[0]))
    for s in (-0.5, 0.5):
        bean(c, (p + q) / 2 + s * gap * n, math.degrees(math.atan2(u[1], u[0])))


@figure("i1-07-lab-beans-diborane", size=(FULL, 2.7), kind="drawing",
        alt="Two sheets of paper. Left, ethane: two circles C and six circles H with seven drawn links, and two beans on each link. Right, diborane before the "
            "trial: two circles B and nothing between them. At the edge six small loose papers with H and twelve beans in a heap.")
def table(c):
    page(c, FULL, 2.7)
    rect(c, 0.1, 0.95, 6.35, 6.7, fill="#FFFDF6", color="muted")
    rect(c, 6.95, 0.95, 13.35, 6.7, fill="#FFFDF6", color="muted")
    a, b, y = 2.15, 4.3, 3.85
    count = 0
    ends = [((a, y), (a + 1.45 * math.cos(t), y + 1.45 * math.sin(t))) for t in np.radians((90, 180, 270))]
    ends += [((b, y), (b + 1.45 * math.cos(t), y + 1.45 * math.sin(t))) for t in np.radians((90, 0, 270))]
    for p, q in [((a, y), (b, y)), *ends]:
        c.segment(p, q, width=1.2)
        beans(c, *((np.array(p) + 0.12 * (np.array(q) - p), q) if q != (b, y) else (p, q)))
        count += 2
    assert count == 14
    for x in (a, b):
        c.circle((x, y), 0.42, fill="white", width=1.2)
        c.label((x, y), "C", pos="center", gap=0)
    for _, q in ends:
        c.circle(q, 0.28, fill="white", width=1.0)
        c.label(q, "H", pos="center", gap=0, size=SMALL)
    for x in (8.75, 10.7):
        c.circle((x, y + 0.6), 0.42, fill="white", width=1.2)
        c.label((x, y + 0.6), "B", pos="center", gap=0)
    rng = np.random.default_rng(3)
    for i in range(6):
        x, h, t = 12.35 + 0.15 * (-1) ** i, 6.1 - 0.78 * i, math.radians(rng.uniform(-18, 18))
        k = np.array([(-0.28, -0.28), (0.28, -0.28), (0.28, 0.28), (-0.28, 0.28)]) @ np.array([(math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))])
        c.polygon(k + (x, h), fill="#EEF3FA", color="ink", width=0.8)
        c.label((x, h), "H", pos="center", gap=0, size=SMALL)
    for i in range(12):
        bean(c, (8.1 + 0.52 * (i % 6) + 0.12 * (i // 6), 2.15 - 0.42 * (i // 6)), rng.uniform(-60, 60))
    c.label((3.2, 0.45), ce("C2H6") + r":\ 14", pos="center", gap=0)
    c.label((10.15, 0.45), ce("B2H6") + r":\ 12", pos="center", gap=0)


@figure("i1-07-data-aluminium-ph", size=(FULL, 3.4), kind="graph",
        alt="A graph of the logarithm of the dissolved aluminium against pH from 3 to 12. Five straight coloured lines, each with its species: slopes minus 3, minus "
            "2, minus 1, zero and plus 1. Black points for the sum of all five lie on the highest line at pH 4 and 9 and above it between. Two broken "
            "grey lines, slopes minus 3 and plus 1, belong to the first source.")
def five(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (3, 12), (-11, 0), box=(1.3, 1.25, 13.1, 8.0))
    for v in range(-10, 1, 2):
        c.segment(f(3, v), f(12, v), color="light", width=0.5)
        c.label(f(3, v), str(v), pos="left", gap=4, size=SMALL)
    for x in range(3, 13):
        c.segment(f(x, -11), f(x, -11) - (0, 0.1), width=0.8)
        c.label(f(x, -11), str(x), pos="below", gap=5, size=SMALL)

    def line(at0, slope, **kw):
        xs = [x for x in np.linspace(3, 12, 901) if -11 <= at0 + slope * x <= 0]
        c.segment(f(xs[0], at0 + slope * xs[0]), f(xs[-1], at0 + slope * xs[-1]), **kw)

    k1, k2 = DATA.walls()
    line(k1, -3, color="#9CA3AF", width=1.6, dash="dashed")
    line(k2, 1, color="#9CA3AF", width=1.6, dash="dashed")
    colours = {3: "#B45309", 2: "#BE123C", 1: "#7C3AED", 0: "#15803D", -1: "#1D4ED8"}
    names = {3: "Al^3+", 2: "AlOH^2+", 1: "Al(OH)2^+", 0: "Al(OH)3", -1: "Al(OH)4^-"}
    where = {3: (6.05, "left"), 2: (6.55, "right"), 1: (8.1, "above right"), 0: (11.0, "below"), -1: (10.8, "below right")}
    for name, at0 in DATA.lines().items():
        z = DATA.CHARGE[name]
        line(at0, -z, color=colours[z], width=2.0)
        x, pos = where[z]
        c.label(f(x, at0 - z * x), ce(names[z]), pos=pos, gap=5, size=SMALL, color=colours[z])
    for x in (4, 5, 6, 7, 9):
        each = DATA.species(x)
        total = math.log10(sum(each.values()))
        assert total >= math.log10(max(each.values()))
        c.circle(f(x, total), 0.11, fill="ink", color="white", width=0.7)
    c.segment(f(3, -11), f(12, -11), width=1.0)
    c.segment(f(3, -11), f(3, 0), width=1.0)
    c.label((0.1, 8.3), r"\log c", pos="right", gap=0)
    c.text((13.1, 0.3), "pH", pos="left", gap=0)
    c.circle((6.9, 7.45), 0.11, fill="ink", color="white", width=0.7)
    c.text((7.15, 7.45), "sum of all five", pos="right", gap=0, size=SMALL)
    c.segment((6.5, 6.9), (7.05, 6.9), color="#9CA3AF", width=1.6, dash="dashed")
    c.text((7.15, 6.9), "the first source", pos="right", gap=0, size=SMALL)


