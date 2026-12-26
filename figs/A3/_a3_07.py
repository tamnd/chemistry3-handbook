"""Shared by the figures of A3, Chapter 7: one colour and many in an interferometer, what a short travel does to a line, the place of
Raman light, and the way back of a spin. Run the file to check the numbers that the chapter prints.

    bright(1000, 0.0005)             # 0.0: 1000 waves per centimetre, half a wave late
    total([(1000, 1), (1040, 1)], x) # the swinging part of the sum at the path difference x in cm
    seen([(1000, 1)], 1.0, nu)       # what a transform makes of a sum that stops at 1 cm
    moved(532, 992)                  # 561.64 nm

The figures compute every sum from a list of lines, and the captions say so. No measured interferogram is in this chapter.
"""

import math

import numpy as np
from _a3 import (
    ANALYTE,
    DISTURB,
    GREY,
    PART,
    RIGHT,
    STRUT,
    WRONG,
    cross,
    hatch,
    hook,
    model,
    page,
    tint,
)
from chb.figlib import physics as ph

GREEN, RED, NEAR = "#15803D", "#BE123C", "#7F1D1D"                    # light of 532, 633 and 785 nm
ONE, TWO, THREE = "#1D4ED8", "#0F6868", "#86198F"                     # three waves or three lines
METAL, BEAM = "#475569", "#B91C1C"
MARK = 632.99                                                         # nm, the red line of a helium-neon laser in air
CO2 = {"infrared": (667.38, 2349.16), "raman": (1388.15, 1285.40)}                      # Shimanouchi 1972, NSRDS-NBS 39
BENZENE = {"infrared": (673, 1038, 1486, 3030, 3080), "raman": (605.6, 848.9, 991.6, 1178.0, 1584.6, 1606.4, 3046.8, 3061.9)}
WATER = {"infrared": (1594.59, 3656.65, 3755.79)}
BACK_AGAIN = {"water": 9.0, "formic acid": 11.0}                      # s, 10.1021/acs.analchem.3c03689


def bright(nu, x):
    """The share of the light of one colour that reaches the detector at the path difference x."""
    return (1 + np.cos(2 * np.pi * nu * np.asarray(x, float))) / 2


def total(lines, x):
    """The swinging part of the sum: h cos(2 pi nu x) for each line (nu, h)."""
    x = np.asarray(x, float)
    return sum(h * np.cos(2 * np.pi * nu * x) for nu, h in lines)


def foot(u):
    """The shape of a line from a sum that stops at once. u is the distance from the line times the largest path difference."""
    return np.sinc(2 * np.asarray(u, float))


def soft(u):
    """The same, when the sum is made smaller and smaller toward its end."""
    return np.sinc(np.asarray(u, float)) ** 2


def seen(lines, far, nu, shape=soft):
    nu = np.asarray(nu, float)
    return sum(h * shape((nu - at) * far) for at, h in lines)


def moved(nm, shift):
    """The wavelength of light that has left the energy of a vibration behind; shift in 1/cm."""
    return 1e7 / (1e7 / nm - shift)


def back(t, slow):
    """The share of the signal that has come back after the time t."""
    return 1 - np.exp(-np.asarray(t, float) / slow)


# --- drawing

def say(c, x, y, words, pos="center", hue="ink", bold=False, small=False):
    """Words on the page, with a strut so that a row stays on its line."""
    c.text((x, y), STRUT + (rf"\textbf{{{words}}}" if bold else words), pos=pos, gap=0, color=hue, **({"size": "footnotesize"} if small else {}))


def panel(c, x0, y0, x1, y1, fill=None, hue="light", width=1.0):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=hue, width=width, fill=fill)


def frame(c, xr, yr, box):
    return ph.Frame(c, xr, yr, box=box)


def curve(c, g, of, hue="ink", width=1.2, n=400, lo=None, hi=None, **more):
    """The graph of a function of an array over the range of the frame, or from lo to hi."""
    xs = np.linspace(g.xr[0] if lo is None else lo, g.xr[1] if hi is None else hi, n + 1)
    c.path([tuple(p) for p in g.pts(xs, of(xs))], color=hue, width=width, **more)


def under(c, g, of, hue, light=0.8, n=200, lo=None, hi=None, width=1.1):
    """The same graph with a light field under it."""
    xs = np.linspace(g.xr[0] if lo is None else lo, g.xr[1] if hi is None else hi, n + 1)
    pts = [tuple(p) for p in g.pts(xs, of(xs))]
    c.polygon([tuple(g(xs[0], 0)), *pts, tuple(g(xs[-1], 0))], fill=tint(hue, light), color=None, width=0)
    c.path(pts, color=hue, width=width)


def line(c, g, x0, y0, x1, y1, hue="light", width=0.8, **more):
    c.segment(tuple(g(x0, y0)), tuple(g(x1, y1)), color=hue, width=width, **more)


def foothold(c, g, ticks=(), names=None, words="", low=None, small=True, drop=0.34):
    """The lower axis of a graph with its marks and a line of words below."""
    y = g.yr[0] if low is None else low
    line(c, g, g.xr[0], y, g.xr[1], y, hue="ink", width=1.0)
    for k, t in enumerate(ticks):
        x, h = g(t, y)
        c.segment((x, h), (x, h - 0.1), width=0.9)
        say(c, x, h - drop, names[k] if names else f"{t:g}", small=small, hue="muted")
    if words:
        say(c, (g.box[0] + g.box[2]) / 2, g(0, y)[1] - drop - 0.45, words, small=small, hue="muted")


