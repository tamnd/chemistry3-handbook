"""Shared by the figures of P3, Chapter 8 "Gases That Do Not Behave": the measured lines of real gases, the equations of van der
Waals and of Peng and Robinson, and tubes of glass with a liquid and a gas.

    LINES["CO2", 286.25]                      # (pressure in bar, molar volume in L/mol, state), from small to large pressure
    waals(0.9)                                # the level of the equal areas and the volumes there, in critical units
    phi("N2", 723.15, 200)                    # by the equation of Peng and Robinson

Volumes are in L/mol, pressures in bar, temperatures in K. The canvas is in centimetres.
"""

import csv
import math

import numpy as np
from _p3 import ENTROPY, GIBBS, GREY, HEAT, MATTER, STOCK, STRUT, WORK, page, tint

from chb.figlib import physics

R = 0.08314462618                              # L bar/(mol K)
LIQUID, VAPOUR, GLASS, STEEL, MERCURY, WATER = "#A9CBEE", "#EEF4FA", "#7C8794", "#B4BBC4", "#8F98A3", "#DCEAF7"
COL = {"He": MATTER, "H2": GREY, "N2": WORK, "Ar": GIBBS, "CH4": ENTROPY, "CO2": STOCK, "NH3": HEAT, "H2O": "#0E7490", "O2": HEAT}
TEX = {"He": r"$\mathrm{He}$", "H2": r"$\mathrm{H_2}$", "N2": r"$\mathrm{N_2}$", "Ar": r"$\mathrm{Ar}$", "CH4": r"$\mathrm{CH_4}$",
       "CO2": r"$\mathrm{CO_2}$", "NH3": r"$\mathrm{NH_3}$", "H2O": r"$\mathrm{H_2O}$", "O2": r"$\mathrm{O_2}$"}
WARM = ("#1D4ED8", "#0E7490", "#4B5563", "#B45309", "#BE123C")          # five temperatures from cold to hot


