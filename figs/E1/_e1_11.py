"""Shared by the figures of E1, Chapter 11: the lithium-ion cell, the lamp and the screen.

Three travellers have the same form in all pictures. A lithium ion is a purple ball with a plus, an electron is a small
blue ball with a minus, and light is a wavy arrow whose colour is named in words beside it. The carbon side is drawn as
dark sheets, the oxide side as teal sheets with red dots for oxygen.
"""

import csv
import math

from _e1 import METAL, MINUS, polar, sign

from chb.figlib import BACK, FILL, tint

STRUT = r"\strut "
CARBON, OXIDE, OXYGEN = "#374151", "#0F766E", "#B91C1C"
LIQUID, WIRE, CASE = "#EAF3F8", "#52525B", "#D4D4D8"
LIGHT = {"blue": "#1D4ED8", "yellow": "#CA8A04", "green": "#15803D", "red": "#DC2626", "warm": "#B45309", "violet": "#6D28D9"}
HC = 1240.0                                    # eV nm, the rounded number of the text
NIGHT = "#161A22"                              # the dark ground of a strip


def box(c, x0, y0, x1, y1, fill=None, color="ink", width=0.8, layer=FILL, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=width, fill=fill, layer=layer, dash=dash)


def words(c, x, y, lines, pos="center", gap=0.42, **kw):
    """Lines of words, one under the other, with the middle of the block at the height y."""
    lines = [lines] if isinstance(lines, str) else lines
    for k, t in enumerate(lines):
        c.text((x, y + gap * ((len(lines) - 1) / 2 - k)), STRUT + t, pos=pos, **kw)


def lithium(c, p, r=0.17):
    c.circle(p, r, fill=METAL, color="white", width=0.5)
    sign(c, p, 0.55 * r, 1)


def electron(c, p, r=0.11):
    c.circle(p, r, fill=MINUS, color="white", width=0.4)
    sign(c, p, 0.6 * r, -1)


