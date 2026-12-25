"""Shared by the figures of E2, Chapter 5: the hours of three streets, the balance of the ring, and small drawings of a city.

The hours are data/E2/street-hours, in standard time. `ring` is eq:smg-steady with the sum of ozone and nitrogen dioxide held
fixed. NO is blue, nitrogen dioxide the brown that it has in the air, and ozone the red of the substance that the volume follows.
"""

import datetime
import functools

from _e2_04 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    card,
    ch,
    cloud,
    figure,
    flow,
    ground,
    half_ring,
    hollow_way,
    house,
    lines,
    math,
    mix,
    np,
    page,
    person,
    photon,
    room,
    rows,
    sun,
    tint,
    way,
    words,
)
from _e2_04 import SHAPES as SHAPES_04
from _e2_04 import TEX as TEX_04

COLOURS = "real"
NO, NO2, O3 = "#1D4ED8", "#B8720B", STUFF
DUST = "#57534E"
VIOLET = "#7C3AED"                         # light of about 390 nm, at the violet edge of what an eye sees
HAZE = "#B08D57"
K18 = 18.06                                # ppb: J = 0.008 per second over k = 1.8e-14 cm3 per second, as in ex:smg-steady
GASES = (("NO_ppb", NO, "NO"), ("NO2_ppb", NO2, "NO$_2$"), ("O3_ppb", O3, "ozone"))


@functools.cache
def street(name):
    """The hours of one street: a list of times, and an array for each column. A missing hour is nan."""
    r = rows(f"E2/street-hours/extract/{name}.csv")
    when = [datetime.datetime.fromisoformat(x["hour"].replace(" ", "T")) for x in r]
    return when, {k: np.array([float(x[k]) for x in r]) for k in r[0] if k != "hour"}


def mean_day(name, column, months, weekdays=range(7)):
    """The mean of each hour of the day in these months: 24 numbers."""
    when, values = street(name)
    ok = np.array([t.month in months and t.weekday() in weekdays for t in when])
    hour = np.array([t.hour for t in when])
    return np.array([np.nanmean(values[column][ok & (hour == h)]) for h in range(24)])


def day_means(name, column):
    """The mean of each day that has at least 18 hours."""
    when, values = street(name)
    out = {}
    for t, v in zip(when, values[column], strict=True):
        if not math.isnan(v):
            out.setdefault(t.date(), []).append(v)
    return {d: sum(v) / len(v) for d, v in out.items() if len(v) >= 18}


def ring(total, no_all, k=K18):
    """The ozone of the ring in ppb, when ozone and nitrogen dioxide add up to `total`, and NO and nitrogen dioxide to `no_all`."""
    # x (no_all - total + x) = k (total - x)
    b = no_all - total + k
    return (-b + math.sqrt(b * b + 4 * k * total)) / 2


def hours(c, frame, top, ticks, title="ppb", xlabel="hour of the day", xticks=(0, 3, 6, 9, 12, 15, 18, 21, 24)):
    """An empty plot of one day, with pale lines at its ticks."""
    p = Plot(c, frame, (0, 24), (0, top))
    for y in ticks:
        if y:
            p.level(y, color=tint(GREY, 0.8), width=0.4, dash="solid")
    p.axes(xticks, ticks, xlabel, title)
    return p


def day_line(p, values, color, width=1.9, r=0.0):
    """One line through the 24 means, each in the middle of its hour. An hour in which the instrument is always tested is left out."""
    ok = ~np.isnan(values)
    x, values = np.arange(24)[ok] + 0.5, np.asarray(values)[ok]
    p.points(x, values, color, width)
    if r:
        p.dots(x, values, r, color)


# ------------------------------------------------------------------------------------------------ molecules
SHAPES = SHAPES_04 | {"CO": [("C", -0.39, 0), ("O", 0.39, 0)]}
TEX = TEX_04 | {"H2O": "H$_2$O", "SO2": "SO$_2$", "SO4^2-": "SO$_4^{2-}$", "H+": "H$^+$", "NH3": "NH$_3$", "NH4+": "NH$_4^+$", "NO3-": "NO$_3^-$", "N2": "N$_2$",
                "CO": "CO", "CO2": "CO$_2$"}


def ball(c, x, y, species, r=0.26, turn=0.0, name=False, down=0.72, color=INK, size=None):
    """One molecule at (x, y), as balls, with its formula under it. M is a grey ball with its letter, H+ a small ball with a plus."""
    if species == "M":
        c.circle((x, y), 1.25 * r, fill="#D1D5DB", color=INK, width=0.8)
        words(c, x, y, "M", size=FINE)
    elif species == "H+":
        c.circle((x, y), 0.72 * r, fill="white", color=INK, width=0.8)
        c.segment((x - 0.36 * r, y), (x + 0.36 * r, y), color=INK, width=0.8)
        c.segment((x, y - 0.36 * r), (x, y + 0.36 * r), color=INK, width=0.8)
    else:
        ch.molecule(c, (x, y), species, r=r, turn=turn, show="none", shapes=SHAPES)
    if name and species != "M":
        words(c, x, y - down, TEX[species], color, **({"size": size} if size else {}))


