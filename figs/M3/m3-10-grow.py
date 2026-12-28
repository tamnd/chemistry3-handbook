"""M3, Chapter 10, Section 3: a valley that leans, fourteen metals, room for growth, and strips that bow."""

from _m3_10 import *

# millionths for a kelvin at 20 degrees (Corruccini and Gniewek 1961) and the melting point in kelvins
METALS = (("Pb", 29, 600.7), ("Mg", 25.4, 923), ("Al", 23.0, 933.5), ("Ag", 19.2, 1234.9), ("Au", 14.1, 1336.2), ("Cu", 16.7, 1357.8), ("Ni", 12.6, 1728),
          ("Fe", 11.6, 1809), ("Ti", 8.3, 1939), ("Pt", 8.9, 2042), ("Cr", 5.1, 2130), ("Mo", 5.07, 2890), ("W", 4.49, 3680), ("Sn", 20.5, 505.1))
assert len(METALS) == 14 and all(1.0 <= a * t * 1e-4 < 2.45 for _, a, t in METALS)
A_STRIP, B_STRIP = "#B45309", "#0F6868"


def bow(dt, da=5e-6, t=0.5):
    """The curvature in 1/mm of two strips of the thickness t in mm, by eq:xpn-strip."""
    return 3 * da * dt / (4 * t)


assert abs(100**2 * bow(100) / 2 - 3.75) < 1e-9


@figure("m3-10-valley-that-leans", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="The energy of a bond against the distance between two atoms, drawn as a valley. Its left wall is steep and its right wall is gentle. Six level lines go from wall to wall, and the middle of each line is marked. The marks lie on a curve that leans to the right as the energy goes up.")
def valley(c):
    page(c, FULL, 2.75)
    at = plot(c, (1.5, 1.05, 9.2, 6.0), (-0.75, 2.6), (0, 0.85), (), (), "distance between the two atoms", "energy")
    curve(c, at, lambda x: (1 - math.exp(-x)) ** 2, -0.65, 2.5, colour=METAL, width=2.2)

    def mid(v):
        return -0.5 * math.log(1 - v)

    for v in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        r = math.sqrt(v)
        a, b = -math.log(1 + r), -math.log(1 - r)
        assert abs((a + b) / 2 - mid(v)) < 1e-12
        c.segment(at(a, v), at(b, v), color=heat(20 + 250 * v), width=1.6)
        mark(c, *at(mid(v), v), colour=WRONG)
    c.segment(at(0, 0), at(0, 0.72), color=GREY, width=1.0, dash="dashed")
    c.path([at(-0.5 * math.log(1 - 0.68 * k / 30), 0.68 * k / 30) for k in range(31)], color=WRONG, width=1.5)
    words(c, 9.7, 4.55, ["the middle moves", "outwards: the solid", "grows"], pos="right", colour=WRONG)
    words(c, 9.7, 2.5, ["warmer means", "a higher level", "and a wider swing"], pos="right")
    words(c, 1.75, 5.75, "steep", pos="right", colour="mutedtext")
    words(c, 8.55, 5.15, "gentle", colour="mutedtext")
    says(c, 13.35, 0.3, "model")


