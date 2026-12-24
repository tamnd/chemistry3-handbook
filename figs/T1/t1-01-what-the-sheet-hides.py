"""T1, Chapter 1. Six things that no box on a flow sheet shows: size, height, noise, people, danger, price."""

import math

from _t1 import BACK, ENERGY, GONE, GREY, LINE, MASS, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 3.3


def person(c, x, y, s=1.0, ink=MASS):
    """A person as a sign: a head and a coat, with the feet at (x, y). At s = 1 the sign is 0.95 cm high."""
    c.circle((x, y + 0.8 * s), 0.14 * s, color=None, fill=ink)
    c.path([(x - 0.13 * s, y), (x - 0.2 * s, y + 0.6 * s), (x + 0.2 * s, y + 0.6 * s), (x + 0.13 * s, y)], closed=True, color=None, fill=ink)


def cylinder(c, x, y, r, h, fill):
    """A standing vessel with its foot at (x, y)."""
    e = 0.25 * r
    ring = [(x + r * math.cos(t), y + e * math.sin(t)) for t in [math.pi + math.pi * i / 24 for i in range(25)]]
    top = [(x + r * math.cos(t), y + h + e * math.sin(t)) for t in [2 * math.pi * i / 48 for i in range(48)]]
    c.path([*ring, (x + r, y + h), (x - r, y + h)], closed=True, color=None, fill=fill)
    c.path([(x - r, y + h), *ring, (x + r, y + h)], width=1.0)
    c.path(top, closed=True, width=1.0, fill=tint(GREY, 0.85))


@figure("t1-01-what-the-sheet-hides", size=(FULL, H), kind="drawing",
        alt="Six small pictures. Size: a vessel many times as tall as the person next to it, beside a tiny drum. Height: a person on a platform at the top of a long ladder. Noise: a machine with waves going out and an ear that is covered. People: three persons, two bright and one dark, under a sun and a moon. Danger: a triangle with an exclamation mark, over steam and a wet floor. Price: a stack of coins beside a much smaller one.")
