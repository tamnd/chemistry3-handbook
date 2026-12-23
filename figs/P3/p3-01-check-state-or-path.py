"""P3, Chapter 1, fig:zer-check-state-or-path. Eight quantities of a gas in a cylinder, for the question if each is a state function."""

import math

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_01 import STEEL

from chb.figlib import WIDE, figure

W, H = WIDE + 0.55, 2.6


def clock(c, x, y, r, a, b=None):
    c.circle((x, y), r, color="ink", width=1.1, fill="white")
    for k in range(12):
        t = math.radians(30 * k)
        c.segment((x + 0.82 * r * math.cos(t), y + 0.82 * r * math.sin(t)), (x + 0.94 * r * math.cos(t), y + 0.94 * r * math.sin(t)), color="ink", width=0.5)
    for angle, part in ((a, 0.7), (b, 0.45)):
        if angle is not None:
            t = math.radians(angle)
            c.segment((x, y), (x + part * r * math.cos(t), y + part * r * math.sin(t)), color="ink", width=1.2)


def gauge(c, x, y):
    clock(c, x, y + 0.1, 0.5, 60)
    c.segment((x, y - 0.4), (x, y - 0.62), color="ink", width=2.4)


def box(c, x, y, fill=None, w=0.5, h=0.45):
    c.polygon([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], color="ink", width=1.1, fill=fill or "white")


def volume(c, x, y):
    box(c, x, y, fill=tint(WORK, 0.8))
    c.arrow((x - 0.44, y), (x + 0.44, y), color=WORK, width=0.9, both=True)


def heat(c, x, y):
    box(c, x + 0.35, y)
    c.arrow((x - 0.85, y), (x + 0.3, y), color=HEAT, width=2.2)


def dots(c, x, y, moving):
    box(c, x, y)
    for k, (dx, dy) in enumerate(((-0.3, -0.2), (0.05, 0.2), (0.25, -0.25), (-0.25, 0.22), (0.32, 0.12))):
        c.circle((x + dx, y + dy), 0.075, color=None, fill=GREY, n=16)
        if moving:
            t = 1.3 * k + 0.4
            c.arrow((x + dx, y + dy), (x + dx + 0.24 * math.cos(t), y + dy + 0.24 * math.sin(t)), color="ink", width=0.6)


def work(c, x, y):
    c.path([(x - 0.6, y + 0.45), (x - 0.6, y - 0.45), (x + 0.6, y - 0.45)], color="ink", width=1.1)
    c.segment((x - 0.6, y + 0.45), (x + 0.6, y + 0.45), color="ink", width=1.1)
    c.polygon([(x, y - 0.42), (x + 0.14, y - 0.42), (x + 0.14, y + 0.42), (x, y + 0.42)], fill=STEEL, color=None)
    c.arrow((x + 0.18, y), (x + 0.98, y), color=WORK, width=2.0)


def thermometer(c, x, y):
    c.rounded_rect(x - 0.09, y - 0.35, x + 0.09, y + 0.6, 0.08, color="ink", width=0.9, fill="white")
    c.circle((x, y - 0.42), 0.17, color="ink", width=0.9, fill=HEAT)
    c.segment((x, y - 0.4), (x, y + 0.2), color=HEAT, width=2.0)


CARDS = (("pressure", gauge), ("volume", volume), ("heat taken up", heat), ("internal energy", lambda c, x, y: dots(c, x, y, True)),
         ("work done", work), ("density", lambda c, x, y: dots(c, x, y, False)), ("time it took", lambda c, x, y: clock(c, x, y, 0.55, 90, 210)), ("temperature", thermometer))


@figure("p3-01-check-state-or-path", size=(W, H), kind="drawing",
        alt="Eight cards with a small drawing and a name: pressure, volume, heat taken up, internal energy, work done, density, time it took, temperature.")
def cards(c):
    page(c, W, H)
    w, h = 2.54 * W / 4, 2.54 * H / 2
    for k, (name, draw) in enumerate(CARDS):
        x, y = w * (k % 4 + 0.5), h * (1.5 - k // 4)
        c.rounded_rect(x - w / 2 + 0.1, y - h / 2 + 0.1, x + w / 2 - 0.1, y + h / 2 - 0.1, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.96))
        draw(c, x, y + 0.35)
        c.text((x, y - 1.05), STRUT + name)