@figure("m3-10-strong-bonds-grow-less", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The expansion of fourteen metals in millionths for a kelvin against their melting points in kelvins. Lead has 29 at 601, tin 20.5 at 505, magnesium 25.4 and aluminium 23 near 930, silver 19.2, copper 16.7, gold 14.1, nickel 12.6, iron 11.6, platinum 8.9, titanium 8.3, chromium 5.1, molybdenum 5.1 and tungsten 4.5 at 3680. A curve for a growth of 2 percent up to the melting point falls through them.")
def strong(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.2, 1.25, 12.6, 6.3), (0, 4000), (0, 32), (0, 1000, 2000, 3000, 4000), (0, 10, 20, 30), "melting point in kelvins", "expansion in millionths for 1 K")
    curve(c, at, lambda t: 2e4 / t, 640, 3900, colour=GREY, width=1.6)
    words(c, *at(3000, 12.6), r"2 \% of growth up to the melting point", colour="mutedtext")
    for s, a, t in METALS:
        x, y = at(t, a)
        dot(c, x, y, colour=METAL, r=0.09)
        dx, dy, pos = {"Au": (-0.13, -0.12, "left"), "Ti": (-0.13, -0.1, "left"), "Cr": (0, -0.32, "center"), "Al": (-0.14, -0.1, "left"), "Sn": (0, -0.32, "center"), "Fe": (-0.05, -0.32, "center"), "Pb": (-0.14, 0.05, "left"), "W": (0, -0.32, "center"), "Pt": (0.13, -0.17, "right")}.get(s, (0.14, 0.1, "right"))
        words(c, x + dx, y + dy, s, pos=pos, gap=0)
    says(c, 13.35, 0.25, "measured, the line is a rule")