def plus(c, x, y, r=0.13, color=INK):
    c.segment((x - r, y), (x + r, y), color=color, width=1.4)
    c.segment((x, y - r), (x, y + r), color=color, width=1.4)


def pass_by(c, p, m, q, color=INK, width=1.3):
    """A curved arrow that comes from p, touches m and goes to q."""
    t = np.linspace(0, 1, 40)[:, None]
    p, m, q = (np.array(v, float) for v in (p, m, q))
    k = 2 * m - (p + q) / 2
    pts = (1 - t) ** 2 * p + 2 * t * (1 - t) * k + t**2 * q
    d = (pts[-1] - pts[-5]) / math.hypot(*(pts[-1] - pts[-5]))
    n = np.array([-d[1], d[0]])
    back = pts[-1] - 0.24 * d
    c.path([tuple(v) for v in pts if math.hypot(*(v - pts[-1])) > 0.2], color=color, width=width)
    c.polygon([tuple(pts[-1]), tuple(back + 0.1 * n), tuple(back - 0.1 * n)], color=color, fill=color, width=0.6)


# ------------------------------------------------------------------------------------------------ a city in lines
def smoke(c, x, y, long=1.0, high=0.8, wide=0.5, color=DUST, k=0.55, lean=0.4, n=7):
    """A plume of puffs that leaves the mouth (x, y) and gets wider and paler on its way."""
    for i in range(n - 1, -1, -1):
        s = (i + 0.4) / n
        r = 0.09 + wide * s * 0.55
        c.circle((x + lean * long * s**1.3, y + 0.05 + high * s), r, fill=mix(color, min(0.94, k + 0.38 * s)), color=None)


def chimney(c, x, y, h=1.6, w=0.32, color="#A8A29E"):
    """A high chimney that stands on (x, y). Gives its mouth."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + 0.36 * w, y + h), (x - 0.36 * w, y + h)], fill=color, color=INK, width=0.9)
    return x, y + h


def tower(c, x, y, w=0.6, h=1.4, fill="#CBD5E1", lit="#F8FAFC"):
    """A house with many windows that stands on (x, y)."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], fill=fill, color=INK, width=0.8)
    for i in range(max(1, int(h / 0.38))):
        for s in (-0.25, 0.25):
            u, v = x + s * w, y + 0.24 + 0.36 * i
            if v + 0.1 < y + h:
                c.polygon([(u - 0.09 * w, v - 0.07), (u + 0.09 * w, v - 0.07), (u + 0.09 * w, v + 0.07), (u - 0.09 * w, v + 0.07)], fill=lit, color=INK, width=0.4)


def hills(c, x0, x1, y, peaks, fill="#CBD5C0", color="#7C8B6A"):
    """A row of hills over the line y. peaks: (x, height, half width)."""
    x = np.linspace(x0, x1, 160)
    z = sum(h * np.exp(-(((x - m) / w) ** 2)) for m, h, w in peaks)
    c.polygon([(x0, y), *zip(x, y + z, strict=True), (x1, y)], fill=fill, color=color, width=0.9)


def fade(c, x0, x1, y0, y1, low, high, n=40, layer=BACK):
    """A stripe whose colour goes from `low` at y0 to `high` at y1."""
    a, b = ([int(s[i:i + 2], 16) for i in (1, 3, 5)] for s in (low, high))
    for k in range(n):
        s = (k + 0.5) / n
        colour = "#" + "".join(f"{round(p + s * (q - p)):02X}" for p, q in zip(a, b, strict=True))
        u = y0 + (y1 - y0) * k / n
        c.polygon([(x0, u), (x1, u), (x1, y1), (x0, y1)], fill=colour, color=None, layer=layer)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "DUST", "FILL", "FINE", "FULL", "GASES", "GREY", "HAZE", "INK", "K18", "LIFE", "NO", "NO2", "O3", "SHAPES", "SOIL", "STUFF",
           "TEX", "VIOLET", "WATER", "Ladder", "Plot", "ball", "card", "ch", "chimney", "cloud", "datetime", "day_line", "day_means", "fade", "figure", "flow", "ground",
           "half_ring", "hills", "hollow_way", "hours", "house", "lines", "math", "mean_day", "mix", "np", "page", "pass_by", "person", "photon", "plus", "ring", "room", "rows",
           "smoke", "street", "sun", "tint", "tower", "way", "words"]
