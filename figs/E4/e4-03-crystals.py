"""E4, Chapter 3: olivine from the measured places of its atoms, and a granite from near. The places are those of data/E4/olivine-and-garnet,
places.csv, and the edges of the cell those of cells.csv in the same folder."""

import itertools

from _e4_gst import (
    BACK,
    FILL,
    FULL,
    GREY,
    INK,
    ION,
    KFELDSPAR,
    LABEL,
    MARK,
    MELT,
    MICA,
    OLIVINE,
    PALE,
    PLAGIOCLASE,
    QUARTZ,
    W,
    ball,
    bold,
    card,
    figure,
    grains,
    math,
    np,
    page,
    radii,
    rect,
    table,
    tint,
    way,
    words,
)

COLOURS = "real"
# the symmetry of the record 9000166: (sign and shift) for x, y and z
MOVES = [((s, a), (t, b), (u, d)) for s, a, t, b, u, d in (
    (1, 0, 1, 0, 1, 0), (1, 0, 1, 0, -1, 0.5), (-1, 0, -1, 0, 1, 0.5), (1, 0.5, -1, 0.5, 1, 0.5),
    (-1, 0.5, 1, 0.5, -1, 0.5), (-1, 0.5, 1, 0.5, 1, 0), (1, 0.5, -1, 0.5, -1, 0), (-1, 0, -1, 0, -1, 0))]


def slab(low, high, kinds, cells=((-1, 3), (-1, 3))):
    """The atoms of olivine with x between low and high (parts of the edge a), as (kind, y in pm, z in pm)."""
    edge = next(r for r in table("olivine-and-garnet", "cells.csv") if r["record"] == "9000166")
    b, c = float(edge["b_pm"]), float(edge["c_pm"])
    out = []
    for r in table("olivine-and-garnet", "places.csv"):
        kind = "".join(k for k in r["site"] if k.isalpha())
        if kind not in kinds:
            continue
        for m in MOVES:
            x, y, z = (s * float(r[k]) + d for (s, d), k in zip(m, "xyz", strict=True))
            x = (x + 0.5) % 1 - 0.5
            if low <= x <= high:
                for i, j in itertools.product(range(*cells[0]), range(*cells[1])):
                    p = (kind, round(b * (y % 1 + i), 1), round(c * (z % 1 + j), 1))
                    if not any(q[0] == kind and math.hypot(p[1] - q[1], p[2] - q[2]) < 5 for q in out):
                        out.append(p)
    return out


def cut(c, x, y, scale, keep, swap=None, size="", back=BACK):
    """A cut through olivine: a layer of oxygen and, on top of it, the ions in its gaps. x and y are the place of the origin on the page,
    scale is the number of pm in a centimetre. keep says which places are drawn. swap is {place: ion}: the seat of
    magnesium that is nearest to the place gets this guest. Returns the places of the guests."""
    size6, size4 = radii(6), radii(4)
    r = {"Mg": size6["Mg", 2], "Si": size4["Si", 4], "O": 140}
    mine = [(x + u / scale, y + v / scale) for _, u, v in slab(-0.12, 0.12, ("Mg",))]
    guests = {min((p for p in mine if keep(*p)), key=lambda p, q=q: math.dist(p, q)): g for q, g in (swap or {}).items()}
    for low, high, kinds, layer in ((-0.32, -0.18, ("O",), back), (-0.12, 0.12, ("Mg", "Si"), MARK)):
        for kind, u, v in slab(low, high, kinds):
            p = (x + u / scale, y + v / scale)
            if not keep(*p):
                continue
            guest = guests.get(p) if kind == "Mg" else None
            name = guest or kind
            rad = (size6[guest, 2] if guest else r[kind]) / scale
            c.circle(p, rad, color=ION[name], fill=tint(ION[name], 0.82 if kind == "O" else 0.45), width=0.9 if kind == "O" else 1.2, layer=layer)
            if kind == "Mg":
                words(c, *p, rf"\textbf{{{name}}}" if guest else name, size=size)
    return list(guests)


@figure("e4-03-opening-olivine-with-guests", size=(FULL, 3.4), aspect="auto", kind="crystal",
        alt="A cut through olivine at the scale of atoms. A layer of large oxygen balls lies behind small ions of magnesium and silicon in the gaps. One seat of magnesium holds nickel, which has nearly the same size. To the right, in the melt, lies a barium ion that is almost twice as wide as a seat.")
