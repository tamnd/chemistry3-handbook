"""The outer clouds of a metal for the figures of I3: one s, three p and five d, drawn from their angular parts.

    cloud(c, (2.0, 2.0), "x2-y2", 1.1, hue=FLOOR)
    cloud(c, (2.0, 2.0), "z", 1.1, hue=EMPTY, dash="dashed", fill=None)      # an empty one

s is the length of the longest lobe in centimetres. The lobes have the shape of the angular part, as in I2, Chapter 4, and their size says
nothing about the size of a real cloud. x comes to the reader, y goes to the right, z goes up. Run the file to check it.
"""

import math

from _i3 import METAL
from _i3_complex import seen

from chb.figlib import tint

H = math.sqrt(0.5)
PART = {"s": lambda x, y, z: 1.0, "x": lambda x, y, z: x, "y": lambda x, y, z: y, "z": lambda x, y, z: z,
        "z2": lambda x, y, z: (3 * z * z - 1) / 2, "x2-y2": lambda x, y, z: x * x - y * y,
        "xy": lambda x, y, z: 2 * x * y, "xz": lambda x, y, z: 2 * x * z, "yz": lambda x, y, z: 2 * y * z}
RING = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0))
LOBES = {"x": RING[:2], "y": RING[2:], "z": ((0, 0, 1), (0, 0, -1)), "z2": ((0, 0, 1), (0, 0, -1)), "x2-y2": RING,
         "xy": ((H, H, 0), (-H, -H, 0), (H, -H, 0), (-H, H, 0)), "xz": ((H, 0, H), (-H, 0, -H), (H, 0, -H), (-H, 0, H)),
         "yz": ((0, H, H), (0, -H, -H), (0, H, -H), (0, -H, H))}
NAME = {"s": r"\mathrm{s}", "x": r"\mathrm{p}_x", "y": r"\mathrm{p}_y", "z": r"\mathrm{p}_z", "z2": r"\mathrm{d}_{z^2}",
        "x2-y2": r"\mathrm{d}_{x^2-y^2}", "xy": r"\mathrm{d}_{xy}", "xz": r"\mathrm{d}_{xz}", "yz": r"\mathrm{d}_{yz}"}


def _hull(pts):
    pts = sorted({(round(x, 5), round(y, 5)) for x, y in pts})

    def half(row):
        out = []
        for p in row:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]):
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def lobe(name, way, turn, tilt):
    """The outline of one lobe on the page, for the size 1."""
    f = PART[name]
    help_ = (0.3, 0.5, 0.81)
    u = (way[1] * help_[2] - way[2] * help_[1], way[2] * help_[0] - way[0] * help_[2], way[0] * help_[1] - way[1] * help_[0])
    n = math.sqrt(sum(k * k for k in u))
    u = tuple(k / n for k in u)
    v = (way[1] * u[2] - way[2] * u[1], way[2] * u[0] - way[0] * u[2], way[0] * u[1] - way[1] * u[0])
    pts = [(0.0, 0.0)]
    for i in range(37):
        a = math.radians(2.5 * i)
        for k in range(40):
            b = math.radians(9 * k)
            d = [math.cos(a) * w + math.sin(a) * (math.cos(b) * p + math.sin(b) * q) for w, p, q in zip(way, u, v, strict=True)]
            g = f(*d)
            if g * f(*way) <= 0 or (name == "z2" and i > 21):
                continue
            pts.append(seen([k * abs(g) for k in d], turn, tilt)[:2])
    return _hull(pts)


def cloud(c, o, name, s=1.0, hue=METAL, turn=28.0, tilt=18.0, light=0.6, width=1.0, dash="solid", axes=0.0, word=0.0, core=0.06):
    """One cloud of a metal at o. axes is the length of thin axes in lobes, word the distance of the name below o."""
    put = lambda p: (o[0] + s * p[0], o[1] + s * p[1])
    kw = {"fill": tint(hue, light) if light is not None else None, "color": hue, "width": width, "dash": dash}
    parts = []
    if axes:
        for k in range(3):
            for sign in (1, -1):
                p = [0.0, 0.0, 0.0]
                p[k] = sign * axes
                q = seen(p, turn, tilt)
                parts.append((0.5 * q[2] - 0.02, lambda q=q: c.segment(o, put(q), color="light", width=0.8)))
    if name == "s":
        parts.append((0.0, lambda: c.circle(o, 0.5 * s, **kw)))
    for way in LOBES.get(name, ()):
        pts = [put(p) for p in lobe(name, way, turn, tilt)]
        parts.append((0.55 * seen(way, turn, tilt)[2], lambda pts=pts: c.polygon(pts, **kw)))
    if name == "z2":                                                    # the ring round the middle, its far half and its near half
        for near in (False, True):
            def half(r, near=near):
                a = [math.radians(t) for t in range(-90, 91, 6)]
                back = math.radians(turn) + (0 if near else math.pi)
                return [put(seen((r * math.cos(back + t), r * math.sin(back + t), 0), turn, tilt)) for t in a]
            out, inn = half(0.46), half(0.16)

            def draw(out=out, inn=inn):
                c.polygon(out + inn[::-1], fill=kw["fill"], color=None, width=0)
                c.path(out, color=hue, width=width, dash=dash)
                c.path(inn, color=hue, width=width, dash=dash)
            parts.append((0.05 if near else -0.05, draw))
    if core:
        parts.append((0.01, lambda: c.circle(o, core, fill="ink", color="ink", width=0.5)))
    for _, f in sorted(parts, key=lambda t: t[0]):
        f()
    if word:
        c.label((o[0], o[1] - word), NAME[name], pos="center", gap=0)


def check():
    """The nine angular parts are at right angles to each other: the mean of each product over the sphere is zero."""
    n, places = 4000, []
    for k in range(n):                                                  # an even spread of places on the sphere
        z = 1 - (2 * k + 1) / n
        a = k * math.pi * (3 - math.sqrt(5))
        r = math.sqrt(1 - z * z)
        places.append((r * math.cos(a), r * math.sin(a), z))
    names = list(PART)
    for i, p in enumerate(names):
        for q in names[:i]:
            assert abs(sum(PART[p](*w) * PART[q](*w) for w in places) / n) < 2e-3, (p, q)
        for way in LOBES.get(p, ()):
            assert abs(abs(PART[p](*way)) - 1) < 1e-9
    print("the clouds of I3: checked")


if __name__ == "__main__":
    check()
