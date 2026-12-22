"""Parts of a double line for the figures of F2, Chapter 11, drawn as an idea: tubes, taps, flasks, trap, bubbler, pump, gas bottle.

Gas is blue, a vacuum is grey, and air is red. A tap is "gas", "off" or "vacuum": it joins the flask with the lower tube, with nothing, or with the upper tube.
"""

import math

from _f2_11 import GLASS, NITROGEN, OIL, STEEL, tint

GAS = NITROGEN
VACUUM = "#7A828C"
BLACK = "#4A4A4A"
FILL = {"gas": tint(GAS, 0.72), "vacuum": tint(VACUUM, 0.62), "off": "white"}


def pipe(c, pts, fill="white", edge=GLASS, w=8.0, wall=1.3, smooth=False):
    """A tube along the points; w is its outer width in points of print."""
    c.path(pts, color=edge, width=w, smooth=smooth)
    c.path(pts, color=fill, width=w - 2 * wall, smooth=smooth)


def end(c, p, w=0.29, up=True):
    """The closed end of a tube at p."""
    x, y = p
    c.segment((x, y - w / 2) if up else (x - w / 2, y), (x, y + w / 2) if up else (x + w / 2, y), color=GLASS, width=1.3)


def tap(c, p, state, r=0.42, bore=5.0):
    """A tap with three mouths: lower tube on the left, upper tube on the right, flask below."""
    x, y = p
    c.circle(p, r, fill=tint(STEEL, 0.35), color="ink", width=0.9)
    if state == "off":
        c.segment((x - 0.8 * r, y), (x + 0.8 * r, y), color="white", width=bore)
    else:
        a = math.radians(135 if state == "gas" else 45)
        c.path([(x + 0.93 * r * math.cos(a), y + 0.93 * r * math.sin(a)), (x, y - 0.05 * r), (x, y - 0.93 * r)], color=FILL[state], width=bore)


def station(c, x, state, low, high, at, flask=None, inside=None, r=0.62, liquid=True, hose=True):
    """One tap at height `at` below the tubes, its two short tubes, and a flask on a hose. inside is what the flask holds: gas, vacuum or air."""
    way = {s: FILL[s] if s == state else "white" for s in ("gas", "vacuum")}
    pipe(c, [(x + 0.28, at + 0.28), (x + 0.5, at + 0.7), (x + 0.5, high)], fill=way["vacuum"], w=7.0)
    pipe(c, [(x - 0.28, at + 0.28), (x - 0.5, at + 0.7), (x - 0.5, low)], fill=way["gas"], w=7.0)
    if flask is not None:
        pipe(c, [(x, at - 0.3), (x, flask + 2 * r)], fill=FILL[state], edge=BLACK if hose else GLASS, w=7.0)
        bulb(c, (x, flask + r), r, inside or state, liquid)
    tap(c, (x, at), state)


def bulb(c, p, r=0.62, inside="gas", liquid=True, stopper=True):
    """A round flask with a short neck: the gas in it has the colour of what it is. Without a stopper the neck is open."""
    x, y = p
    colour = {"gas": FILL["gas"], "vacuum": FILL["vacuum"], "off": "white", "air": tint("#C0392B", 0.78)}[inside]
    c.circle(p, r, fill=colour, color=None)
    if liquid:
        a = math.asin(0.3)
        c.polygon([(x + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi + a + (math.pi - 2 * a) * i / 24 for i in range(25)]], fill=tint("#3E7D4F", 0.45), color=None)
    c.circle(p, r, color=GLASS, width=1.5)
    if not stopper:
        c.polygon([(x - 0.13, y + r - 0.08), (x + 0.13, y + r - 0.08), (x + 0.13, y + r + 0.3), (x - 0.13, y + r + 0.3)], fill=colour, color=None)
        for u in (-0.13, 0.13):
            c.segment((x + u, y + r - 0.03), (x + u, y + r + 0.3), color=GLASS, width=1.4)
        return
    c.rounded_rect(x - 0.24, y + r - 0.06, x + 0.24, y + r + 0.26, 0.04, fill=tint(GLASS, 0.5), color=GLASS, width=0.9)


