"""Shared by the figures of P7, Chapter 10: the voltammogram of a dissolved couple, computed; the profiles beside the metal at any moment of
the scan; the measured curves of three data folders; and small things that come back on several pages.

The two forms have the same diffusion coefficient D. Then the oxidized form at the metal, as a part of all, is
    s(t) = integral of J(u) / sqrt(pi (t - u)) du,
where J is the stream that the metal turns over, in units of c* sqrt(D). We cut the time into equal steps and solve for J step by step.
Everything runs in the natural units of the scan: x = z F (E - E_half) / RT, one unit of time for one unit of x, and the current
chi = j / (z F c* sqrt(D z F v / RT)).
"""

import bisect
import math
from functools import lru_cache

from _p7 import ELECTRON, GREY, METAL, OXIDIZED, REDUCED, STRUT, WATER, measured, tint
from _p7_09 import BAD, GOOD, cross, crowd, grid, key, layer, metal, names, tick, water
from _p7_01 import rows
from _p7_numbers import F

from chb.figlib import BACK, MARK

RT_F = 8.314462618 * 298.15 / F                     # volts at 25 degrees Celsius
D, C = 7e-10, 1.0                                   # m^2/s and mol/m^3: the partner of Chapter 9
CAPACITY = 0.20                                     # F/m^2, that is 20 microfarads for each square centimetre
SPEEDS = (0.05, 0.1, 0.2, 0.4, 0.8, 1.6)            # V/s


@lru_cache(maxsize=None)
def scan(start=-8.0, turn=8.0, end=None, d=0.05, slow=None, rho=0.0, loss=0.0):
    """The curve as a tuple of (x, chi) and the number of steps on the way there. x belongs to the middle of a step.
    slow = k / sqrt(D z F v / RT) for an electron that is not fast; rho = z F R I / RT for a resistance, with the unit of the current as I;
    loss = the part of the product that disappears in one unit of time."""
    end = start if end is None else end
    n1, n2 = round((turn - start) / d), round((turn - end) / d)
    n, root = n1 + n2, math.sqrt(math.pi)
    w = [2 * (math.sqrt(k * d) - math.sqrt((k - 1) * d)) / root for k in range(1, n + 1)]
    if loss:
        def part(s):
            return math.erf(math.sqrt(loss * s)) / math.sqrt(loss)
        m = [part(k * d) - part((k - 1) * d) for k in range(1, n + 1)]
    else:
        m = w
    chi, out = [], []
    for i in range(n):
        x = start + d * (i + 1) if i < n1 else turn - d * (i + 1 - n1)
        gone = sum(chi[k] * w[i - k] for k in range(i))
        made = gone if m is w else sum(chi[k] * m[i - k] for k in range(i))
        if slow is None and rho == 0:
            e = math.exp(x)                         # ox / red at the metal is e
            y = (e * (1 - gone) - made) / (m[0] + e * w[0])
        else:
            lo, hi = -4.0, 4.0
            for _ in range(48):
                y = (lo + hi) / 2
                u = x - rho * y
                red, ox = 1 - gone - y * w[0], made + y * m[0]
                over = ox - math.exp(u) * red if slow is None else y - slow * (math.exp(0.5 * u) * red - math.exp(-0.5 * u) * ox)
                lo, hi = (lo, y) if over > 0 else (y, hi)
        chi.append(y)
        out.append((x - d / 2 if i < n1 else x + d / 2, y))
    return tuple(out), n1


def _top(o, i):
    (a, p), (b, q), (_, r) = o[i - 1 : i + 2]
    s, k = (r - p) / 2, p - 2 * q + r
    return b - (b - a) * s / k, q - s * s / (2 * k)


def peaks(curve):
    """The two peaks ((x, chi), (x, chi)), read through three points each."""
    o, n = curve
    return _top(o, max(range(1, n - 1), key=lambda k: o[k][1])), _top(o, min(range(n + 1, len(o) - 1), key=lambda k: o[k][1]))


def unit(v, z=1, d=D, c=C):
    """The unit of the current density in mA/cm^2 at the speed v in V/s."""
    return 0.1 * z * F * c * math.sqrt(d * z * v / RT_F)


def volts(x, z=1):
    """Millivolts past the middle for x."""
    return 1000 * RT_F * x / z


def duck(v=0.1, start=-200, turn=200, d=0.05, **more):
    """A computed voltammogram of the partner: (millivolts past the middle, mA/cm^2) and the number of steps on the way there."""
    o, n = scan(round(start / 1000 / RT_F, 6), round(turn / 1000 / RT_F, 6), d=d, **more)
    k = unit(v)
    return [(volts(x), k * y) for x, y in o], n


def profile(at, x, v=0.1, start=-200, turn=200, d=0.05):
    """The oxidized form x metres from the metal, as a part of all, after `at` steps of the scan. The reduced form is the rest."""
    o, _ = scan(round(start / 1000 / RT_F, 6), round(turn / 1000 / RT_F, 6), d=d)
    y = x / math.sqrt(D * RT_F / v)                  # in units of the way of one unit of time

    def far(s):
        """integral from 0 to s of exp(-y^2 / 4 u) / sqrt(pi u) du"""
        if s <= 0:
            return 0.0
        a = y / (2 * math.sqrt(s))
        return 2 * math.sqrt(s / math.pi) * math.exp(-a * a) - y * math.erfc(a)

    return sum(o[k][1] * (far((at - k) * d) - far((at - k - 1) * d)) for k in range(at))


