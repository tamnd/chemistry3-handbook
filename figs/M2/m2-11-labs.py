"""M2 Chapter 11, labs, a wrong idea, a problem and the summary: the board of the die, the sheet of the data lab, an ion that flies through, a sensor and the way from hill to current."""

import numpy as np
from _m2_11 import *

SALT = ((1050, 4.4e-2), (1000, 1.8e-2), (950, 6.1e-3), (900, 2.4e-3), (800, 3.9e-4), (720, 1.1e-4), (650, 3.5e-5), (600, 1.1e-5), (550, 2.8e-6))


@figure("m2-11-lab-gap-with-a-die", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Left, six arrows from an empty place to its six neighbours with the numbers of the die: 1 right, 2 up to the right, 3 up to the left, 4 left, 5 down to the left, 6 down to the right. Right, a net of small dots in rows. A line follows the first eight throws of the printed list, 4 5 4 4 5 5 2 2, from the ring in the middle.")
def board(c):
    page(c, FULL, 3.3)
    at = net(2.3, 4.6, 1.35)
    for d, (i, j) in STEPS.items():
        p, q = at(0, 0), at(i, j)
        c.arrow((p[0] + 0.24 * (q[0] - p[0]), p[1] + 0.24 * (q[1] - p[1])), (p[0] + 0.72 * (q[0] - p[0]), p[1] + 0.72 * (q[1] - p[1])), color=RED, width=1.8)
        c.circle(q, 0.3, fill=tint(POS, 0.6), color=POS, width=0.9)
        words(c, *q, str(d))
    c.circle(at(0, 0), 0.26, fill="white", color=POS, width=1.6, dash="dashed")
    words(c, 2.3, 1.9, "the die says where")
    words(c, 2.3, 1.42, "the empty place goes")
    s = 0.62
    at = net(9.6, 4.35, s)
    for j in range(-6, 7):
        for i in range(-14, 15):
            x, y = at(i, j)
            if 5.3 < x < 13.1:
                c.circle((x, y), 0.055, fill="#B8BEC7", color="#B8BEC7", width=0.3)
    way = [at(*p) for p in follow(THROWS[0][:8])]
    c.path(way, color=RED, width=1.8)
    c.circle(way[0], 0.15, fill="white", color="ink", width=1.4)
    c.circle(way[-1], 0.15, fill=RED, color=RED, width=1.0)
    words(c, 9.2, 0.45, "the first throws of the list: 4 5 4 4 5 5 2 2")


@figure("m2-11-lab-two-slopes", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="An empty sheet with a grid. Along the bottom 1000 over T goes from 0.9 to 1.9, and at the side the logarithm of conductivity times temperature goes from minus 3 to 2. The first and the last of the nine points are drawn as rings.")
def sheet(c):
    page(c, FULL, 3.4)
    x, y, w, h = 1.5, 1.35, 11.3, 6.4
    for k in range(51):
        a = x + w * k / 50
        c.segment((a, y), (a, y + h), color="#DDE1E6" if k % 5 else "#AEB5BF", width=0.4 if k % 5 else 0.8)
    for k in range(26):
        b = y + h * k / 25
        c.segment((x, b), (x + w, b), color="#DDE1E6" if k % 5 else "#AEB5BF", width=0.4 if k % 5 else 0.8)
    at = plot(c, x, y, w, h, (0.9, 1.9), (-3, 2), [0.9 + 0.1 * k for k in range(11)], range(-3, 3), "1000 K / $T$", "log of $\\kappa T$, with $\\kappa$ in S/m", grid=False, xwords=[f"{0.9 + 0.1 * k:.1f}" for k in range(11)])
    for t, v in (SALT[0], SALT[-1]):
        dot(c, at(1000 / t, math.log10(v * t)), ROSE, 0.12, True)


@figure("m2-11-error-ion-flies-through", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Left, crossed out: one ion runs along a line from one end of a crystal to the other. Right, with a check mark: a line of ions in which each one makes a single step to the right.")
def flies(c):
    page(c, FULL, 2.1)
    s = 0.92
    for x0, bad in ((1.0, True), (7.75, False)):
        for y in (1.75, 3.45):
            for k in range(6):
                c.circle((x0 + s * k, y), 0.38, fill=tint(NEG, 0.8), color=NEG, width=0.9)
        if bad:
            ion(c, x0, 2.6, "Na+", 0.85)
            c.arrow((x0 + 0.4, 2.6), (x0 + 5 * s + 0.1, 2.6), color=RED, width=2.2)
            cross(c, x0 + 2.5 * s, 4.6, 0.24)
        else:
            for k in range(5):
                ion(c, x0 + s * k, 2.6, "Na+", 0.72)
                c.arrow((x0 + s * k + 0.29, 2.6), (x0 + s * k + 0.68, 2.6), color=RED, width=1.6)
            empty(c, x0 + 5 * s, 2.6, "Na+", 0.72)
            hook(c, x0 + 2.5 * s, 4.6, 0.26)
        words(c, x0 + 2.5 * s, 0.75, "one ion runs through" if bad else "all ions make one step")
    c.segment((6.73, 0.4), (6.73, 4.9), color=PALE, width=0.8)


@figure("m2-11-problem-sensor", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Voltage of a sensor in volts against the time from 0 to 10 seconds. It is 0.05 for the first 2 seconds, 0.80 from 2 to 5 seconds, 0.10 from 5 to 8 seconds, and 0.80 after that. The three levels are marked A, B and C.")
def exhaust(c):
    page(c, FULL, 2.4)
    at = plot(c, 1.45, 1.25, 10.8, 4.1, (0, 10), (0, 1), (0, 2, 4, 6, 8, 10), (0, 0.2, 0.4, 0.6, 0.8, 1), "time in s", "voltage in V")
    levels = ((0, 0.05), (2, 0.80), (5, 0.10), (8, 0.80))

    def f(t):
        v = levels[0][1]
        for (t0, a), (_, b) in zip(levels[1:], levels, strict=False):
            v += (a - b) / (1 + math.exp(-(t - t0) / 0.07))
        return v
    c.path([at(t, f(t)) for t in np.linspace(0, 10, 500)], color=ROSE, width=2.2)
    for t, v, n in ((1, 0.05, "A"), (3.5, 0.80, "B"), (6.5, 0.10, "C")):
        words(c, *[a + b for a, b in zip(at(t, v), (0, 0.3), strict=True)], n)
    note(c, 1.45, 0.35, "invented, sensor at 1000 K", "right")


@figure("m2-11-summary-walk", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Five small pictures in a row, joined by arrows: a hill between two places, a hop into an empty place, a crooked walk, a tilted row of hills with a current, and a frame with wide windows. Under them stand their names and their formulas.")
def summary(c):
    page(c, FULL, 2.35)
    xs = [1.45 + 2.64 * k for k in range(5)]
    for k, x in enumerate(xs):
        c.rounded_rect(x - 1.08, 2.75, x + 1.08, 5.6, 0.12, fill="white", color=GREY, width=0.9)
        if k:
            c.arrow((x - 1.54, 4.2), (x - 1.12, 4.2), color="ink", width=1.4)
    on = hill(c, xs[0] - 0.5, 3.2, 1.0, 1.7, ends=0.3, ink=TEAL, width=2.2)
    c.circle((on(0)[0], on(0)[1] + 0.15), 0.15, fill=tint(POS, 0.5), color=POS, width=1.0)
    for i in range(3):
        for up in (-1, 1):
            c.circle((xs[1] - 0.7 + 0.7 * i, 4.17 + 0.72 * up), 0.29, fill=tint(NEG, 0.8), color=NEG, width=0.8)
    ion(c, xs[1] - 0.42, 4.17, "Na+", 0.58)
    empty(c, xs[1] + 0.45, 4.17, "Na+", 0.58)
    c.arrow((xs[1] - 0.17, 4.17), (xs[1] + 0.2, 4.17), color=RED, width=1.6)
    at = net(xs[2] + 0.15, 4.2, 0.24)
    pts = [at(*p) for p in walk(random.Random(12), 40)]
    mx, my = [(max(p[k] for p in pts) + min(p[k] for p in pts)) / 2 for k in (0, 1)]
    pts = [(p[0] - mx + xs[2], p[1] - my + 4.17) for p in pts]
    c.path(pts, color=RED, width=1.1)
    dot(c, pts[0], "ink", 0.1, True)
    dot(c, pts[-1], RED, 0.1)
    hill(c, xs[3] - 0.62, 3.75, 0.62, 0.9, n=2, tilt=0.2, ends=0.25, ink=TEAL, width=2.0)
    c.arrow((xs[3] - 0.5, 5.15), (xs[3] + 0.55, 5.15), color=ROSE, width=2.4)
    for i in range(3):
        for up in (-1, 1):
            c.circle((xs[4] - 0.7 + 0.7 * i, 4.17 + 0.78 * up), 0.24, fill=tint(OTHERNEG, 0.8), color=OTHERNEG, width=0.8)
    for i, full in enumerate((1, 0, 0, 0)):
        c.circle((xs[4] - 0.75 + 0.5 * i, 4.17), 0.17, fill=tint(POS, 0.45) if full else "white", color=POS, width=1.0, **({} if full else {"dash": "dashed"}))
    for x, t, f in zip(xs, ("a hill", "a hop", "a walk", "a current", "a good path"), ("$E_\\mathrm{m}$", "$\\Gamma = \\nu_0\\,\\mathrm{e}^{-E_\\mathrm{m}/k_\\mathrm{B}T}$", "$D = \\Gamma s^2/6$", "$\\kappa = nq^2D/k_\\mathrm{B}T$", "places, windows"), strict=True):
        words(c, x, 2.2, t)
        words(c, x, 1.4, f)