def bubbler(c, x, y, s=1.0, flow=True, back=False):
    """A small vessel with oil; the inner tube comes from above at (x, y + 1.9 s) and ends under the oil. (x, y) is the middle of its floor."""
    w = 0.42 * s
    oil = 0.62 * s
    c.polygon([(x - w, y), (x + w, y), (x + w, y + oil), (x - w, y + oil)], fill=tint(OIL, 0.45), color=None)
    c.path([(x - w, y + 1.35 * s), (x - w, y), (x + w, y), (x + w, y + 0.95 * s), (x + w + 0.35 * s, y + 0.95 * s)], color=GLASS, width=1.4)
    c.path([(x - w, y + 1.35 * s), (x + w, y + 1.35 * s), (x + w, y + 1.2 * s), (x + w + 0.35 * s, y + 1.2 * s)], color=GLASS, width=1.4)
    pipe(c, [(x, y + 1.9 * s), (x, y + 0.22 * s)], fill=FILL["gas"], w=6.0 * max(1.0, 0.75 * s))
    if back:
        pipe(c, [(x, y + oil + 0.1 * s), (x, y + 0.22 * s)], fill=tint(OIL, 0.45), w=6.0 * max(1.0, 0.75 * s))
    if flow:
        for u, v, r in ((-0.24, 0.2, 0.07), (0.24, 0.32, 0.08), (-0.2, 0.46, 0.085), (0.27, 0.56, 0.09)):
            c.circle((x + u * s, y + v * s), r * s, fill="white", color=GAS, width=0.8)


def dewar(c, x, y, w=0.75, h=2.0, level=1.6):
    """A vessel with two walls and liquid nitrogen in it; (x, y) is the middle of its floor."""
    c.path([(x - w, y + h), (x - w, y + 0.3), (x - w + 0.3, y), (x + w - 0.3, y), (x + w, y + 0.3), (x + w, y + h)], fill=tint(STEEL, 0.8), color="ink", width=1.0)
    u = w - 0.16
    c.path([(x - u, y + h), (x - u, y + 0.38), (x - u + 0.22, y + 0.16), (x + u - 0.22, y + 0.16), (x + u, y + 0.38), (x + u, y + h)], fill="white", color="ink", width=0.8)
    c.path([(x - u, y + level), (x - u, y + 0.38), (x - u + 0.22, y + 0.16), (x + u - 0.22, y + 0.16), (x + u, y + 0.38), (x + u, y + level)], fill=tint(GAS, 0.6), color=None)


def trap(c, x, y, top, s=1.0, inside=None, tube=True):
    """The glass of a cold trap: a closed tube, and a thinner one that ends above its floor. The vapour comes down the middle and goes out at the right side near the top."""
    w = 0.36 * s
    c.path([(x - w, top), (x - w, y + w)] + [(x + w * math.cos(t), y + w + w * math.sin(t)) for t in [math.pi + math.pi * i / 16 for i in range(17)]] + [(x + w, top)],
           closed=True, fill="white", color=GLASS, width=1.4)
    if inside:
        inside()
    if tube:
        pipe(c, [(x, top + 0.5 * s), (x, y + 0.8 * s)], w=5.6 * s ** 0.5)


def pump(c, x, y, w=1.7, h=1.0):
    c.rounded_rect(x - w / 2, y + 0.12, x + w / 2, y + h, 0.12, fill=tint(STEEL, 0.45), color="ink", width=1.0)
    for u in (-0.32, 0.32):
        c.polygon([(x + u * w - 0.16, y), (x + u * w + 0.16, y), (x + u * w + 0.16, y + 0.12), (x + u * w - 0.16, y + 0.12)], fill=BLACK, color=None)
    c.circle((x, y + 0.12 + (h - 0.12) / 2), 0.28, fill="white", color="ink", width=0.8)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.5
        c.segment((x, y + 0.12 + (h - 0.12) / 2), (x + 0.24 * math.cos(a), y + 0.12 + (h - 0.12) / 2 + 0.24 * math.sin(a)), color="ink", width=1.4)