def lamp(c, x, y, r=0.34, hue="#F59E0B"):
    """The hot rod of the instrument, with short rays."""
    for k in range(8):
        a = math.pi * k / 4
        c.segment((x + 1.25 * r * math.cos(a), y + 1.25 * r * math.sin(a)), (x + 1.65 * r * math.cos(a), y + 1.65 * r * math.sin(a)), color=hue, width=1.1)
    c.circle((x, y), r, fill="#FDE68A", color="#A16207", width=1.2)


def mirror(c, x, y, long=1.3, way="right", rails=0.0, hue=METAL):
    """A mirror with its bright side toward the light that comes along `way`: right or up. rails draws the track of a moving one."""
    h, t = long / 2, 0.2
    if way == "right":
        if rails:
            for s in (-0.3, 0.3):
                c.segment((x - 0.35 * rails, y + s * long), (x + rails, y + s * long), color="muted", width=0.8)
        c.polygon([(x, y - h), (x + t, y - h), (x + t, y + h), (x, y + h)], fill=tint(hue, 0.55), color=hue, width=0.9)
        c.segment((x, y - h), (x, y + h), color=hue, width=2.0)
    else:
        c.polygon([(x - h, y), (x + h, y), (x + h, y + t), (x - h, y + t)], fill=tint(hue, 0.55), color=hue, width=0.9)
        c.segment((x - h, y), (x + h, y), color=hue, width=2.0)


def splitter(c, x, y, r=0.55):
    """The plate that lets one half through and turns the other half."""
    d, t = r * math.sqrt(0.5), 0.05
    c.polygon([(x - d - t, y - d + t), (x + d - t, y + d + t), (x + d + t, y + d - t), (x - d + t, y - d - t)], fill="#DBEAFE", color="#1D4ED8", width=1.0)


def detector(c, x, y, w=0.9, h=0.42, hue=None):
    """An open half circle that looks up, on a foot."""
    hue = hue or PART["detector"]
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + 0.3 * w, y - h), (x - 0.3 * w, y - h)], fill=tint(hue, 0.7), color=hue, width=1.2)


def two_ways(c, x, y, right=2.6, up=1.5, left=2.4, down=1.6, move=0.0, hue=BEAM, rails=0.5, width=1.4):
    """The interferometer from above with its plate at (x, y). move shifts the right mirror to the right."""
    s = 0.07
    lamp(c, x - left - 0.35, y)
    c.arrow((x - left + 0.2, y), (x - 0.3, y), color=hue, width=width)
    c.segment((x - 0.3, y), (x, y), color=hue, width=width)
    for a, b in (((x, y + s), (x + right + move, y + s)), ((x + right + move, y - s), (x, y - s)), ((x - s, y), (x - s, y + up)), ((x + s, y + up), (x + s, y))):
        c.segment(a, b, color=hue, width=0.75 * width)
    c.arrow((x, y), (x, y - down), color=hue, width=width)
    splitter(c, x, y)
    mirror(c, x + right + move, y, way="right", rails=rails)
    mirror(c, x, y + up, way="up")
    detector(c, x, y - down - 0.08)


__all__ = ["ANALYTE", "BACK_AGAIN", "BEAM", "BENZENE", "CO2", "DISTURB", "GREEN", "GREY", "MARK", "METAL", "NEAR", "ONE", "PART", "RED", "RIGHT", "THREE",
           "TWO", "WATER", "WRONG", "back", "bright", "cross", "curve", "detector", "foot", "foothold", "frame", "hatch", "hook", "lamp", "line", "mirror",
           "model", "moved", "page", "panel", "say", "seen", "soft", "splitter", "tint", "total", "two_ways", "under"]


if __name__ == "__main__":
    def same(a, b, digits):
        assert round(a, digits) == b, (a, b)
    same(1e7 / MARK, 15798, 0)
    same(2e7 / MARK, 31596, 0)
    for nm, shift, want in ((532, 992, 561.6), (785, 992, 851.3), (532, 1602, 581.6), (785, 1602, 897.9)):
        same(moved(nm, shift), want, 1)
    same((785 / 532) ** 4, 4.74, 2)
    same(float(back(3, 1)), 0.950, 3)
    same(float(back(5, 1)), 0.993, 3)
    same(min(foot(np.linspace(0, 3, 300001))), -0.217, 3)
    same(math.sqrt(900 / 8), 10.6, 1)
    # one frame of 512 places, measured with the same noise in each reading: one after the other, and all in a sum
    m, rng = 512, np.random.default_rng(3)
    k = np.arange(m)
    waves = np.cos(np.pi * np.outer(k + 0.5, k + 0.5) / m)
    dark = np.mean([(4 / m * waves @ rng.normal(0, 1, m)).std() for _ in range(40)])
    assert abs(1 / dark - math.sqrt(m / 8)) < 0.2, dark
    light = np.mean([(4 / m * waves @ (rng.poisson((1000 * (1 + waves) / 2).sum(1)) - 500.0 * m)).std() for _ in range(40)])
    assert abs(light / math.sqrt(1000) - 2) < 0.05, light                  # when the light makes the noise, the sum is half as good
    print("the numbers of _a3_07 are right")