def tangent(at, **scan_words):
    """The length in micrometres in which the tangent at the metal eats up the lack of the partner, after `at` steps."""
    o, _ = scan(round(scan_words.get("start", -200) / 1000 / RT_F, 6), round(scan_words.get("turn", 200) / 1000 / RT_F, 6), d=0.05)
    v = scan_words.get("v", 0.1)
    return 1e6 * profile(at, 0.0, **scan_words) / o[at - 1][1] * math.sqrt(D * RT_F / v)


(_there, _back) = peaks(scan())
assert abs(_there[1] - 0.4463) < 5e-4 and abs(volts(_there[0]) - 28.5) < 0.1, _there
assert abs(volts(_there[0] - _back[0]) - 58) < 0.5
assert round(0.4463 * unit(0.1), 3) == 0.225 and round(0.4463 * unit(5), 2) == 1.59


# ------------------------------------------------------------------------------------------ what somebody measured
@lru_cache(maxsize=None)
def cobalt(speed, amount="0"):
    """(volts against ferrocene, microamperes) of the cobalt couple, there and back in one row."""
    return tuple((float(r["E_V"]), float(r["I_uA"])) for r in rows("cobalt-voltammograms", "curves") if (r["bromobutane_mmol_L"], r["v_V_s"]) == (amount, speed))


COBALT = ("0.2", "0.32", "0.5", "0.8", "1.26", "2")
DISC = math.pi * 0.15**2                            # cm^2, the disc of the cobalt data
MIDDLE = -1.277                                     # V, the middle of its peaks


def cobalt_peaks(amount="0"):
    """speed -> (E there, I there, E back, I back) in volts and microamperes."""
    return {r["v_V_s"]: tuple(float(r[k]) for k in ("E_there_V", "I_there_uA", "E_back_V", "I_back_uA"))
            for r in rows("cobalt-voltammograms", "peaks") if r["bromobutane_mmol_L"] == amount}


@lru_cache(maxsize=None)
def iron(speed):
    """(volts, microamperes) of the ferrocyanide couple."""
    return tuple((float(r["E_V"]), float(r["I_uA"])) for r in rows("ferrocyanide-voltammograms", "curves") if r["v_mV_s"] == speed)


IRON = ("20", "50", "100", "125", "150")


def iron_peaks():
    return {r["v_mV_s"]: tuple(float(r[k]) for k in ("E_there_V", "I_there_uA", "E_back_V", "I_back_uA", "I_at_0.10_V_uA"))
            for r in rows("ferrocyanide-voltammograms", "peaks")}


def tempo():
    """(volts, microamperes) of the second scan of MC-TEMPO."""
    return tuple((float(r["E_V"]), float(r["I_uA"])) for r in rows("tempo-voltammogram", "curves"))


# ------------------------------------------------------------------------------------------ drawing
def split(curve, n=None):
    """The way there and the way back of a curve, cut at the turn."""
    n = n or max(range(len(curve)), key=lambda k: abs(curve[k][0] - curve[0][0]))
    return list(curve[: n + 1]), list(curve[n:])


def arrow_on(c, f, line, at, colour="accent", size=0.18):
    """An arrow head on a curve at the place `at` of the row of points `line`, along the way of the scan."""
    k = min(max(at, 2), len(line) - 3)
    (a, b), (p, q) = f(*line[k - 2]), f(*line[k + 2])
    w = math.hypot(p - a, q - b)
    ux, uy = (p - a) / w, (q - b) / w
    x, y = f(*line[k])
    c.path([(x + size * ux, y + size * uy), (x - 0.6 * size * ux - 0.6 * size * uy, y - 0.6 * size * uy + 0.6 * size * ux),
            (x - 0.6 * size * ux + 0.6 * size * uy, y - 0.6 * size * uy - 0.6 * size * ux)], closed=True, color=colour, width=0.3, fill=colour, layer=MARK)


def draw(c, f, curve, n, colour="accent", width=2.1, dash="solid", heads=(0.42, 0.42), size=0.18):
    """A whole voltammogram in the frame f, with an arrow head on the way there and one on the way back at these parts of the ways."""
    f.curve(([p[0] for p in curve], [p[1] for p in curve]), color=colour, width=width, dash=dash)
    for part, line in zip(heads, (curve[: n + 1], curve[n:]), strict=True):
        if part:
            arrow_on(c, f, line, round(part * len(line)), colour, size)


def zero(c, f, y=0):
    """The line without a current."""
    c.segment(f(f.xr[0], y), f(f.xr[1], y), color="muted", width=0.8)


def spot(c, f, x, y, words="", pos="right", gap=5, r=0.09, full=True, colour="ink", **more):
    """A marked place on a curve and its name."""
    c.circle(f(x, y), r, color=colour, width=1.0, fill=colour if full else "white", layer=MARK)
    if words:
        c.text(f(x, y), STRUT + words, pos=pos, gap=gap, **more)


def moment(curve, n, mv, back=False):
    """The number of steps when the scan is at mv millivolts, on the way there or on the way back."""
    return 1 + min(range(n, len(curve)) if back else range(n), key=lambda k: abs(curve[k][0] - mv))


def thin(points, step):
    """Each step-th point and the last one."""
    return [*points[::step], points[-1]]


__all__ = ["BACK", "BAD", "C", "CAPACITY", "COBALT", "D", "DISC", "ELECTRON", "F", "GOOD", "GREY", "IRON", "MARK", "METAL", "MIDDLE", "OXIDIZED",
           "REDUCED", "RT_F", "SPEEDS", "STRUT", "WATER", "arrow_on", "bisect", "cobalt", "cobalt_peaks", "cross", "crowd", "draw", "duck", "grid", "iron",
           "iron_peaks", "key", "layer", "measured", "metal", "moment", "names", "peaks", "profile", "scan", "split", "spot", "tangent", "tempo", "thin", "tick", "tint",
           "unit", "volts", "water", "zero"]
