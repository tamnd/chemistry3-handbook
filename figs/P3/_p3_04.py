"""Shared by the figures of P3, Chapter 4: the numbers of the chapter with their checks, baths and machines, a cup, a
plot with a scale of its own, and the bars of an entropy account.

Red is heat and the hot bath, blue is work, blue-green is the cold bath, purple is entropy. Each of them has a letter or a
word too.
"""

import math

from _p3 import ENTROPY, GREY, HEAT, STOCK, STRUT, WORK, page, tint
from _p3_border import _broad

from chb.figlib import BACK, FILL
from chb.figlib import physics as ph

COLD, WATER, SAND = "#0E7490", "#0284C7", "#A16207"
BIG = 13.46                                                          # cm, the width of a full figure
R, ZERO = 8.314462618, 273.15

# ---------------------------------------------------------------------------------------- the round of one mole of gas
TH, TC, CV, CP = 500.0, 300.0, 2.5 * R, 3.5 * R
STRETCH = (TH / TC) ** (CV / R)                                      # how much an adiabat widens the gas
V1, V2, V3, V4 = 10.0, 20.0, 20.0 * STRETCH, 10.0 * STRETCH          # litres
QH, QC = R * TH * math.log(V2 / V1), R * TC * math.log(V4 / V3)
ROUND = QH + QC                                                      # the work of a round, J
S_ROUND = QH / TH
assert (round(QH), round(QC), round(ROUND)) == (2882, -1729, 1153) and round(S_ROUND, 2) == 5.76
assert abs(QH / TH + QC / TC) < 1e-9 and abs(ROUND / QH - (1 - TC / TH)) < 1e-12


def bar_of(t, v):
    """The pressure of one mole in bar, at t in kelvin and v in litres."""
    return R * t / v / 100


def adiabat(t0, v0, v):
    """The temperature of the gas of the round after a change from v0 to v with no heat."""
    return t0 * (v0 / v) ** (R / CV)


assert abs(adiabat(TH, V2, V3) - TC) < 1e-9 and abs(adiabat(TC, V4, V1) - TH) < 1e-9

# ------------------------------------------------------------------------------------------------- one mole at 25 °C
RT = R * 298.15
LOW, HIGH = RT / 200, RT / 100                                       # litres at 2 bar and at 1 bar
SLOW = RT * math.log(2)
assert (round(LOW, 1), round(HIGH, 1), round(SLOW)) == (12.4, 24.8, 1718)


def steps(n):
    """The work out and the work back in J, between 2 bar and 1 bar in n equal steps of the pressure."""
    p = [2 - k / n for k in range(n + 1)]
    v = [RT / 100 / x for x in p]
    out = sum(p[k + 1] * (v[k + 1] - v[k]) for k in range(n)) * 100
    back = sum(p[k] * (v[k + 1] - v[k]) for k in range(n)) * 100
    assert abs(back - out - RT / 2 / n) < 1e-6 and out < SLOW < back
    return out, back


assert [round(x) for x in steps(1)] == [1239, 2479] and [round(x) for x in steps(2)] == [1446, 2066]

# --------------------------------------------------------------------------------------------------- coffee and ice
CUP, ROOM = 1045.0, 293.15                                           # J/K and K
T_HOT = 353.15


def coffee(celsius, room=ROOM):
    """The change of entropy of the cup and of the room in J/K, for a start at `celsius`."""
    t = celsius + ZERO
    return CUP * math.log(room / t), CUP * (t - room) / room


assert [round(x, 1) for x in coffee(80)] == [-194.6, 213.9] and round(sum(coffee(80)), 1) == 19.3


def freezing(celsius):
    """One mole of water freezes in a bath of `celsius`: the entropy of the water and of the bath in J/K."""
    t = celsius + ZERO
    water = 75.3 * math.log(ZERO / t) - 6010 / ZERO + 37.1 * math.log(t / ZERO)
    return water, -(75.3 * (ZERO - t) - 6010 + 37.1 * (t - ZERO)) / t


assert [round(x, 2) for x in freezing(-10)] == [-20.58, 21.39] and abs(sum(freezing(0))) < 1e-9
assert round(sum(freezing(-10)), 2) == 0.81 and round(sum(freezing(10)), 2) == -0.80