def opening(c):
    """E4, Chapter 3, fig:gst-opening."""
    page(c, FULL, 3.4)
    s = 145.0
    rect(c, 0, 0.8, W, 8.63, color=None, fill=tint(MELT, 0.86), layer=BACK)
    (seat,) = cut(c, -2.2, 0.0, s, lambda x, y: 0.95 < x < 8.1 and 1.75 < y < 7.7, swap={(5.6, 4.8): "Ni"})
    c.circle(seat, 0.62, color=INK, width=1.0, dash="dashed", layer=LABEL)
    ba = radii(6)["Ba", 2] / s
    ball(c, 11.0, 4.7, ba, ION["Ba"], r"\textbf{Ba}", k=0.45)
    words(c, 11.0, 3.35, "barium, 135 pm")
    words(c, 11.0, 2.9, "outside, in the melt", color=GREY)
    words(c, 11.0, 6.7, "a seat of magnesium,")
    words(c, 11.0, 6.25, "72 pm, at the same scale")
    c.circle((11.0, 4.7), 72 / s, color=INK, width=1.2, dash="dashed", layer=LABEL)
    c.segment((11.0, 6.0), (11.0, 5.25), color=INK, width=0.8, layer=LABEL)
    c.segment((0.3, 0.42), (0.3 + 200 / s, 0.42), color=INK, width=1.6)
    words(c, 1.85, 0.42, "200 pm", pos="right")
    for x, name, text in ((4.6, "O", "oxygen"), (6.9, "Mg", "magnesium"), (9.7, "Si", "silicon"), (11.9, "Ni", "nickel")):
        c.circle((x, 0.42), 0.17, color=ION[name], fill=tint(ION[name], 0.82 if name == "O" else 0.45), width=1.0, layer=MARK)
        words(c, x + 0.27, 0.42, text, pos="right")