def way(c):
    page(c, FULL, H)
    w, h = 13.46 / 3, 2.54 * H / 2
    for k in (1, 2):
        c.segment((k * w, 0.1), (k * w, 2 * h - 0.1), color=tint(GREY, 0.5), width=0.6, layer=BACK)
    c.segment((0.1, h), (13.36, h), color=tint(GREY, 0.5), width=0.6, layer=BACK)
    names = ("size", "height", "noise", "people", "danger", "price")
    at = [(w * (k % 3), h * (1 - k // 3)) for k in range(6)]
    for (x, y), name in zip(at, names):
        words(c, x + w / 2, y + 0.33, name)
        c.segment((x + 0.4, y + 0.72), (x + w - 0.4, y + 0.72), color=GREY, width=0.9)
    # size: one vessel, one drum, one person
    x, y = at[0]
    cylinder(c, x + 1.55, y + 0.94, 0.8, 2.6, tint(MASS, 0.7))
    person(c, x + 2.95, y + 0.74, 0.55)
    cylinder(c, x + 3.65, y + 0.8, 0.22, 0.32, tint(MASS, 0.7))
    # height: a ladder and a platform with a rail
    x, y = at[1]
    for d in (0, 0.36):
        c.segment((x + 1.3 + d, y + 0.72), (x + 1.3 + d, y + 3.2), width=1.1)
    for i in range(1, 12):
        c.segment((x + 1.3, y + 0.72 + 0.2 * i), (x + 1.66, y + 0.72 + 0.2 * i), width=0.8)
    c.path([(x + 1.66, y + 2.8), (x + 3.5, y + 2.8), (x + 3.5, y + 2.68), (x + 1.66, y + 2.68)], closed=True, width=0.8, fill=tint(GREY, 0.5))
    c.segment((x + 3.3, y + 2.68), (x + 3.3, y + 0.72), width=1.1)
    for q in (3.1, 3.28):
        c.segment((x + 1.9, y + q), (x + 3.5, y + q), color=GREY, width=0.8, layer=BACK)
    for q in (1.9, 2.7, 3.5):
        c.segment((x + q, y + 2.8), (x + q, y + 3.28), color=GREY, width=0.8, layer=BACK)
    person(c, x + 2.35, y + 2.82, 0.85)
    # noise: a machine, waves, a head with ear muffs
    x, y = at[2]
    c.path([(x + 0.5, y + 0.74), (x + 1.5, y + 0.74), (x + 1.5, y + 1.9), (x + 0.5, y + 1.9)], closed=True, width=1.1, fill=tint(GREY, 0.7))
    c.circle((x + 1.0, y + 1.32), 0.33, width=1.0, fill="white")
    c.circle((x + 1.0, y + 1.32), 0.06, color=None, fill=GREY)
    for r in (0.75, 1.05, 1.35):
        c.path([(x + 1.0 + r * math.cos(t), y + 1.4 + r * math.sin(t)) for t in [math.radians(a) for a in range(-22, 48, 4)]], color=ENERGY,
               width=1.2)
    hx, hy = x + 3.35, y + 1.95
    c.path([(hx - 0.55, y + 0.74), (hx - 0.5, y + 1.15), (hx - 0.2, y + 1.38), (hx + 0.2, y + 1.38), (hx + 0.5, y + 1.15),
            (hx + 0.55, y + 0.74)], closed=True, color=None, fill=MASS)
    c.circle((hx, hy), 0.45, color=None, fill=MASS)
    c.path([(hx + 0.52 * math.cos(t), hy + 0.52 * math.sin(t)) for t in [math.pi * i / 24 for i in range(25)]], color=GONE, width=2.2)
    for s in (-1, 1):
        c.rounded_rect(hx + s * 0.5 - 0.11, hy - 0.25, hx + s * 0.5 + 0.11, hy + 0.2, 0.09, color=None, fill=GONE)
    # people: a shift by day and one by night
    x, y = at[3]
    c.path([(x + 0.4, y + 0.74), (x + w / 2, y + 0.74), (x + w / 2, y + 3.75), (x + 0.4, y + 3.75)], closed=True, color=None,
           fill=tint("#F2B705", 0.8), layer=BACK)
    c.path([(x + w / 2, y + 0.74), (x + w - 0.4, y + 0.74), (x + w - 0.4, y + 3.75), (x + w / 2, y + 3.75)], closed=True, color=None,
           fill=tint(MASS, 0.35), layer=BACK)
    c.circle((x + 1.3, y + 3.1), 0.27, color=None, fill="#F2B705")
    mx, my = x + 3.2, y + 3.1
    outer = [(mx + 0.3 * math.cos(math.radians(a)), my + 0.3 * math.sin(math.radians(a))) for a in range(60, 301, 10)]
    inner = [(mx + 0.15 + 0.26 * math.cos(math.radians(a)), my + 0.26 * math.sin(math.radians(a))) for a in range(270, 89, -10)]
    c.path([*outer, *inner], closed=True, color=None, fill="white")
    for q in (0.85, 1.6):
        person(c, x + q, y + 0.76, 1.6)
    person(c, x + 3.2, y + 0.76, 1.6, "white")
    # danger: the sign, steam and a wet floor
    x, y = at[4]
    a, b = x + w / 2, y + 2.05
    c.path([(a - 1.05, b), (a + 1.05, b), (a, b + 1.7)], closed=True, color=LINE, width=2.4, fill=tint("#F2B705", 0.5))
    c.path([(a - 0.09, b + 1.15), (a + 0.09, b + 1.15), (a + 0.05, b + 0.5), (a - 0.05, b + 0.5)], closed=True, color=None, fill="ink")
    c.circle((a, b + 0.29), 0.09, color=None, fill="ink")
    for q in (0.75, 1.05, 1.35):
        c.path([(x + q + 0.07 * math.sin(9 * t), y + 0.95 + 0.85 * t) for t in [i / 24 for i in range(25)]], color=ENERGY, width=1.0, arrow="->")
    c.path([(x + 3.2 + 0.8 * math.cos(t), y + 0.95 + 0.14 * math.sin(t)) for t in [2 * math.pi * i / 48 for i in range(48)]], closed=True,
           color=WATER, width=0.8, fill=tint(WATER, 0.6))
    # price: two stacks of coins
    x, y = at[5]
    for q, n in ((1.45, 13), (3.1, 3)):
        for i in range(n):
            c.rounded_rect(x + q - 0.5, y + 0.76 + 0.2 * i, x + q + 0.5, y + 0.94 + 0.2 * i, 0.07, width=0.7, fill=tint("#F2B705", 0.35))