# --------------------------------------------------------------------------------------------------- how it is drawn
def signed(x, digits=1):
    """A number with its sign for a label, in math."""
    s = f"{abs(x):.{digits}f}"
    return s if float(s) == 0 else ("-" if x < 0 else "+") + s


def say(c, x, y, words, colour="ink", pos="center", **kw):
    """Words on one line, and letters in math when they start with a dollar sign."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=colour, **kw)


def lines(c, x, y, rows, colour="ink", pitch=0.42, pos="center", **kw):
    """Some lines of words, with the first at the height y."""
    for k, t in enumerate(rows):
        say(c, x, y - k * pitch, t, colour, pos, **kw)


def bath(c, x0, x1, y, words, hot, h=0.62):
    """A bath as a bar of the height h, with its words inside. y is its middle."""
    colour = HEAT if hot else COLD
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.08, color=colour, width=0.9, fill=tint(colour, 0.72 if hot else 0.8))
    say(c, (x0 + x1) / 2, y, words)
    return y


def flow(c, p, q, amount, full, colour=HEAT, broad=0.3):
    """An arrow from p to q as broad as the amount."""
    _broad(c, p, q, max(0.03, broad * abs(amount) / full), colour)


def machine(c, x, y, hot=None, cold=None, qh=0, qc=0, w=0, full=100, r=0.5, words="", side="right", broad=0.27, reach=1.25,
            names=None, digits=0, colour=GREY, unit=" J", put=None, tight=False):
    """A machine in rounds at (x, y) between a hot bath whose lower edge is at the height `hot` and a cold one whose upper
    edge is at `cold`. qh, qc and w are what the MACHINE gets, as in the sign rule. The work comes and goes on `side`.
    names gives the words beside the arrows of qh, qc and w; without it they are the amounts. put is the side of the words
    beside the two heats, "left" or "right"; tight keeps the words away from the head of a broad arrow."""
    n = names or [f"{abs(v):.{digits}f}{unit}" for v in (qh, qc, w)]
    put = put or ("left" if side == "right" else "right")
    sign = -1 if put == "left" else 1
    for v, edge, up, t in ((qh, hot, 1, n[0]), (qc, cold, -1, n[1])):
        if v:
            a, b = (x, edge), (x, y + up * r)
            flow(c, *((a, b) if v > 0 else (b, a)), v, full, HEAT, broad)
            if t:
                say(c, x + sign * max(0.2, 1.75 * broad * abs(v) / full if tight else broad * abs(v) / full), (edge + y + up * r) / 2, t, HEAT, put, gap=3)
    if w:
        s = 1 if side == "right" else -1
        a, b = (x + s * r, y), (x + s * (r + reach), y)
        flow(c, *((b, a) if w > 0 else (a, b)), w, full, WORK, broad)
        if n[2]:
            say(c, x + s * (r + reach / 2), y + max(0.2, broad * 1.75 * abs(w) / full), n[2], WORK, "above", gap=2)
    c.circle((x, y), r, color=colour, fill=tint(colour, 0.86), width=1.2)
    if words:
        say(c, x, y, words)


def cross(c, x, y, s=0.2, colour=HEAT):
    """The mark of a thing that does not go."""
    c.segment((x - s, y - s), (x + s, y + s), color=colour, width=2.2)
    c.segment((x - s, y + s), (x + s, y - s), color=colour, width=2.2)


def tick(c, x, y, s=0.2, colour="#15803D"):
    """The mark of a thing that goes."""
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + s, y + 0.9 * s)], color=colour, width=2.2)


def cup(c, x, y, s=1.0, what="coffee", level=0.8, warm=0.0, handle=True, back="white"):
    """A cup from the side with the middle of its floor at (x, y), 1.5 s wide and 1.3 s high. warm draws so many wisps."""
    out = lambda z: (0.52 + 0.2 * z) * s
    top = 1.3 * s
    if handle:
        c.circle((x + 0.78 * s, y + 0.72 * s), 0.3 * s, color=STOCK, width=1.6)
    c.polygon([(x - out(0), y), (x + out(0), y), (x + out(1), y + top), (x - out(1), y + top)], fill=back, color=None)
    if what:
        col = {"coffee": "#6B3E1D", "water": WATER, "cold": COLD}[what]
        k = {"coffee": 0.25}.get(what, 0.72)
        h = level * top
        c.polygon([(x - out(0), y), (x + out(0), y), (x + out(level), y + h), (x - out(level), y + h)], fill=tint(col, k), color=None)
        c.segment((x - out(level), y + h), (x + out(level), y + h), color=col, width=0.8)
    c.path([(x - out(1), y + top), (x - out(0), y), (x + out(0), y), (x + out(1), y + top)], color=STOCK, width=1.5)
    for k in range(int(warm)):
        x0 = x + (k - (warm - 1) / 2) * 0.42 * s
        c.path([(x0 + 0.07 * s * math.sin(6.28 * i / 14), y + top + (0.18 + 0.05 * i) * s) for i in range(15)], color=GREY, width=1.0)


def thermometer(c, x, y, h, part, colour=HEAT):
    """A thermometer with its bulb at (x, y). part of its height h is full."""
    c.rounded_rect(x - 0.09, y, x + 0.09, y + h, 0.09, color=STOCK, fill="white", width=0.8)
    c.segment((x, y), (x, y + part * h), color=colour, width=2.2)
    c.circle((x, y), 0.15, color=STOCK, fill=colour, width=0.8)


def cylinder(c, x, y, w, high, piston, gas=HEAT, k=0.88, sleeve=False, thick=0.16):
    """A cylinder with its floor at y, w wide, with walls of the height `high` and the lower face of a piston at y + piston."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + piston), (x - w / 2, y + piston)], fill=tint(gas, k), color=None)
    if sleeve:
        for s in (-1, 1):
            a, b = x + s * (w / 2 + 0.04), x + s * (w / 2 + 0.22)
            c.polygon([(a, y - 0.2), (b, y - 0.2), (b, y + high), (a, y + high)], fill=tint(GREY, 0.45), color=None)
        c.polygon([(x - w / 2 - 0.22, y - 0.22), (x + w / 2 + 0.22, y - 0.22), (x + w / 2 + 0.22, y - 0.04), (x - w / 2 - 0.22, y - 0.04)],
                  fill=tint(GREY, 0.45), color=None)
    c.path([(x - w / 2, y + high), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + high)], color=STOCK, width=1.6)
    c.polygon([(x - w / 2 + 0.03, y + piston), (x + w / 2 - 0.03, y + piston), (x + w / 2 - 0.03, y + piston + thick), (x - w / 2 + 0.03, y + piston + thick)],
              fill=tint(STOCK, 0.4), color=STOCK, width=0.8)
    return y + piston + thick