def photon(c, p, q, colour, amp=0.1, waves=5, width=1.3):
    """Light from p to q as a wave with an arrow at its end."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    long, n = d - 0.24, 24 * waves
    pts = []
    for k in range(n + 1):
        t = k / n
        s = amp * math.sin(2 * math.pi * waves * t) * min(1, 6 * (1 - t), 6 * t + 0.2)
        pts.append((p[0] + u[0] * long * t - u[1] * s, p[1] + u[1] * long * t + u[0] * s))
    c.path(pts, color=colour, width=width)
    c.arrow(pts[-1], q, color=colour, width=width)


def carbon(c, x0, y0, x1, y1, sheets=4):
    """The carbon side: thin dark sheets with room between them. Gives the heights of the rooms."""
    box(c, x0, y0, x1, y1, fill=tint(CARBON, 0.86), color=CARBON, width=0.6)
    step = (y1 - y0) / sheets
    for k in range(sheets + 1):
        c.segment((x0, y0 + k * step), (x1, y0 + k * step), color=CARBON, width=1.8)
    return [y0 + (k + 0.5) * step for k in range(sheets)]


def oxide(c, x0, y0, x1, y1, sheets=4):
    """The oxide side: teal sheets with red dots on both faces. Gives the heights of the rooms."""
    box(c, x0, y0, x1, y1, fill=tint(OXIDE, 0.86), color=OXIDE, width=0.6)
    step = (y1 - y0) / sheets
    for k in range(sheets + 1):
        y = y0 + k * step
        c.segment((x0, y), (x1, y), color=OXIDE, width=2.6)
        n = max(2, round((x1 - x0) / 0.3))
        for i in range(n):
            x = x0 + (x1 - x0) * (i + 0.5) / n
            for s in (-0.075, 0.075):
                if y0 <= y + s <= y1:
                    c.circle((x, y + s), 0.045, fill=OXYGEN, color=None)
    return [y0 + (k + 0.5) * step for k in range(sheets)]


def phone(c, x, y, h, on=True, screen=None):
    """A phone seen from the front, with its middle at (x, y)."""
    w = 0.52 * h
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.09 * h, color="ink", width=0.9, fill="#3F3F46", layer=FILL)
    k = 0.07 * h
    box(c, x - w / 2 + k, y - h / 2 + k, x + w / 2 - k, y + h / 2 - k, fill=screen or ("#DBEAFE" if on else "#18181B"), color=None)


def plug(c, x, y, s=0.5):
    """A charger: a small box with two pins at its right."""
    c.rounded_rect(x - s, y - 0.7 * s, x + 0.6 * s, y + 0.7 * s, 0.2 * s, color="ink", width=0.9, fill="white", layer=FILL)
    for dy in (-0.32, 0.32):
        c.segment((x + 0.6 * s, y + dy * s), (x + 1.15 * s, y + dy * s), color="ink", width=1.8)


def lamp(c, x, y, s=1.0, on=False, colour="#FDE68A"):
    """A lamp for a socket: a round glass on a screw base. The middle of the glass is at (x, y)."""
    pts = [polar((x, y), a, 0.62 * s) for a in range(-52, 233, 5)]
    pts += [(x - 0.24 * s, y - 0.8 * s), (x + 0.24 * s, y - 0.8 * s)]
    c.path(pts, closed=True, color="ink", width=0.9, fill=colour if on else "white", layer=FILL)
    for k in range(3):
        box(c, x - 0.22 * s, y - (0.93 + 0.12 * k) * s, x + 0.22 * s, y - (0.82 + 0.12 * k) * s, fill="#A1A1AA", width=0.5)
    if on:
        for a in range(-20, 201, 44):
            c.segment(polar((x, y), a, 0.76 * s), polar((x, y), a, 1.0 * s), color=LIGHT["warm"], width=1.2)


def battery(c, x0, y0, x1, y1, share=None, colour=OXIDE):
    """A battery that lies, with its plus end at the right. share fills it from the left, from 0 to 1."""
    c.rounded_rect(x0, y0, x1, y1, 0.1, color="ink", width=1.0, fill="white", layer=FILL)
    h = y1 - y0
    box(c, x1, y0 + 0.3 * h, x1 + 0.12 * h, y1 - 0.3 * h, fill="ink")
    if share:
        box(c, x0 + 0.07, y0 + 0.07, x0 + 0.07 + share * (x1 - x0 - 0.14), y1 - 0.07, fill=tint(colour, 0.6), color=None)


def cross(c, x, y, s=0.4, colour="#B91C1C", width=2.6):
    c.segment((x - s, y - s), (x + s, y + s), color=colour, width=width)
    c.segment((x - s, y + s), (x + s, y - s), color=colour, width=width)


def tick(c, x, y, s=0.3, colour="#15803D", width=2.4):
    c.path([(x - s, y), (x - 0.3 * s, y - 0.7 * s), (x + s, y + 0.8 * s)], color=colour, width=width)


# ---------------------------------------------------------------- light by its wavelength

def rgb(w):
    """An approximate colour of light of the wavelength w in nm, as three numbers from 0 to 1. A screen or an ink cannot
    show the true one. The same rule as in the figures of P1 Chapter 5."""
    if w < 380 or w > 750:
        return (0.0, 0.0, 0.0)
    if w < 440:
        x = ((440 - w) / 60, 0.0, 1.0)
    elif w < 490:
        x = (0.0, (w - 440) / 50, 1.0)
    elif w < 510:
        x = (0.0, 1.0, (510 - w) / 20)
    elif w < 580:
        x = ((w - 510) / 70, 1.0, 0.0)
    elif w < 645:
        x = (1.0, (645 - w) / 65, 0.0)
    else:
        x = (1.0, 0.0, 0.0)
    k = 1.0 if 420 <= w <= 680 else (0.35 + 0.65 * (w - 380) / 40 if w < 420 else 0.35 + 0.65 * (750 - w) / 70)
    return tuple((k * v) ** 0.8 for v in x)


def colour(w, bright=1.0):
    """The colour of light of the wavelength w on the dark ground of a strip, with a brightness from 0 to 1."""
    g = [int(NIGHT[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return "#" + "".join(f"{round(255 * (b + (x - b) * min(1, bright))):02X}" for x, b in zip(rgb(w), g, strict=True))


LO, HI = 400.0, 700.0


def strip(c, x0, x1, y0, y1, light, lo=LO, hi=HI, step=2.0):
    """The band that a film makes of a light: each wavelength with its brightness, blue at the left."""
    box(c, x0, y0, x1, y1, fill=NIGHT, color=None, layer=BACK)
    n = round((hi - lo) / step)
    top = max(light(lo + (hi - lo) * i / n) for i in range(n + 1))
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n + (0.01 if i < n - 1 else 0)
        w = lo + (hi - lo) * (i + 0.5) / n
        box(c, a, y0, b, y1, fill=colour(w, (light(w) / top) ** 0.7), color=None, layer=BACK)
    box(c, x0, y0, x1, y1, color="muted", width=0.5)


def bell(w, at, wide):
    """A peak of the height 1 at the wavelength `at`, with the full width `wide` at half its height."""
    return math.exp(-0.5 * ((w - at) * 2.3548 / wide) ** 2)


def hill(w, at=540, left=100, right=170):
    """The light of the yellow powder: its left side is steeper than its right one (hong2022, Table 3)."""
    return bell(w, at, left if w < at else right)


def white_led(w):
    return bell(w, 450, 25) + 0.62 * hill(w)


def warm_led(w):
    return 0.45 * bell(w, 450, 25) + hill(w, 600, 130, 150)


def cool_led(w):
    return bell(w, 450, 25) + 0.42 * hill(w, 545, 100, 160)


def red_led(w):
    return bell(w, 635, 20)


def screen(w):
    """A screen with three narrow colours, drawn freely."""
    return 0.95 * bell(w, 455, 22) + 0.9 * bell(w, 532, 34) + bell(w, 625, 28)


def glow(kelvin):
    """The light of a glowing body, by Planck's law, in energy for each nanometre."""
    return lambda w: 1 / (w ** 5 * (math.exp(1.438777e7 / (w * kelvin)) - 1))