@figure("m3-10-gaps-in-a-bridge", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Three panels. A gap between two parts of a road with teeth that reach into each other. A beam that is fixed at its left end and lies on a roller at its right end. A long pipe with a loop in the form of a U that bends a little when the pipe grows.")
def gaps(c):
    page(c, FULL, 2.05)
    w = 4.42
    for k, t in enumerate(("a gap with teeth", "a roller under one end", "a loop in a pipe")):
        panel(c, 0.08 + k * w, 0.1, 0.08 + k * w + w - 0.1, 5.05)
        words(c, 0.03 + k * w + w / 2, 4.65, t)
    road = tint(METAL, 0.6)
    # the teeth, seen from above
    n, y0, h = 4, 1.2, 0.7
    left, right = [(0.35, y0)], [(4.15, y0)]
    for j in range(n):
        left += [(2.55 if j % 2 else 1.75, y0 + j * h), (2.55 if j % 2 else 1.75, y0 + (j + 1) * h)]
        right += [(2.8 if j % 2 else 2.0, y0 + j * h), (2.8 if j % 2 else 2.0, y0 + (j + 1) * h)]
    c.polygon([*left, (0.35, y0 + n * h)], fill=road, color=METAL, width=1.1)
    c.polygon([*right, (4.15, y0 + n * h)], fill=road, color=METAL, width=1.1)
    words(c, 2.24, 0.6, "seen from above", colour="mutedtext")
    # the beam on a roller
    x = 4.6
    rect(c, x + 0.3, 2.75, x + 3.7, 3.2, colour=METAL, fill=road)
    rect(c, x + 3.7, 2.75, x + 3.98, 3.2, colour=WARM, fill="#ffffff", dash="dashed")
    for a in (x + 0.35, x + 3.05):
        rect(c, a, 1.1, a + 0.75, 2.2, colour=GREY, fill=tint(GREY, 0.75))
    c.polygon([(x + 0.72, 2.75), (x + 0.42, 2.2), (x + 1.02, 2.2)], fill=METAL, color=METAL)
    c.circle((x + 3.42, 2.475), 0.27, fill="#ffffff", color=METAL, width=1.4)
    c.path([(x + 3.3, 3.55), (x + 4.05, 3.55)], arrow="->", color=WARM, width=2.0)
    words(c, x + 0.75, 0.6, "fixed", colour="mutedtext")
    words(c, x + 3.4, 0.6, "rolls", colour="mutedtext")
    # the loop
    x = 9.0
    for off, col, dash, wide in ((0.0, METAL, "solid", 5), (0.22, WARM, "dashed", 1.3)):
        c.path([(x + 0.25, 1.75), (x + 1.35 + off, 1.75), (x + 1.35 + off / 2, 3.75), (x + 2.95 - off / 2, 3.75), (x + 2.95 - off, 1.75), (x + 4.05, 1.75)], color=col, width=wide, dash=dash)
    c.path([(x + 0.35, 1.3), (x + 1.4, 1.3)], arrow="->", color=WARM, width=2.0)
    c.path([(x + 3.95, 1.3), (x + 2.9, 1.3)], arrow="->", color=WARM, width=2.0)
    words(c, x + 2.15, 0.6, "both sides push inwards", colour="mutedtext")


@figure("m3-10-double-strip", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A double strip of 100 millimetres in its true size, held at the left, at three temperatures. At minus 80 degrees its free end lies 3.75 millimetres above the straight line, at 20 degrees it is straight, at 120 degrees the end lies 3.75 millimetres below. The upper strip grows more. A circle shows both strips enlarged.")
def strip(c):
    page(c, FULL, 2.45)
    for y, t in ((4.75, -80), (3.2, 20), (1.75, 120)):
        c.segment((1.55, y), (11.6, y), color=GREY, width=0.8, dash="dashed")
        end = bend(c, 1.5, y, 10.0, -bow(t - 20) * 10, 0.05, (A_STRIP, B_STRIP))
        rect(c, 0.95, y - 0.35, 1.5, y + 0.35, colour=LINE, fill=tint(GREY, 0.5))
        words(c, 0.95, y + 0.6, f"{t} °C".replace("-", "$-$"), pos="right", gap=0)
        move = 10 * (end[1] - y)
        words(c, 13.35, end[1] + (0 if t == 20 else 0.25 if t < 0 else -0.4), "0 mm" if t == 20 else f"{abs(move):.2f} mm {'up' if move > 0 else 'down'}", pos="left", gap=0)
        assert t == 20 or 3.7 < abs(move) < 3.8
    # the lens
    c.circle((6.0, 4.0), 0.62, fill="#ffffff", color=LINE, width=1.1, layer=MARK)
    c.polygon([(5.43, 4.0), (6.57, 4.0), (6.53, 4.25), (5.47, 4.25)], fill=tint(A_STRIP, 0.45), color=A_STRIP, layer=LABEL)
    c.polygon([(5.43, 4.0), (6.57, 4.0), (6.53, 3.75), (5.47, 3.75)], fill=tint(B_STRIP, 0.45), color=B_STRIP, layer=LABEL)
    words(c, 6.8, 4.15, "grows by 17 millionths", pos="right", gap=0, colour=A_STRIP)
    words(c, 6.8, 3.78, "grows by 12 millionths", pos="right", gap=0, colour=B_STRIP)
    words(c, 0.95, 0.5, "the strip is 100 mm long, drawn in its true size", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.5, "computed")


@figure("m3-10-check-which-side-bows", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two pictures of a pair of strips, A above and B below. In picture 1 the ends hang down, and A lies on the outside of the bow. In picture 2 the ends stand up, and B lies on the outside.")
def side(c):
    page(c, FULL, 1.75)
    for x, name, k in ((0.1, "picture 1", -1), (6.8, "picture 2", 1)):
        panel(c, x, 0.55, x + 6.5, 4.35)
        words(c, x + 3.25, 4.0, name)
        cur, y = 0.16, 2.3 - 0.55 * k
        half = 2.5
        pts = []
        for i in range(-20, 21):
            a = cur * half * i / 20
            pts.append((x + 3.25 + math.sin(a) / cur, y + k * (1 - math.cos(a)) / cur, -k * math.sin(a), math.cos(a)))
        for s, col, letter in ((1, A_STRIP, "A"), (-1, B_STRIP, "B")):
            c.path([(p, q) for p, q, _, _ in pts] + [(p + s * 0.24 * u, q + s * 0.24 * v) for p, q, u, v in reversed(pts)], closed=True, color=col, width=1.0, fill=tint(col, 0.45), layer=FILL)
            words(c, x + 3.25, y + s * 0.55, r"\textbf{" + letter + "}", colour=col)
    says(c, 13.35, 0.25, "not to scale")
