"""Shared by the figures of F2, Chapter 6: a plate, a bath, a flask that hangs in a clamp, a condenser, and a liquid whose colour is its temperature.

The sizes are centimetres of the real thing. `round_flask` of `ch.glass` has its lowest point at `at`.
"""

from _f2_04 import STEEL, tint
from _f2_05 import ring

COLD = "#3B78A8"          # cold
WARM = "#E0A030"          # warm
HOT = "#B3471B"           # hot
BURNT = "#5A3416"         # what sticks to the ground of a pot


def mix(a, b, t):
    """The colour between a and b."""
    pa, pb = ([int(q[i:i + 2], 16) for i in (1, 3, 5)] for q in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(pa, pb, strict=True))


def heat(t, k=0.55):
    """The colour of a share t of the way from cold to hot, mixed with white."""
    t = min(1.0, max(0.0, t))
    colour = mix(COLD, WARM, 2 * t) if t < 0.5 else mix(WARM, HOT, 2 * t - 1)
    return mix(colour, "#FFFFFF", k)


def layered(c, outline, at, high, colour, n=48):
    """Fill a vessel up to the height `high` with bands; colour(z / high) gives the colour of a band."""
    for i in range(n):
        lo, hi = high * i / n, high * (i + 1) / n
        c.path(ring(outline, at, lo if i else None, min(high, hi + 0.02)), closed=True, color=None, fill=colour((i + 0.5) / n))
    top = ring(outline, at, None, high)
    r = max(abs(a - at[0]) for a, b in top if abs(b - at[1] - high) < 1e-6)
    c.segment((at[0] - r, at[1] + high), (at[0] + r, at[1] + high), color=STEEL, width=0.7)


def plate(c, x, top, w=11.0, h=2.6, glow=False, dial=True):
    """A hot plate from the side; `top` is the height of its surface."""
    c.rounded_rect(x - w / 2, top - h, x + w / 2, top - 0.35, 0.3, fill=tint(STEEL, 0.78), width=0.9)
    c.rounded_rect(x - 0.48 * w, top - 0.35, x + 0.48 * w, top, 0.1, fill=HOT if glow else tint(STEEL, 0.4), width=0.8)
    if dial:
        for s in (-1, 1):
            c.circle((x + s * 0.3 * w, top - 0.35 - (h - 0.35) / 2), 0.55, fill="white", width=0.8)
            c.segment((x + s * 0.3 * w, top - 0.35 - (h - 0.35) / 2), (x + s * 0.3 * w + 0.3, top - 0.05 - (h - 0.35) / 2), width=0.9)


# ---------------------------------------------------------------------------------------------- parts of an apparatus
OIL = "#C9A227"           # silicone oil
SAND = "#B08D57"          # sand
SOLVENT = COLD            # the liquid in a flask
WATER_IN = "#1D4ED8"      # cooling water


def heater_plate(c, x, top, w=11.0, h=2.6, on=False):
    """A plate without dials, for small drawings."""
    plate(c, x, top, w=w, h=h, glow=on, dial=False)
    c.circle((x + 0.34 * w, top - 0.35 - (h - 0.35) / 2), 0.45, fill="white", width=0.7)


def dish(c, x, floor, r=7.0, h=6.0, level=4.6, fill=None, line=OIL):
    """A dish with a bath in it, cut open. Draw the flask after it. Gives the height of the bath."""
    c.path([(x - r, floor + 0.2), (x + r, floor + 0.2), (x + r, floor + level), (x - r, floor + level)], closed=True, color=None,
           fill=fill or tint(line, 0.62))
    c.segment((x - r, floor + level), (x + r, floor + level), color=line, width=0.8)
    c.path([(x - r - 0.25, floor + h), (x - r, floor + h), (x - r, floor + 0.2), (x + r, floor + 0.2), (x + r, floor + h), (x + r + 0.25, floor + h)],
           width=1.5, color=STEEL)
    return floor + level


def hung(c, at, capacity=250, volume=100, fill=None, neck=4.0, line=SOLVENT, vapour=None):
    """A round flask with a liquid of one colour, and with vapour over it when `vapour` is a colour."""
    from chb.figlib import chem as ch
    p = ch.glass.round_flask(c, at, capacity, liquid=0, neck=neck)
    if volume:
        z = ch.glass.level(p.outline, volume)
        if vapour:
            c.path(ring(p.outline, at, z, float(p.port("mouth")[1]) - at[1] - 0.9), closed=True, color=None, fill=tint(vapour, 0.5))
        c.path(ring(p.outline, at, None, z), closed=True, color=None, fill=fill or tint(line, 0.62))
        r = max(abs(a - at[0]) for a, b in ring(p.outline, at, None, z) if abs(b - at[1] - z) < 1e-6)
        c.segment((at[0] - r, at[1] + z), (at[0] + r, at[1] + z), color=line, width=0.8)
    for s in (-1, 1):
        c.path([(at[0] + s * a, at[1] + b) for a, b in p.outline], width=0.9)
    return p