def plot(c, x0, y0, wide, high, light, fill=True, colour_="ink", lo=LO, hi=HI, width=1.3, top=None, dash="solid"):
    """The curve of a light in a frame of its own, with the colours of the rainbow under it."""
    n = 100
    ws = [lo + (hi - lo) * i / n for i in range(n + 1)]
    top = top or max(light(w) for w in ws)
    pts = [(x0 + wide * i / n, y0 + high * light(w) / top) for i, w in enumerate(ws)]
    if fill:
        for i in range(n):
            c.path([(pts[i][0], y0), (pts[i + 1][0] + (0.012 if i < n - 1 else 0), y0), (pts[i + 1][0], pts[i + 1][1]), pts[i]], closed=True, color=None,
                   fill=tint(colour(ws[i]), 0.35), layer=BACK)
    c.path(pts, color=colour_, width=width, dash=dash)


def waves(c, x0, y0, wide, marks=(400, 500, 600, 700), lo=LO, hi=HI, name=True):
    """The line of the wavelengths under a curve."""
    c.segment((x0, y0), (x0 + wide, y0), color="ink", width=0.8)
    for m in marks:
        x = x0 + wide * (m - lo) / (hi - lo)
        c.segment((x, y0), (x, y0 - 0.1), color="ink", width=0.8)
        c.text((x, y0 - 0.1), str(m), pos="below", gap=2, size="footnotesize")
    if name:
        c.text((x0 + wide / 2, y0 - 0.75), STRUT + "wavelength in nm")


# ---------------------------------------------------------------- the measured cells

def frame(c, x0, y0, wide, high, xs, ys, xname, yname, form=str):
    """Axes with thin lines across. xs and ys are the marks, and the first and the last one are the ends. Gives the rule (x, y) -> place."""
    def at(x, y):
        return (x0 + wide * (x - xs[0]) / (xs[-1] - xs[0]), y0 + high * (y - ys[0]) / (ys[-1] - ys[0]))

    for y in ys:
        a = at(xs[0], y)
        c.segment(a, (x0 + wide, a[1]), color="muted", width=0.3)
        c.text(a, STRUT + form(y), pos="left", gap=3)
    c.segment((x0, y0), (x0, y0 + high), color="ink", width=0.8)
    c.segment((x0, y0), (x0 + wide, y0), color="ink", width=0.8)
    for x in xs:
        a = at(x, ys[0])
        c.segment(a, (a[0], y0 - 0.1), color="ink", width=0.8)
        c.text((a[0], y0 - 0.1), STRUT + form(x), pos="below", gap=1)
    c.text((x0 + wide / 2, y0 - 0.85), STRUT + xname)
    c.text((x0 - 0.95, y0 + high + 0.45), STRUT + yname, pos="right", gap=0)
    return at


def thousands(x):
    """A comma from 10,000 on, and none in a number of four digits."""
    return f"{x:,}" if x >= 10000 else str(x)


def capacities(path):
    """The capacity of each cell of data/E1/cell-ageing in percent of its first charge, without the cycles that were broken off."""
    cells = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cells.setdefault(r["cell"], []).append((int(r["cycle"]), float(r["capacity_mAh"])))
    out = {}
    for name, q in cells.items():
        good = [q[0]] + [b for a, b, d in zip(q, q[1:], q[2:], strict=False) if b[1] > 0.96 * min(a[1], d[1]) and b[1] > 0.6 * q[0][1]] + [q[-1]]
        out[name] = [(k, 100 * v / q[0][1]) for k, v in good]
    return out