# ------------------------------------------------------------------------------------------------ data
def _lines():
    out = {}
    with open("data/P3/real-gases/extract/isotherms.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault((r["gas"], float(r["T_K"])), []).append((float(r["p_bar"]), float(r["V_L_mol"]), r["state"]))
    return {k: sorted(v, key=lambda q: (q[0], -q[1])) for k, v in out.items()}


def _low():
    out = {}
    with open("data/P3/real-gases/extract/one-bar.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            T = float(r["T_K"])
            out.setdefault(r["gas"], []).append((T, 1000 * (float(r["V_L_mol"]) - R * T), float(r["throttle_K_bar"])))
    return out


def _critical():
    out = {}
    with open("data/P3/real-gases/extract/critical.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            p = float(r["p_bar"])
            out[r["gas"]] = (float(r["T_K"]), p, float(r["V_L_mol"]), -1 - math.log10(float(r["p_at_0.7_bar"]) / p))
    return out


def _dome():
    with open("data/P3/real-gases/extract/co2-boiling.csv", encoding="utf-8") as f:
        return [(float(r["T_K"]), float(r["p_bar"]), float(r["V_liquid_L_mol"]), float(r["V_vapour_L_mol"])) for r in csv.DictReader(f)]


def andrews(table):
    """The readings of one table of Andrews: (atm on the gauge, parts of volume, L/mol)."""
    out = []
    with open("data/P3/andrews-1869/extract/isotherms.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["table"] == str(table):
                v = float(r["volume"])
                out.append((float(r["p_atm"]), v, v / 17000 * 22.26))
    return out


LINES, LOW, CRITICAL, DOME = _lines(), _low(), _critical(), _dome()      # LOW: (T, B in cm3/mol, K/bar behind a throttle)


def look(rows, x, k=1):
    """Column k of a table at the value x of its first column, straight between two rows."""
    for a, b in zip(rows, rows[1:]):
        if a[0] <= x <= b[0]:
            return a[k] + (x - a[0]) / (b[0] - a[0]) * (b[k] - a[k])
    raise ValueError(f"{x} is outside of the table")


def crossing(rows, k):
    """Where column k goes through zero."""
    return [a[0] - a[k] / (b[k] - a[k]) * (b[0] - a[0]) for a, b in zip(rows, rows[1:]) if (a[k] < 0) != (b[k] < 0)]


def boil(T):
    """Carbon dioxide at its boiling line: pressure, volume of the liquid, volume of the gas."""
    return tuple(look(DOME, T, k) for k in (1, 2, 3))


def smooth(xs, ys, n=12):
    """A curve through points without a bump between them (cubic, monotone)."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    out = []
    for i in range(len(h)):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append((x[i] + t * h[i], (1 + 2 * t) * (1 - t) ** 2 * y[i] + t * (1 - t) ** 2 * h[i] * m[i]
                        + t * t * (3 - 2 * t) * y[i + 1] + t * t * (t - 1) * h[i] * m[i + 1]))
    return [*out, (x[-1], y[-1])]


def pvt(T):
    """Carbon dioxide at T as pieces of a line of (V, p): one piece above the critical temperature, else gas, flat piece, liquid."""
    rows = LINES["CO2", T]
    def bend(q):
        return [(math.exp(v), p) for p, v in smooth([a for a, _ in q], [math.log(b) for _, b in q])]
    if T > CRITICAL["CO2"][0]:
        return [bend([(p, v) for p, v, _ in rows])]
    p, vl, vg = boil(T)
    gas = [(a, v) for a, v, s in rows if s == "vapor" and a < p] + [(p, vg)]
    liq = [(p, vl)] + [(a, v) for a, v, s in rows if s == "liquid" and a > p]
    return [bend(gas), [(vg, p), (vl, p)], bend(liq)]


def _volumes():
    """Each measured line of carbon dioxide from 286 to 335 K as {T: [(V, p)]} from small to large volume, without the flat piece."""
    out = {}
    for (gas, T), rows in LINES.items():
        if gas == "CO2" and 286 < T < 335 and len(rows) > 20:
            sides = [[r for r in rows if r[2] == s] for s in ("liquid", "vapor")] if T < CRITICAL["CO2"][0] else [rows]
            if T == 298.15:                    # its steps are too wide on the side of the gas
                sides = sides[:1]
            out[T] = [(math.exp(v), p) for q in sides for p, v in smooth([r[0] for r in q], [math.log(r[1]) for r in q])[::-1]]
    return out


_VOLUMES = _volumes()


def co2(V, T):
    """The pressure of one form of carbon dioxide: at one volume it is almost straight in T between two measured lines."""
    pts = []
    for t, rows in _VOLUMES.items():
        if rows[0][0] <= V <= rows[-1][0]:
            if t < CRITICAL["CO2"][0]:
                _, vl, vg = boil(t)
                if vl < V < vg:
                    continue
            pts.append((t, look(rows, V)))
    for k in (2, 3):                           # where the dome has this volume
        rows = sorted((r[k], r[0], r[1]) for r in DOME)
        if rows[0][0] <= V <= rows[-1][0]:
            pts.append((look(rows, V), look(rows, V, 2)))
    pts = sorted(set(pts))
    return look(pts, T)


def room(p, T, liquid=False):
    """The volume of carbon dioxide at p and T."""
    if T < CRITICAL["CO2"][0]:
        _, vl, vg = boil(T)
        return math.exp(half(lambda v: co2(math.exp(v), T) - p, math.log(0.0445 if T < 298 else 0.0498), math.log(vl)) if liquid else
                        half(lambda v: co2(math.exp(v), T) - p, math.log(vg), math.log(0.6)))
    return math.exp(half(lambda v: co2(math.exp(v), T) - p, math.log(0.052), math.log(0.6)))


# ------------------------------------------------------------------------------------------------ equations
def cubic(a2, a1, a0):
    """The real roots of z^3 + a2 z^2 + a1 z + a0, from small to large."""
    q, r = (3 * a1 - a2 * a2) / 9, (9 * a2 * a1 - 27 * a0 - 2 * a2 ** 3) / 54
    d = q ** 3 + r * r
    if d > 0:
        s, t = (math.copysign(abs(w) ** (1 / 3), w) for w in (r + math.sqrt(d), r - math.sqrt(d)))
        return [s + t - a2 / 3]
    th = math.acos(max(-1.0, min(1.0, r / math.sqrt(-q ** 3))))
    return sorted(2 * math.sqrt(-q) * math.cos((th + 2 * math.pi * k) / 3) - a2 / 3 for k in range(3))


def half(f, a, b):
    """The zero of f between a and b."""
    s = f(a) > 0
    for _ in range(90):
        m = (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2


def P(v, t):
    """The pressure of van der Waals in critical units."""
    return 8 * t / (3 * v - 1) - 3 / v ** 2


def cuts(p, t):
    """The volumes at the pressure p on the line t of van der Waals, in critical units."""
    return cubic(-(1 / 3 + 8 * t / (3 * p)), 3 / p, -1 / p)


def turns(t):
    """The lowest and the highest place of the loop: the volumes."""
    def slope(v):
        return -24 * t / (3 * v - 1) ** 2 + 6 / v ** 3
    return half(slope, 0.334, 1.0), half(slope, 1.0, 40.0 if t < 0.7 else 12.0)


def area(v0, v1, t, p):
    """The area between the line of van der Waals and the level p, from v0 to v1."""
    def F(v):
        return 8 * t / 3 * math.log(3 * v - 1) + 3 / v
    return F(v1) - F(v0) - p * (v1 - v0)


def waals(t):
    """The level of the equal areas: p, volume of the liquid, of the middle, of the gas."""
    a, b = turns(t)
    def rest(p):
        r = cuts(p, t)
        return area(r[0], r[-1], t, p)
    p = half(rest, max(P(a, t), 0.01) + 1e-9, P(b, t) - 1e-9)
    return (p, *cuts(p, t))


ROOT = math.sqrt(2)


def peng(gas, T):
    """The constants a and b of Peng and Robinson."""
    tc, pc, _, w = CRITICAL[gas] if isinstance(gas, str) else gas
    k = 0.37464 + 1.54226 * w - 0.26992 * w * w
    return 0.45724 * (R * tc) ** 2 / pc * (1 + k * (1 - math.sqrt(T / tc))) ** 2, 0.07780 * R * tc / pc


def press(V, T, a, b):
    """The pressure of Peng and Robinson."""
    return R * T / (V - b) - a / (V * V + 2 * b * V - b * b)


def zs(p, T, a, b):
    """The values of pV/(RT) at p by Peng and Robinson, with the two small numbers A and B."""
    A, B = a * p / (R * T) ** 2, b * p / (R * T)
    return [z for z in cubic(B - 1, A - 3 * B * B - 2 * B, -(A * B - B * B - B ** 3)) if z > B], A, B


def lnphi(z, A, B, s=2.0, k=1.0):
    return k * (z - 1) - math.log(z - B) - A / (2 * ROOT * B) * (s - k) * math.log((z + (1 + ROOT) * B) / (z + (1 - ROOT) * B))


def zphi(gas, T, p):
    """pV/(RT) and phi of a pure gas by Peng and Robinson, for the form with the lower chemical potential."""
    z, A, B = zs(p, T, *peng(gas, T))
    f, v = min((lnphi(q, A, B), q) for q in z)
    return v, math.exp(f)


def phi(gas, T, p):
    return zphi(gas, T, p)[1]


def boils(gas, T):
    """The boiling pressure of Peng and Robinson and the volumes of the two forms."""
    a, b = peng(gas, T)
    pc = (CRITICAL[gas] if isinstance(gas, str) else gas)[1]
    def gap(p):
        z, A, B = zs(p, T, a, b)
        return lnphi(z[0], A, B) - lnphi(z[-1], A, B)
    good = [p for p in np.linspace(0.002 * pc, pc, 1500) if len(zs(p, T, a, b)[0]) == 3]
    p = half(gap, good[0], good[-1])
    z = zs(p, T, a, b)[0]
    return p, z[0] * R * T / p, z[-1] * R * T / p


def blend(x, T, p):
    """A mixture by Peng and Robinson with all k = 0: pV/(RT), the fugacity coefficients, a and b."""
    ab = {g: peng(g, T) for g in x}
    a = sum(x[g] * math.sqrt(ab[g][0]) for g in x) ** 2
    b = sum(x[g] * ab[g][1] for g in x)
    z, A, B = zs(p, T, a, b)
    return z[-1], {g: math.exp(lnphi(z[-1], A, B, 2 * math.sqrt(ab[g][0] / a), ab[g][1] / b)) for g in x}, a, b


def measured(gas, T):
    """(p, pV/(RT), phi) along a measured line, with B at the pressure zero and the area taken in small steps."""
    top = LOW[gas][-1][0]                       # the table of ammonia ends at 720 K, 3 K too early
    assert T < top + 4
    q = [(0.0, look(LOW[gas], min(T, top)) / 1000 / (R * T))] + [(p, (p * v / (R * T) - 1) / p) for p, v, _ in LINES[gas, T]]
    out, s = [(0.0, 1.0, 1.0)], 0.0
    for a, b in zip(q, q[1:]):
        s += (b[0] - a[0]) * (a[1] + b[1]) / 2
        out.append((b[0], 1 + b[0] * b[1], math.exp(s)))
    return out


# ------------------------------------------------------------------------------------------------ words
def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def grey(c, x, y, text, **kw):
    words(c, x, y, text, "mutedtext", **kw)


def note(c, p, q, text, pos="right", colour="ink"):
    """A word at q with a thin line to the point p."""
    c.segment(q, p, color="muted", width=0.6)
    c.circle(p, 0.04, n=16, fill="ink", color=None)
    c.text(q, text if text.startswith("$") else STRUT + text, pos=pos, color=colour, gap=1.5)


def rect(c, x0, y0, x1, y1, fill, colour="ink", width=0.7, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=fill, color=colour, width=width, dash=dash)


def dot(c, p, colour="ink", r=0.07, hollow=False):
    c.circle(tuple(p), r, n=24, fill="white" if hollow else colour, color=colour, width=0.9)


def line(c, f, pts, colour="ink", width=1.6, dash="solid"):
    """A curve of data through the frame f; points outside of the frame are left out."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    run = []
    for x, y in [*pts, (None, None)]:
        if x is not None and x0 - 1e-9 <= x <= x1 + 1e-9 and y0 - 1e-9 <= y <= y1 + 1e-9:
            run.append(tuple(f(x, y)))
        else:
            if len(run) > 1:
                c.path(run, color=colour, width=width, dash=dash)
            run = []


# ------------------------------------------------------------------------------------------------ things
def bar(c, x, y0, y1, w, parts):
    """A thick glass tube, closed above, with its bore from y0 to y1. parts are (share of the length, colour) from the bottom up. Gives
    the heights of the borders."""
    g = 0.55 * w
    c.path([(x - w / 2 - g, y0), (x - w / 2 - g, y1 + 0.5 * g), (x - w / 2, y1 + 1.5 * g), (x + w / 2, y1 + 1.5 * g), (x + w / 2 + g, y1 + 0.5 * g),
            (x + w / 2 + g, y0)], closed=True, fill="#E8EDF2", color=GLASS, width=0.9)
    y, out = y0, []
    for share, colour in parts:
        z = y + share * (y1 - y0)
        rect(c, x - w / 2, y, x + w / 2, z, colour, None)
        out.append(z)
        y = z
    c.path([(x - w / 2, y0), (x - w / 2, y1), (x + w / 2, y1), (x + w / 2, y0)], color=GLASS, width=0.8)
    for z in out[:-1]:
        c.segment((x - w / 2, z), (x + w / 2, z), color="ink", width=1.0)
    return out


__all__ = ["COL", "CRITICAL", "DOME", "ENTROPY", "GIBBS", "GLASS", "GREY", "HEAT", "LINES", "LIQUID", "LOW", "MATTER", "MERCURY", "P", "R", "STEEL",
           "STOCK", "STRUT", "TEX", "VAPOUR", "WARM", "WATER", "WORK", "andrews", "area", "bar", "blend", "boil", "boils", "co2", "crossing", "cuts", "dot",
           "grey", "half", "line", "look", "measured", "note", "page", "peng", "phi", "physics", "press", "pvt", "rect", "room", "smooth", "tint", "turns",
           "waals", "words", "zphi", "zs"]
