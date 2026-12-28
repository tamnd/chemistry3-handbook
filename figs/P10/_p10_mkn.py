"""Shared by the figures of Chapter 10 of P10: nuclei as heaps of protons and neutrons, the two ions of the generator, the grey box, and the law of the
daughter that is washed out.

A proton is a full disc and a neutron an open one. Molybdenum is teal and technetium orange, as mother and daughter in Chapter 3. An invented value is an
open ring, and a curve from an equation carries the word "model" in its caption. The generator is drawn as a principle and never as an apparatus.
"""

import math

from _p10_clk import ALPHA, BACK, BAD, BETA, DAUGHTER, FILL, FINE, FULL, GAMMA, GREY, INK, MARK, MOTHER, PALE, WATER, Plot, card, cross, figure, lines, np, page, rect, table, tint, way, words

PROTON, NEUTRON = "#7C2D12", "#4B5563"
OXYGEN, GRAIN = "#C94F4F", "#B9A98C"
ROWS = {r["nuclide"]: r for r in table("making-nuclei", "nuclides.csv")}
HALF_MO, HALF_TC = float(ROWS["molybdenum-99"]["half_life"]), float(ROWS["technetium-99m"]["half_life"])      # hours
L1, L2, SHARE = math.log(2) / HALF_MO, math.log(2) / HALF_TC, 0.876
TOP = math.log(L2 / L1) / (L2 - L1)
assert abs(TOP - 22.84) < 0.01


def mother(t):
    """The activity of the molybdenum, with 1 at the time 0."""
    return np.exp(-L1 * np.asarray(t, float))


def daughter(t, start=1.0):
    """The activity of the technetium-99m a time t after a wash, when the molybdenum had the activity `start` at the wash."""
    t = np.asarray(t, float)
    return start * SHARE * L2 / (L2 - L1) * (np.exp(-L1 * t) - np.exp(-L2 * t))


assert abs(float(daughter(24)) - 0.6884) < 1e-4 and abs(float(daughter(TOP)) / float(mother(TOP)) - SHARE) < 1e-9


def washed(times, end, n=60):
    """The daughter from 0 to `end` with a wash at each of the times: one list of points (ts, activities) from wash to wash. Each ends with the fall to zero."""
    parts, before = [], 0.0
    for stop in [*times, end]:
        if stop <= before:
            continue
        t = np.linspace(before, stop, n)
        y = daughter(t - before, float(mother(before)))
        parts.append(([*t, stop], [*y, 0.0]) if stop < end else (list(t), list(y)))
        before = stop
    return parts


def proton(c, x, y, r=0.13):
    c.circle((x, y), r, color=PROTON, fill=PROTON, width=0.8, layer=MARK)


def neutron(c, x, y, r=0.13):
    c.circle((x, y), r, color=NEUTRON, fill="white", width=1.1, layer=MARK)


def heap(c, x, y, protons, neutrons, r=0.13):
    """A nucleus as a heap: places on a hexagonal net, the inner ones first, with protons and neutrons mixed."""
    net = [(2 * r * (i + 0.5 * (j % 2)), math.sqrt(3) * r * j) for i in range(-6, 7) for j in range(-6, 7)]
    middle = {1: (0, 0), 2: (r, 0), 3: (r, 0.58 * r), 4: (r, 0.866 * r)}.get(protons + neutrons, (0.1 * r, 0.05 * r))
    net.sort(key=lambda p: (round(math.hypot(p[0] - middle[0], p[1] - middle[1]), 6), math.atan2(p[1] - middle[1], p[0] - middle[0])))
    places = net[: protons + neutrons]
    u, v = sum(p[0] for p in places) / len(places), sum(p[1] for p in places) / len(places)
    done = 0
    for k, (a, b) in enumerate(places):
        full = (k + 1) * protons // (protons + neutrons) > done
        done += full
        (proton if full else neutron)(c, x + a - u, y + b - v, r)
    assert done == protons


def ion(c, x, y, kind, s=1.0):
    """A molybdate ion with two charges or a pertechnetate ion with one: a metal and four oxygens, schematic."""
    color = MOTHER if kind == "Mo" else DAUGHTER
    for u, v in ((-1, 0.75), (1, 0.75), (-1, -0.75), (1, -0.75)):
        c.circle((x + 0.24 * s * u, y + 0.24 * s * v), 0.15 * s, color="#8F2F2F", fill=tint(OXYGEN, 0.45), width=0.7, layer=MARK)
    c.circle((x, y), 0.19 * s, color=color, fill=color, width=0.8, layer=MARK)


def box(c, x, y, w=2.6, h=2.2):
    """The closed grey box, with its lower left corner at (x, y). Nothing of its inside or of its fittings is shown."""
    c.rounded_rect(x, y, x + w, y + h, 0.16, color="#4B5563", width=1.6, fill="#C3C8D0", layer=FILL)
    u, v = x + w / 2, y + h / 2
    c.circle((u, v), 0.62, color="#4B5563", fill="#F4D35E", width=1.0, layer=MARK)
    for k in (90, 210, 330):
        a = [math.radians(k - 30 + 60 * i / 20) for i in range(21)]
        c.polygon([(u + 0.5 * math.cos(q), v + 0.5 * math.sin(q)) for q in a] + [(u + 0.18 * math.cos(q), v + 0.18 * math.sin(q)) for q in reversed(a)], fill=INK, color=None, layer=MARK)
    c.circle((u, v), 0.1, color=INK, fill=INK, width=0.5, layer=MARK)


__all__ = ["ALPHA", "BACK", "BAD", "BETA", "DAUGHTER", "FILL", "FINE", "FULL", "GAMMA", "GRAIN", "GREY", "HALF_MO", "HALF_TC", "INK", "L1", "L2", "MARK", "MOTHER", "NEUTRON", "OXYGEN", "PALE", "PROTON", "ROWS", "SHARE", "TOP", "WATER",
           "Plot", "box", "card", "cross", "daughter", "figure", "heap", "ion", "lines", "math", "mother", "neutron", "np", "page", "proton", "rect", "table", "tint", "washed", "way", "words"]
