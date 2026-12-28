"""M3, Chapter 3, Section 3.4 and its problems: the mass while a solid gets hot. The heights are computed from formulas."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m3_03 import (
    BLUE,
    CLAY,
    EDGE,
    GREY,
    SEA,
    VIOLET,
    bell,
    bold,
    ce,
    curve,
    loss,
    page,
    rows,
    say,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

HEAT = "temperature in °C"


def grid(c, place, xr, yr, xs, ys, x="", y="", minor=()):
    """A graph with a light net, numbers along both axes and the names of the axes outside."""
    f = ph.Frame(c, xr, yr, box=place)
    for v in minor:
        c.segment(f(xr[0], v), f(xr[1], v), color="#E2E8F0", width=0.5)
    for v in xs:
        c.segment(f(v, yr[0]), f(v, yr[1]), color="#CBD5E1", width=0.6)
        say(c, f(v, 0)[0], place[1] - 0.28, f"{v:g}")
    for v in ys:
        c.segment(f(xr[0], v), f(xr[1], v), color="#CBD5E1", width=0.6)
        say(c, place[0] - 0.12, f(0, v)[1], f"{v:g}", pos="left")
    c.path([f(xr[0], yr[1]), f(xr[0], yr[0]), f(xr[1], yr[0])], color="ink", width=0.8)
    if x:
        say(c, (place[0] + place[2]) / 2, place[1] - 0.8, x)
    if y:
        say(c, place[0] - 0.75, place[3] + 0.32, y, pos="right")
    return f


T = np.linspace(20, 1000, 700)


@figure("m3-03-mass-goes-down", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The mass in percent against the temperature up to 1000 degrees Celsius. The line of the plate stays at 100. The curve of the powder falls "
            "between about 230 and 400 degrees, with a bend near 77 percent, and stays at 65.4 percent. Two rings mark the bend and the end.")
def goes(c):
    page(c, FULL, 2.9)
    f = grid(c, (1.15, 1.2, 12.0, 6.6), (0, 1000), (60, 104), range(0, 1001, 200), (60, 70, 80, 90, 100), HEAT, "mass in percent")
    c.path(f.pts([20, 1000], [100, 100]), color=CLAY, width=2.0)
    c.path(f.pts(T, 100 * curve("Al(OH)3", T)), color=BLUE, width=1.8)
    say(c, *(f(800, 100) + np.array([0, -0.32])), "the plate", color=CLAY)
    first = 100 * (1 - loss.steps("Al(OH)3")[0][0])
    end = 100 * (1 - loss.loss("Al(OH)3"))
    at = float(T[np.argmin(abs(100 * curve("Al(OH)3", T) - first))])
    for (x, y), words, side in (((at, first), f"{first:.1f}", (0.25, 0.12)), ((600, end), f"{end:.1f}", (0, 0.36))):
        c.circle(f(x, y), 0.12, fill="white", color=BLUE, width=1.4)
        say(c, *(f(x, y) + np.array(side)), words, pos="right" if side[0] else "center")
    say(c, *(f(800, end) + np.array([0, 0.36])), "the powder", color=BLUE)


@figure("m3-03-step-to-formula", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left a bar for 100 grams of powder, divided into 34.6 grams that left and 65.4 grams that stayed. Arrows lead to the right: 34.6 divided by "
            "18.015 is 1.921 of water, and 65.4 divided by 101.96 is 0.6414 of Al2O3. Last: three water for one Al2O3, so two Al(OH)3.")
def formula(c):
    page(c, FULL, 2.3)
    x0, x1, y0, y1 = 0.35, 1.75, 0.45, 5.0
    cut = y0 + 0.654 * (y1 - y0)
    c.path([(x0, y0), (x1, y0), (x1, cut), (x0, cut)], color=CLAY, width=1.0, closed=True, fill=tint(CLAY, 0.7))
    c.path([(x0, cut), (x1, cut), (x1, y1), (x0, y1)], color=BLUE, width=1.0, closed=True, fill=tint(BLUE, 0.85), dash="dashed")
    say(c, 1.05, 5.4, "100 g")
    rows(c, 1.95, (cut + y1) / 2 + 0.2, ["left:", "34.6 g"], pos="right", step=0.42)
    rows(c, 1.95, (cut + y0) / 2 + 0.2, ["stayed:", "65.4 g"], pos="right", step=0.42)
    top, low = (cut + y1) / 2, (cut + y0) / 2
    c.arrow((3.45, top), (5.55, top), color=GREY, width=1.0)
    say(c, 4.5, top + 0.3, "÷ 18.015")
    c.arrow((3.45, low), (5.55, low), color=GREY, width=1.0)
    say(c, 4.5, low + 0.3, "÷ 101.96")
    for y, n, what, hue in ((top, "1.921", ce("H2O"), BLUE), (low, "0.6414", ce("Al2O3"), CLAY)):
        c.rounded_rect(5.7, y - 0.55, 7.7, y + 0.55, 0.1, color=hue, width=1.0, fill="white")
        rows(c, 6.7, y + 0.21, [n, what], step=0.44)
    c.path([(7.7, top), (8.2, top), (8.2, low), (7.7, low)], color=GREY, width=1.0)
    c.arrow((8.2, 2.9), (8.75, 2.9), color=GREY, width=1.0)
    rows(c, 11.1, 4.15, [r"$1.921 / 0.6414 = 2.99$", "", "3 " + ce("H2O") + " for 1 " + ce("Al2O3")], step=0.46)
    c.arrow((11.1, 2.8), (11.1, 2.2), color=GREY, width=1.0)
    c.rounded_rect(9.9, 1.2, 12.3, 2.05, 0.1, color=EDGE, width=1.2, fill="#F1F5F9")
    say(c, 11.1, 1.62, bold("2 ") + ce("Al(OH)3"))


@figure("m3-03-two-curves-one-oven", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two pairs of curves. On the left, aluminium hydroxide: the mass falls in two steps, and below it the heat curve has two hills at the same "
            "temperatures. On the right, quartz: the mass is a level line, and below it the heat curve has one small hill at 573 degrees Celsius.")
def two(c):
    page(c, FULL, 2.8)
    for k, title in enumerate((ce("Al(OH)3"), "quartz")):
        x0 = 2.2 + 5.7 * k
        place = (x0, 3.9, x0 + 5.0, 6.2)
        say(c, x0 + 2.5, 6.75, title)
        f = ph.Frame(c, (0, 800), (55, 106), box=place)
        g = ph.Frame(c, (0, 800), (-0.1, 1.25), box=(x0, 1.15, x0 + 5.0, 3.45))
        t = np.linspace(20, 800, 800)
        for q in (f, g):
            for v in range(0, 801, 200):
                c.segment(q(v, q.yr[0]), q(v, q.yr[1]), color="#E2E8F0", width=0.6)
            c.path([q(0, q.yr[1]), q(0, q.yr[0]), q(800, q.yr[0])], color="ink", width=0.8)
        for v in range(0, 801, 200):
            say(c, g(v, 0)[0], 0.87, f"{v}")
        if k == 0:
            steps = loss.steps("Al(OH)3")
            c.path(f.pts(t, 100 * curve("Al(OH)3", t)), color=CLAY, width=1.8)
            m = curve("Al(OH)3", t)
            rate = -np.gradient(m, t)
            c.path(g.pts(t, rate / rate.max()), color=VIOLET, width=1.6)
            for _, at, _ in steps:
                c.segment(f(at, 55), (f(at, 0)[0], g(0, 1.0)[1]), color=GREY, width=0.7, dash="dashed")
        else:
            c.path(f.pts([20, 800], [100, 100]), color=CLAY, width=1.8)
            c.path(g.pts(t, 0.4 * bell(t, 573, 22)), color=VIOLET, width=1.6)
            say(c, *(g(573, 0.4) + np.array([0, 0.32])), "573 °C")
    say(c, 1.4, 5.05, "mass")
    rows(c, 1.3, 2.75, ["heat", "taken in"], step=0.4)
    say(c, 7.55, 0.32, HEAT)


@figure("m3-03-check-read-the-step", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Mass in percent against the temperature for two powders, with a net to read them. The upper curve falls in one step between 400 and 600 degrees and "
            "stays near 85 percent. The lower one falls between 230 and 400 degrees and stays near 65 percent.")
def check(c):
    page(c, FULL, 2.7)
    f = grid(c, (1.15, 1.2, 12.4, 6.1), (0, 800), (60, 102), range(0, 801, 100), (60, 70, 80, 90, 100), HEAT, "mass in percent", minor=(65, 75, 85, 95))
    t = np.linspace(20, 800, 600)
    for solid, hue, words in (("AlO(OH)", SEA, "upper powder"), ("Al(OH)3", BLUE, "lower powder")):
        y = 100 * curve(solid, t)
        c.path(f.pts(t, y), color=hue, width=1.8)
        say(c, *(f(700, y[-1]) + np.array([0, 0.34])), words, color=hue)


@figure("m3-03-problem-which-hydroxide", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The mass in milligrams against the temperature. It begins at 40.0, falls from about 230 degrees on, has a bend near 31 and stays at 26 above 400 degrees. "
            "The net has a line for each milligram.")
def hydroxide(c):
    page(c, FULL, 2.8)
    f = grid(c, (1.15, 1.2, 12.4, 6.35), (0, 800), (24, 41), range(0, 801, 100), range(24, 41, 2), HEAT, "mass in mg", minor=range(25, 41, 2))
    t = np.linspace(20, 800, 600)
    c.path(f.pts(t, 40 * curve("Al(OH)3", t)), color=EDGE, width=1.8)
