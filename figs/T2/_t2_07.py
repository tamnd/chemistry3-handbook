"""The shared numbers and shapes of the figures of T2, Chapter 7 (heat exchangers). The numbers of the text come from here as well."""

import csv
import math
from pathlib import Path

from _t2 import GREY, HEAT, RIGHT, STILL, WRONG, box, cross, flux, hatch, hook, link, page, says, tint, words
from _t2_01 import graph, rect
from _t2_03 import cup, thermometer
from _t2_numbers import CONDUCTIVITY, H_PIPE, WATER, log_mean

from chb.figlib import BACK, FILL, FULL, MARK, figure

__all__ = ["BACK", "COLD", "CONDUCTIVITY", "FILL", "FOUR", "FULL", "GREY", "HEAT", "H_PIPE", "MARK", "MILK", "RIGHT", "SHELL", "STEEL", "STILL", "WATER",
           "WRONG", "arrow", "box", "cascade", "chance", "co_flow", "composite", "cost", "counter", "cross", "cup", "deg", "figure", "flux",
           "graph", "hatch", "hook", "ladder", "lines", "link", "oval", "log_mean", "measured", "page", "portions", "profile", "rect", "says", "scaled", "stream", "thermometer",
           "tint", "whole", "words"]

COLD = "#1F6FB8"                                                    # the cold stream
STEEL, SHELL = "#6B7280", "#9CA3AF"
MILK = 3900.0                                                       # J/(kg K), as in T1, Chapter 8
FOUR = {"H1": (180, 60, 3.0), "H2": (150, 30, 1.5), "C1": (20, 135, 2.0), "C2": (80, 140, 4.0)}          # °C, °C, kW/K


# ------------------------------------------------------------------------------------------ one wall
def whole(one, other, wall=0.001, lam=CONDUCTIVITY["stainless steel"], scale=0.0):
    """The overall coefficient of a wall between two films, with a layer of lime scale in metres."""
    return 1 / (1 / one + wall / lam + scale / CONDUCTIVITY["lime scale"] + 1 / other)


assert round(whole(5000, 5000), -1) == 2160 and round(whole(5000, 50), 1) == 49.4 and round(whole(10000, 50), 1) == 49.6
assert round(whole(5000, 100)) == 97 and round(whole(5000, 5000, scale=0.0005), -1) == 1450


def scaled(u, extra):
    """What is left of u when the deposit has the resistance extra."""
    return 1 / (1 / u + extra)


# ------------------------------------------------------------------------------------------ two streams
def counter(n, c=1.0):
    """The effectiveness in counter-flow for n transfer units and the ratio c of the small stream to the large one."""
    if abs(c - 1) < 1e-9:
        return n / (1 + n)
    e = math.exp(-n * (1 - c))
    return (1 - e) / (1 - c * e)


def co_flow(n, c=1.0):
    return (1 - math.exp(-n * (1 + c))) / (1 + c)


assert [round(100 * counter(n)) for n in (1, 3, 10)] == [50, 75, 91] and co_flow(50) <= 0.5


def profile(hot, cold, ch, cc, ua, against=True, n=200):
    """The two temperatures along the wall: lists of (share of the area, hot, cold). The hot stream goes to the right."""
    small, ratio = min(ch, cc), min(ch, cc) / max(ch, cc)
    q = (counter if against else co_flow)(ua / small, ratio) * small * (hot - cold)
    if against:
        end, k = cold + q / cc, ua * (1 / ch - 1 / cc)
        out = []
        for i in range(n + 1):
            x = i / n
            d = (hot - end) * math.exp(-k * x)
            given = ua * (hot - end) * (x if abs(k) < 1e-12 else (1 - math.exp(-k * x)) / k)
            out.append((x, hot - given / ch, hot - given / ch - d))
        return out
    k = ua * (1 / ch + 1 / cc)
    out = []
    for i in range(n + 1):
        x = i / n
        given = ua * (hot - cold) * (1 - math.exp(-k * x)) / k
        out.append((x, hot - given / ch, cold + given / cc))
    return out


_g = profile(90, 20, 4180, 8360, 1500 * 2.844)
assert abs(_g[-1][1] - 50) < 0.05 and abs(_g[0][2] - 40) < 0.05 and abs(_g[-1][2] - 20) < 0.05
_g = profile(90, 20, 4180, 8360, 1500 * 3.62, False)
assert abs(_g[-1][1] - 50) < 0.1 and abs(_g[-1][2] - 40) < 0.1


# ------------------------------------------------------------------------------------------ dirt
def cost(days, clean=400.0, grows=10.0):
    """The mean cost of a day in euros: a cleaning costs `clean`, and each day the lost heat costs `grows` more than the day before."""
    return clean / days + grows * days / 2


# ------------------------------------------------------------------------------------------ many streams
def cascade(step, streams=None):
    """The least heating, the least cooling (kW) and the pinch (the hot side, °C, or None) for a smallest step."""
    s = (streams or FOUR).values()
    hot = [(a - step / 2, b - step / 2, c) for a, b, c in s if a > b]
    cold = [(a + step / 2, b + step / 2, c) for a, b, c in s if a < b]
    levels = sorted({t for a, b, _ in hot + cold for t in (a, b)}, reverse=True)
    flow, run = 0.0, [0.0]
    for up, down in zip(levels, levels[1:]):
        flow += (up - down) * (sum(c for a, b, c in hot if a >= up and b <= down) - sum(c for a, b, c in cold if b >= up and a <= down))
        run.append(flow)
    heating = max(0.0, -min(run))
    at = [t for t, r in zip(levels, run) if abs(r + heating) < 1e-9 and r is not run[0] and t != levels[-1]]
    return heating, run[-1] + heating, (at[0] + step / 2 if at and heating > 0 else None)