@figure("e4-03-three-views-olivine", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three cards about olivine. Left, what you see: green grains in a dark stone. In the middle, what the particles do: magnesium and iron share the seats between large oxygens. Right, what we write: magnesium and iron in one bracket with the number 2, then silicon and four oxygens.")
def three_views(c):
    """E4, Chapter 3, fig:gst-three-views."""
    page(c, FULL, 2.9)
    for k, head in enumerate(("what you see", "what the particles do", "what we write")):
        x = 0.1 + 4.5 * k
        card(c, x, 0.2, x + 4.25, 7.2, color=PALE)
        bold(c, x + 2.12, 6.8, head)
    a = np.radians(np.arange(0, 360, 12))
    wave = 1 + 0.05 * np.sin(3 * a) + 0.04 * np.cos(5 * a)
    c.polygon(list(zip(2.22 + 1.85 * wave * np.cos(a), 3.7 + 2.2 * wave * np.sin(a), strict=True)), fill="#4B5563", color=INK, width=1.0, layer=FILL)
    rng = np.random.default_rng(5)
    spots = [(2.5, 4.3, 0.52), (1.5, 3.2, 0.42), (2.7, 2.65, 0.45), (1.55, 4.75, 0.33), (3.4, 3.5, 0.3), (2.2, 3.55, 0.2), (3.1, 5.05, 0.22), (1.9, 2.2, 0.22), (0.95, 4.0, 0.2)]
    for x, y, r in spots:
        t = np.arange(0, 6) * np.pi / 3 + rng.uniform(0, 1)
        q = r * rng.uniform(0.8, 1.15, 6)
        c.polygon(list(zip(x + q * np.cos(t), y + q * np.sin(t), strict=True)), fill=tint(OLIVINE, 0.35), color="#ECFCCB", width=0.7, layer=MARK)
    words(c, 2.22, 0.75, "olivine in a dark stone")
    cut(c, 1.45, 0.05, 210.0, lambda x, y: 5.3 < x < 8.15 and 1.75 < y < 5.7, swap={(6.2, 3.0): "Fe", (7.4, 4.9): "Fe"}, size="footnotesize", back=FILL)
    words(c, 6.72, 0.75, "one kind of seat, two ions")
    c.label((11.2, 4.4), r"\mathrm{(Mg,Fe)_2SiO_4}", pos="center", size="large")
    c.segment((10.0, 4.1), (11.0, 4.1), color=INK, width=0.8)
    way(c, (10.5, 3.3), (10.5, 4.0), color=GREY)
    words(c, 11.2, 2.95, "they share the seats")
    words(c, 11.2, 2.5, "among six oxygens")
    words(c, 11.2, 0.75, "a formula with a bracket")


def tablet(x, y, long, wide, turn):
    """A crystal with straight edges and two short corners cut off, as six points."""
    u, v = np.array([math.cos(turn), math.sin(turn)]), np.array([-math.sin(turn), math.cos(turn)])
    shape = ((-0.38, -0.5), (0.5, -0.5), (0.5, 0.2), (0.38, 0.5), (-0.5, 0.5), (-0.5, -0.2))
    return [tuple(np.array([x, y]) + s * long * u + t * wide * v) for s, t in shape]


def apart(p, q, gap=0.12):
    """True if a straight line fits between the two shapes."""
    for a, b in itertools.chain(zip(p, p[1:] + p[:1], strict=True), zip(q, q[1:] + q[:1], strict=True)):
        n = np.array([a[1] - b[1], b[0] - a[0]])
        n = n / np.hypot(*n)
        s, t = np.dot(p, n), np.dot(q, n)
        if s.max() + gap < t.min() or t.max() + gap < s.min():
            return True
    return False


SIZES = [("Kfs", 4.0, 2.1), ("Kfs", 3.6, 2.0), ("pl", 3.2, 1.7), ("pl", 3.0, 1.5), ("Kfs", 3.0, 1.7), ("pl", 2.4, 1.3), ("pl", 2.2, 1.2), ("mi", 1.7, 0.45),
         ("mi", 1.5, 0.45), ("mi", 1.4, 0.4), ("mi", 1.2, 0.4), ("mi", 1.2, 0.4)]
SEED, QZ, MI = 3, [(3.4, 6.95), (7.6, 6.9), (8.9, 1.35), (3.0, 1.2), (12.3, 1.2)], [(3.2, 6.15), (13.05, 2.55), (6.2, 2.65)]


@figure("e4-03-a-granite-from-near", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A drawing of a granite about two centimetres wide. Pink potassium feldspar and pale blue plagioclase have straight edges, dark flakes of mica lie between them, and clear quartz fills the rest. Each kind has its letters.")
def granite(c):
    """E4, Chapter 3, fig:gst-granite."""
    page(c, FULL, 3.1)
    x0, y0, x1, y1 = 0.1, 0.75, 13.36, 7.75
    for q in grains(x0, y0, x1, y1, 30, 11, rounds=2):
        c.polygon(q, fill=QUARTZ, color=GREY, width=0.7, layer=BACK)
    rng, put = np.random.default_rng(SEED), []
    for kind, long, wide in SIZES:
        for _ in range(4000):
            q = tablet(rng.uniform(x0, x1), rng.uniform(y0, y1), long, wide, rng.uniform(0, math.pi))
            if all(x0 < u < x1 and y0 < v < y1 for u, v in q) and all(apart(q, o) for _, o in put):
                put.append((kind, q))
                break
        else:
            raise ValueError(f"no room for {kind}")
    for k, (kind, q) in enumerate(put):
        m = np.mean(q, axis=0)
        a, b = np.subtract(q[1], q[0]), np.subtract(q[5], q[0])
        paint = {"Kfs": tint(KFELDSPAR, 0.25), "pl": tint(PLAGIOCLASE, 0.55), "mi": tint(MICA, 0.15)}[kind]
        c.polygon(q, fill=paint, color=INK, width=0.9, layer=FILL)
        a = a / np.hypot(*a)
        if kind == "pl":                                      # thin stripes, as plagioclase often has them
            n, long, wide = np.array([-a[1], a[0]]), SIZES[k][1], SIZES[k][2]
            for s in (-0.33, 0.33):
                c.segment(tuple(m + s * wide * n - 0.36 * long * a), tuple(m + s * wide * n + 0.36 * long * a), color="#FFFFFF", width=1.2, layer=FILL)
        if kind == "mi":                                      # the lines along which it splits
            n, long, wide = np.array([-a[1], a[0]]), SIZES[k][1], SIZES[k][2]
            for s in (-0.2, 0.2):
                c.segment(tuple(m + s * wide * n - 0.4 * long * a), tuple(m + s * wide * n + 0.4 * long * a), color=PALE, width=0.6, layer=FILL)
        else:
            words(c, *m, kind)
    for x, y in QZ:
        words(c, x, y, "qz")
    for x, y in MI:
        words(c, x, y, "mi")
    unit = (x1 - x0) / 2.0                                    # the picture is 2 cm wide
    c.segment((x0, 0.35), (x0 + unit / 2, 0.35), color=INK, width=1.6)
    words(c, x0 + unit / 2 + 0.2, 0.35, "5 mm", pos="right")
    words(c, x1, 0.35, "a drawing, not a photograph", pos="left", color=GREY)