def bar(c, p, w=2.4, turn=0.0, colour="#FFFFFF"):
    """A stirring bar with its middle at p."""
    import math
    a = math.radians(turn)
    h = 0.32
    pts = []
    for cx, a0 in ((w / 2 - h, -90), (-w / 2 + h, 90)):
        for k in range(9):
            t = math.radians(a0 + 180 * k / 8)
            pts.append((cx + h * math.cos(t), h * math.sin(t)))
    c.path([(p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)) for u, v in pts], closed=True, fill=colour, width=0.9)


def probe(c, tip, bend, socket, colour="ink"):
    """A sensor: a steel rod up from its tip, and a cable by way of the point `bend` to the plate."""
    x, y = tip
    c.path([(x, y), (x, bend[1])], width=2.4, color=STEEL)
    c.circle(tip, 0.32, fill=HOT if colour == "hot" else STEEL, color=None)
    c.path([(x, bend[1]), (x + 0.4 * (bend[0] - x), bend[1] + 1.0), bend, (0.5 * (bend[0] + socket[0]) + 0.6, 0.5 * (bend[1] + socket[1])), socket],
           width=0.9, smooth=True)


def jack(c, x, floor, top, w=9.0):
    """A lifting table between two heights."""
    for y in (floor, top - 0.4):
        c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.4, 0.1, fill=tint(STEEL, 0.55), width=0.8)
    n = 2 if top - floor > 3 else 1
    lo, hi = floor + 0.4, top - 0.4
    for i in range(n):
        a, b = lo + (hi - lo) * i / n, lo + (hi - lo) * (i + 1) / n
        c.segment((x - 0.4 * w, a), (x + 0.4 * w, b), width=1.4, color=STEEL)
        c.segment((x + 0.4 * w, a), (x - 0.4 * w, b), width=1.4, color=STEEL)


def rack(c, x, floor, top, holds=(), foot=(-2.0, 8.0)):
    """A stand: rod at x, foot from x+foot[0] to x+foot[1], and clamps that end at the points of `holds`."""
    c.rounded_rect(x + foot[0], floor - 0.6, x + foot[1], floor, 0.1, fill=tint(STEEL, 0.4), width=0.8)
    c.segment((x, floor), (x, top), width=2.6, color=STEEL)
    for p in holds:
        c.segment((x, p[1]), p, width=2.0, color=STEEL)
        c.path([(x - 0.45, p[1] - 0.45), (x + 0.45, p[1] - 0.45), (x + 0.45, p[1] + 0.45), (x - 0.45, p[1] + 0.45)], closed=True, fill=STEEL, color=None)
        s = 1 if p[0] > x else -1
        c.path([(p[0] - s * 0.7, p[1] + 0.55), (p[0], p[1] + 0.55)], width=1.6, color=STEEL)
        c.path([(p[0] - s * 0.7, p[1] - 0.55), (p[0], p[1] - 0.55)], width=1.6, color=STEEL)
        c.segment((p[0] - s * 0.7, p[1] - 0.55), (p[0] - s * 0.7, p[1] + 0.55), width=1.6, color=STEEL)


def condenser(c, joint, length=12.0, full=1.0, height=None, side=-1, arms=True, vapour=HOT, drops=True, gap=1.4):
    """A condenser that stands on the flask at `joint`. full is the share of the jacket with water in it, `height` the share of
    the jacket below the ring; None draws no vapour. The arms are on the side `side`. Gives the points of both arms, the top and the ring."""
    x, y = joint
    a, b = y + gap, y + gap + length
    top = b + 1.6
    c.path([(x - 1.4, a), (x + 1.4, a), (x + 1.4, b), (x - 1.4, b)], closed=True, color=None, fill="white")
    if full:
        c.path([(x - 1.4, a), (x + 1.4, a), (x + 1.4, a + full * length), (x - 1.4, a + full * length)], closed=True, color=None, fill=tint(WATER_IN, 0.78))
    c.path([(x - 0.95, y - 0.9), (x + 0.95, y - 0.9), (x + 0.95, y + 0.2), (x + 0.55, y + 0.7), (x + 0.55, top), (x - 0.55, top), (x - 0.55, y + 0.7), (x - 0.95, y + 0.2)],
           closed=True, color=None, fill="white")
    at = None
    if height is not None:
        at = min(top, a + height * length)
        n = 14
        for i in range(n):
            lo, hi = y - 0.9 + (at - y + 0.9) * i / n, y - 0.9 + (at - y + 0.9) * (i + 1) / n
            r = 0.9 if hi < y + 0.3 else 0.55
            c.path([(x - r, lo), (x + r, lo), (x + r, hi), (x - r, hi)], closed=True, color=None, fill=tint(vapour, 0.5 + 0.42 * (i / n) ** 1.5))
        if drops:
            z = a + 0.4
            k = 0
            while z < at - 0.2:
                c.circle((x + (0.38 if k % 2 else -0.38), z), 0.16, fill=tint(COLD, 0.25), color=None)
                z += 0.62
                k += 1
    for s in (-1, 1):
        c.path([(x + s * 0.95, y - 0.9), (x + s * 0.95, y + 0.2), (x + s * 0.55, y + 0.7), (x + s * 0.55, top)], width=0.9)
        c.path([(x + s * 0.55, a - 0.25), (x + s * 1.4, a), (x + s * 1.4, b), (x + s * 0.55, b + 0.25)], width=0.9)
    low, high = (x + side * 1.4, a + 1.0), (x + side * 1.4, b - 1.0)
    if arms:
        for p in (low, high):
            wet = p is low or full > 0.95
            c.path([(p[0], p[1] - 0.3), (p[0] + side * 1.3, p[1] - 0.3), (p[0] + side * 1.3, p[1] + 0.3), (p[0], p[1] + 0.3)], closed=True, color=None,
                   fill=tint(WATER_IN, 0.78) if wet else "white")
            for d in (-0.3, 0.3):
                c.segment((p[0], p[1] + d), (p[0] + side * 1.3, p[1] + d), width=0.9)
    return {"in": (low[0] + side * 1.3, low[1]), "out": (high[0] + side * 1.3, high[1]), "top": (x, top), "ring": at, "low": a, "high": b}