assert [tuple(round(v) for v in cascade(d)[:2]) for d in (20, 10, 30)] == [(35, 105), (0, 70), (80, 150)] and cascade(20)[2] == 100


def composite(kind, streams=None):
    """The points (heat in kW, temperature) of all hot or all cold streams together, from the cold end."""
    s = [(min(a, b), max(a, b), c) for a, b, c in (streams or FOUR).values() if (a > b) == (kind == "hot")]
    t = sorted({v for a, b, _ in s for v in (a, b)})
    out = [(0.0, t[0])]
    for lo, hi in zip(t, t[1:]):
        out.append((out[-1][0] + (hi - lo) * sum(c for a, b, c in s if a <= lo and b >= hi), hi))
    return out


assert composite("hot")[-1][0] == 540 and composite("cold")[-1][0] == 470


# ------------------------------------------------------------------------------------------ the lab
def portions(k, warm=45.0, cold=20.0, reach=1.0):
    """k warm portions meet k cold ones in the order of counter-flow. Each meeting goes the share `reach` of its way. The mean of the cold ones, the table."""
    hot, table = [warm] * k, []
    c = [cold] * k
    for i in range(k):                                              # the warm portion i meets the cold ones one after the other
        for j in range(k):
            m = (hot[i] + c[j]) / 2
            hot[i], c[j] = hot[i] + reach * (m - hot[i]), c[j] + reach * (m - c[j])
            table.append((i + 1, j + 1, hot[i], c[j]))
    return sum(c) / k, sum(hot) / k, table


assert [round(portions(k)[0], 1) for k in (1, 2, 3, 4)] == [32.5, 35.6, 37.2, 38.2]


def measured():
    """The 15 states of Siegele 2019: (flow, outside, taken W, given W, step K, share, units)."""
    out, name = [], Path(__file__).resolve().parents[2] / "data" / "T2" / "heat-exchangers" / "extract" / "exchanger.csv"
    with open(name, encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            v = {k: float(x) for k, x in r.items()}
            mass = lambda q, t: v[q] / 3600 * v["p_Pa"] / (287.05 * (v[t] + 273.15))              # noqa: E731, B023
            taken = mass("V_out_m3h", "T_out_C") * 1006 * (v["T_fresh_C"] - v["T_out_C"])
            given = mass("V_used_m3h", "T_used_C") * 1006 * (v["T_room_C"] - v["T_used_C"])
            step = log_mean(v["T_room_C"] - v["T_fresh_C"], v["T_used_C"] - v["T_out_C"])
            rise = v["T_fresh_C"] - v["T_out_C"]
            out.append((v["flow_set_m3h"], v["outside_set_C"], taken, given, step, rise / (v["T_room_C"] - v["T_out_C"]), rise / step))
    assert len(out) == 15
    return out


# ------------------------------------------------------------------------------------------ shapes
def deg(t, digits=0):
    return f"{t:.{digits}f} °C".replace("-", "−")


def arrow(c, p, q, colour, width=2.2):
    """The way of a stream."""
    c.arrow(p, q, color=colour, width=width)


def stream(c, points, colour, width=2.2, layer=MARK):
    """A stream along a bent way, with its head at the last point."""
    if len(points) > 2:
        c.path(points[:-1], color=colour, width=width, layer=layer)
    c.arrow(points[-2], points[-1], color=colour, width=width)


def chance(c, x, y, w, h, start, end, word=""):
    """A box of one transfer unit: the step falls from start to end (shares of h)."""
    c.path([(x, y), (x + w, y), (x + w, y + h * end), (x, y + h * start)], closed=True, color=HEAT, fill=c.blend(HEAT, 0.8), width=0.8, layer=FILL)
    if word:
        words(c, x + w / 2, y + 0.3, word)


def ladder(x0, x1, lo, hi, value):
    """The place of a value on a logarithmic ladder from lo to hi."""
    return x0 + (x1 - x0) * math.log(value / lo) / math.log(hi / lo)


def lines(c, g, points, against=True, width=2.2, at=(0.35, 0.55), heads=True):
    """The hot and the cold line along the wall in the frame g, each with an arrow head in the direction of its stream."""
    for which, colour, back in ((1, HEAT, False), (2, COLD, against)):
        way = [g(p[0], p[which]) for p in points]
        way = way[::-1] if back else way
        c.path(way, color=colour, width=width)
        if heads:
            for s in at:
                i = int(s * (len(way) - 1))
                c.arrow(way[i], way[i + 6], color=colour, width=width)


def oval(c, at, a, b, colour, k=0.8, width=1.0, layer=FILL, fill=None):
    """An ellipse with the half axes a and b."""
    pts = [(at[0] + a * math.cos(math.pi * i / 36), at[1] + b * math.sin(math.pi * i / 36)) for i in range(72)]
    c.polygon(pts, fill=fill or tint(colour, k), color=colour, width=width, layer=layer)