def gas_bottle(c, x, y, w=0.95, h=3.6, cap=False, regulator=True, chain=None):
    """A steel bottle for gas; (x, y) is the middle of its floor. Gives the mouth of the regulator."""
    r = w / 2
    c.path([(x - r, y + 0.05), (x - r + 0.05, y), (x + r - 0.05, y), (x + r, y + 0.05), (x + r, y + h - 1.1 * r)]
           + [(x + 0.16 + (r - 0.16) * math.cos(t), y + h - 1.1 * r + 1.1 * r * math.sin(t)) for t in [math.pi / 2 * i / 10 for i in range(11)]]
           + [(x - 0.16 - (r - 0.16) * math.sin(t), y + h - 1.1 * r + 1.1 * r * math.cos(t)) for t in [math.pi / 2 * i / 10 for i in range(11)]],
           closed=True, fill=tint(STEEL, 0.55), color="ink", width=1.0)
    top = y + h
    if chain is not None:
        for k in range(9):
            c.circle((x - r + (k + 0.5) * w / 9, y + chain + (0.03 if k % 2 else -0.03)), 0.075, color="ink", width=0.9)
    if cap:
        c.rounded_rect(x - 0.27, top - 0.02, x + 0.27, top + 0.62, 0.16, fill=tint("#C2571A", 0.35), color="ink", width=0.9)
        return x, top
    c.polygon([(x - 0.11, top), (x + 0.11, top), (x + 0.11, top + 0.4), (x - 0.11, top + 0.4)], fill=tint(OIL, 0.2), color="ink", width=0.7)
    c.segment((x - 0.24, top + 0.48), (x + 0.24, top + 0.48), color="ink", width=2.4)
    if not regulator:
        return x, top
    c.circle((x + 0.46, top + 0.2), 0.2, fill=tint(OIL, 0.2), color="ink", width=0.8)
    c.segment((x + 0.11, top + 0.2), (x + 0.26, top + 0.2), color="ink", width=1.6)
    for u in (0.36, 0.78):
        c.circle((x + u, top + 0.68), 0.2, fill="white", color="ink", width=0.8)
        c.segment((x + u, top + 0.68), (x + u + 0.1, top + 0.78), color="#C0392B", width=0.8)
    return x + 0.66, top + 0.2


def small_tap(c, p, is_open, r=0.24):
    """A tap in a tube that lies flat: the bore lies along the tube, or across it."""
    x, y = p
    c.circle(p, r, fill=tint(STEEL, 0.35), color="ink", width=0.9)
    if is_open:
        c.segment((x - 0.92 * r, y), (x + 0.92 * r, y), color=FILL["gas"], width=4.0)
    else:
        c.segment((x, y - 0.75 * r), (x, y + 0.75 * r), color="white", width=4.0)


def side_neck(c, p, r=0.62, stopper=True, turn=42):
    """A second neck on a flask with its middle at p, on the right side; closed by a dark stopper or open."""
    a = math.radians(turn)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def q(s, t):
        return p[0] + s * u[0] + t * v[0], p[1] + s * u[1] + t * v[1]

    c.polygon([q(r - 0.08, -0.15), q(r + 0.34, -0.15), q(r + 0.34, 0.15), q(r - 0.08, 0.15)], fill="white", color=None)
    for t in (-0.15, 0.15):
        c.segment(q(r - 0.02, t), q(r + 0.34, t), color=GLASS, width=1.4)
    if stopper:
        c.polygon([q(r + 0.2, -0.11), q(r + 0.36, -0.21), q(r + 0.56, -0.21), q(r + 0.56, 0.21), q(r + 0.36, 0.21), q(r + 0.2, 0.11)], fill=BLACK, color="ink", width=0.6)


def state(c, x, letter, supply=True, turned="gas", stopper=True, blocked=False):
    """One state of a small line, 3.3 wide, for lab:air-follow-the-gas. The left tap lets gas in; the tap over the flask joins it to a tube; blocked closes the bubbler."""
    low, high, s = 5.0, 5.75, 0.9
    pipe(c, [(x + 0.62, low), (x + 0.62, low - 1.0)], fill=FILL["gas"], w=6.0)
    bubbler(c, x + 0.62, low - 2.2, s=s, flow=False)
    if blocked:
        c.polygon([(x + 0.62 + 0.72 * s, low - 2.2 + 0.88 * s), (x + 0.62 + 1.0 * s, low - 2.2 + 0.88 * s), (x + 0.62 + 1.0 * s, low - 2.2 + 1.27 * s), (x + 0.62 + 0.72 * s, low - 2.2 + 1.27 * s)], fill=BLACK, color="ink", width=0.6)
    station(c, x + 2.15, turned, low, high, 3.5, flask=0.55, inside="off")
    side_neck(c, (x + 2.15, 0.55 + 0.62), stopper=stopper)
    pipe(c, [(x + 0.05, low), (x + 2.85, low)], fill=FILL["gas"])
    pipe(c, [(x + 1.2, high), (x + 2.95, high)], fill=FILL["vacuum"])
    pipe(c, [(x + 2.65, 4.3), (x + 2.65, high - 0.13)], fill=FILL["vacuum"] if turned == "vacuum" else "white", w=7.0)
    end(c, (x + 2.85, low))
    end(c, (x + 1.2, high))
    small_tap(c, (x + 0.22, low), supply)
    c.text((x + 0.22, 6.0), rf"\textbf{{{letter}}}", gap=0)