def area(c, f, pts, colour, k=0.8):
    """An area in the data of the plot f, under the lines."""
    c.path([f(*p) for p in pts], color=None, closed=True, fill=tint(colour, k), layer=FILL)


def bars(c, x, y0, values, names, colours, scale, w=0.8, step=1.5, digits=1, span=None, under=True, extra=None):
    """Bars up and down from the line y0, one for each value, with the value at the end of the bar and the name below or, for
    a bar that hangs, above the line."""
    n = len(values)
    a, b = span or (x - 0.75 * w, x + (n - 1) * step + 0.75 * w)
    for k, (v, name, col) in enumerate(zip(values, names, colours, strict=True)):
        xk, yk = x + k * step, y0 + v * scale
        if abs(yk - y0) > 0.004:
            c.polygon([(xk - w / 2, y0), (xk + w / 2, y0), (xk + w / 2, yk), (xk - w / 2, yk)], fill=tint(col, 0.45), color=col, width=0.9)
        down = v < 0
        say(c, xk, yk, f"${signed(v, digits)}$", col, "below" if down else "above", gap=2)
        if name:
            say(c, xk, y0, name, "mutedtext", "above" if down else "below", gap=2)
    c.segment((a, y0), (b, y0), color=STOCK, width=0.9)


__all__ = ["BACK", "BIG", "COLD", "CP", "CUP", "CV", "ENTROPY", "FILL", "GREY", "HEAT", "HIGH", "LOW", "QC", "QH", "R", "ROOM", "ROUND", "RT", "SAND", "SLOW",
           "STOCK", "STRUT", "S_ROUND", "TC", "TH", "T_HOT", "V1", "V2", "V3", "V4", "WATER", "WORK", "ZERO", "adiabat", "area", "bar_of", "bars", "bath",
           "coffee", "cross", "cup", "cylinder", "flow", "freezing", "lines", "machine", "page", "ph", "say", "signed", "steps", "thermometer", "tick",
           "tint"]