def dots(c, box, n, seed=1, r=0.13, gap=0.45, colour=HOT):
    """n small dots at random places of a box, not closer than gap: molecules of a vapour."""
    import random
    rnd = random.Random(seed)
    got = []
    for _ in range(20000):
        if len(got) == n:
            break
        p = (rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap ** 2 for q in got):
            got.append(p)
    for p in got:
        c.circle(p, r, fill=colour, color=None)
    return got


def cross(c, p, r=0.9, color=HOT):
    """A cross for a thing that is not right."""
    for s in (-1, 1):
        c.segment((p[0] - r, p[1] - s * r), (p[0] + r, p[1] + s * r), color=color, width=2.4)


def good(c, p, r=0.9, color="#0F6868"):
    """A tick for a thing that is right."""
    c.path([(p[0] - r, p[1]), (p[0] - 0.25 * r, p[1] - 0.75 * r), (p[0] + r, p[1] + 0.8 * r)], color=color, width=2.4)


# ------------------------------------------------------------------------------------------------------ frame of a graph
def frame(c, x, y, xticks=(), yticks=(), xname="", yname="", size=(11.4, 7.4), at=(1.7, 1.5), xtext=None, ytext=None, k=1.0):
    """Two axes in the window `size`. x and y are the ranges. Gives the function from numbers to places.
    All lengths are multiplied by k, for a graph beside drawings with a larger scale."""
    w, h = size
    c.view(0, w, 0, h)
    x0, y0, x1, y1 = at[0], at[1], w - 0.4 * k, h - 0.7 * k

    def q(u, v):
        return x0 + (u - x[0]) / (x[1] - x[0]) * (x1 - x0), y0 + (v - y[0]) / (y[1] - y[0]) * (y1 - y0)
    c.segment((x0, y0), (x1, y0), width=1.0)
    c.segment((x0, y0), (x0, y1), width=1.0)
    for i, u in enumerate(xticks):
        p = q(u, y[0])
        c.segment(p, (p[0], p[1] - 0.12 * k), width=0.8)
        c.text((p[0], p[1] - 0.4 * k), xtext[i] if xtext else f"{u:g}".replace("-", "\u2212"), size="small", gap=0)
    for i, v in enumerate(yticks):
        p = q(x[0], v)
        c.segment(p, (p[0] - 0.12 * k, p[1]), width=0.8)
        c.text((p[0] - 0.28 * k, p[1]), ytext[i] if ytext else f"{v:g}".replace("-", "\u2212"), pos="left", size="small", gap=0)
    c.text(((x0 + x1) / 2, 0.35 * k), xname, gap=0, size="small")
    c.text((0.1 * k, h - 0.25 * k), yname, pos="right", gap=0, size="small")
    return q


# --------------------------------------------------------------------------------- the numbers of the chapter, computed once
CP = 4.18                 # J/(g K), water
MELT = 6007 / 18.015      # J/g, ice


def waiting(t, addition, half):
    """The share of the whole reagent that is in the flask and has not reacted at the time t (all in minutes)."""
    import math
    k = math.log(2) / half
    top = (1 - math.exp(-k * min(t, addition))) / (k * addition)
    return top if t <= addition else top * math.exp(-k * (t - addition))


def flask_temperature(addition, half, heat_=10000.0, mass=100.0, loss=1.0, bath=5.0, end=60.0, step=0.01):
    """The temperature of a flask in a bath against the time, by small steps: [(minute, degree), ...]. loss is in W/K."""
    import math
    k = math.log(2) / half / 60
    T, w, t, out = bath, 0.0, 0.0, []
    dt = step * 60
    while t <= end * 60 + 1e-6:
        out.append((t / 60, T))
        rate = k * w
        come = 1 / (addition * 60) if t < addition * 60 else 0.0
        T += (heat_ * rate - loss * (T - bath)) / (mass * CP) * dt
        w += (come - rate) * dt
        t += dt
    return out


assert [round(waiting(30, 30, h), 2) for h in (1, 10, 60)] == [0.05, 0.42, 0.85]
