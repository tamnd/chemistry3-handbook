"""E2, Chapter 2: the graphs. The two ladders, the soil lines, the half-lives, the small world and the map of the largest box."""

from _e2_02 import (
    AIR,
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FORMULA,
    FULL,
    GREY,
    HENRY,
    INK,
    KAW_DDT,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    figure,
    kaw,
    koc,
    kow,
    math,
    np,
    page,
    rows,
    small_world,
    store,
    ten,
    tint,
    words,
)

GONE = ("helium", "sulfur hexafluoride", "nitrogen", "carbon monoxide")          # not on the ladder: it would be too crowded
SHORT = {"dimethyl sulfide": "dimethyl sulfide", "hexachlorobenzene": "hexachlorobenzene"}
SMALL = {"oxygen": "O$_2$", "methane": "CH$_4$", "nitrogen monoxide": "NO", "ozone": "O$_3$", "dinitrogen monoxide": "N$_2$O", "carbon dioxide": "CO$_2$",
         "hydrogen sulfide": "H$_2$S", "mercury": "Hg", "sulfur dioxide": "SO$_2$", "ammonia": "NH$_3$", "hydrogen peroxide": "H$_2$O$_2$",
         "nitric acid": "HNO$_3$"}


@figure("e2-02-kaw-ladder", size=(FULL, 3.6), kind="graph",
        alt="A scale of powers of ten from 10 to the minus 7 to 100, for the ratio of air and water. 22 substances stand on it. At the left nitric acid and hydrogen peroxide, then ethanoic acid, phenol, ethanol, DDT, ammonia and propanone. In the middle naphthalene and sulfur dioxide. At the right benzene, mercury, carbon dioxide, methane and oxygen.")
def ladder(c):
    page(c, FULL, 3.6)
    s = Ladder(c, 0.6, 12.9, 1.25, -7, 2)
    s.axis(1, "concentration in the air divided by the one in the water, at 25 °C", 8.3)
    names = sorted((n for n in HENRY if n not in GONE), key=kaw)
    assert len(names) == 22
    # from right to left: a name stands higher than every line that would cross it. Five names stand left of their line.
    left = {"ethanoic acid": 2, "ethanol": 1, "DDT": 2, "ammonia": 3, "propanone": 4}
    done = []
    for n in reversed(names):
        x = s.x(kaw(n))
        said = SMALL.get(n, n)
        plain = FORMULA[n] if n in SMALL else n
        end = x + 0.15 * len(plain) + 0.3
        k = 1 + max((q for u, q in done if u < end), default=-1)
        k = left.get(n, k)
        done.append((x, k))
        y = 1.75 + 0.5 * k
        ink = STUFF if n in ("DDT", "benzene") else INK
        c.segment((x, 1.25), (x, y), color=tint(ink, 0.45), width=0.7, layer=BACK)
        c.point((x, y), color=COMPUTED, r=2.2)
        words(c, x + (-0.14 if n in left else 0.14), y, said, ink, pos="left" if n in left else "right", size=FINE)
    words(c, 0.6, 8.75, "stays in the water, rain takes it", WATER, pos="right")
    words(c, 12.9, 8.75, "leaves the water", AIR, pos="left")


@figure("e2-02-kow-ladder", size=(FULL, 2.2), kind="graph",
        alt="A scale of powers of ten from 0.1 to 10 to the 7. Propanone stands at 0.58, phenol at 29, benzene at 135, naphthalene at 2000, tetrachloroethene at 2500, hexachlorobenzene at 540,000 and DDT at 8 million.")
def fat(c):
    page(c, FULL, 2.2)
    s = Ladder(c, 0.7, 12.7, 1.25, -1, 7)
    s.axis(1, "concentration in octanol divided by the one in water", 4.6)
    for n, y, pos in (("propanone", 2.0, "right"), ("phenol", 2.7, "right"), ("benzene", 2.0, "right"), ("naphthalene", 2.7, "right"), ("tetrachloroethene", 2.0, "right"),
                      ("hexachlorobenzene", 3.4, "left"), ("DDT", 3.4, "left")):
        x = s.x(kow(n))
        c.segment((x, 1.25), (x, y), color=tint(INK, 0.5), width=0.7, layer=BACK)
        c.point((x, y), color=INK, r=2.4)
        words(c, x + (0.15 if pos == "right" else -0.15), y, n, STUFF if n == "DDT" else INK, pos=pos, size=FINE)
    words(c, 0.7, 5.1, "more in the water", WATER, pos="right")
    words(c, 12.7, 5.1, "more in the fat", "#92600A", pos="left")


@figure("e2-02-more-carbon-holds-more", size=(FULL, 2.9), kind="graph",
        alt="Kd against the share of organic carbon, both in powers of ten. Two straight lines that rise side by side. The line of DDT goes from 151 at 0.1 percent to 45,000 at 30 percent, the line of benzene from 0.07 to 21. Marks show a sand, a field and a peat.")
def carbon(c):
    page(c, FULL, 2.9)
    p = Plot(c, (2.0, 1.25, 12.0, 6.55), (-1, 1.6), (-2.7, 5.2))
    p.axes([-1, 0, 1], range(-1, 6), "organic carbon in the dry soil, in percent", "litres of water that one kilogram of soil equals",
           fx=lambda v: {-1: "0.1", 0: "1", 1: "10"}[round(v)], fy=lambda v: ten(round(v)))
    for v, said in ((math.log10(0.1), "a sand"), (math.log10(2), "a field"), (math.log10(30), "a peat")):
        p.upright(v, color=tint(GREY, 0.3), width=0.8)
        p.text(v + 0.03, -2.4, said, pos="right", size=FINE)
    for n, ink in (("DDT", STUFF), ("benzene", COMPUTED)):
        k = math.log10(koc(n) / 100)
        p.points([-1, 1.6], [k - 1, k + 1.6], ink, 1.8)
        for v in (0.1, 2, 30):
            y = koc(n) * v / 100
            p.dots([math.log10(v)], [math.log10(y)], r=2.4, color=ink)
            said = f"{y:,.0f}" if y > 1000 else f"{y:.0f}" if y > 10 else f"{y:.2g}"
            said = {"3,027": "3000", "45,407": "45,000"}.get(said, said)
            p.text(math.log10(v) + 0.04, math.log10(y) - 0.42, said, ink, pos="right", size=FINE)
    p.text(0.75, 4.75, "DDT", STUFF)
    p.text(0.75, 1.55, "benzene", COMPUTED)


@figure("e2-02-range-of-a-half-life", size=(FULL, 2.6), kind="graph",
        alt="A scale of time in powers of ten from one day to 100,000 days, with signs for a month, a year and ten years. Bars: warm soils from 22 to 365 days. An acid soil in Brazil, longer than 672 days. Soils of the temperate zone, 837 to 6087 days. OH in the air, 1.5 days. Light in water, longer than 150 years.")
def span(c):
    page(c, FULL, 2.6)
    s = Ladder(c, 4.6, 12.9, 1.25, 0, 5)
    s.axis(1, "half-life in days", 5.9, plain=True)
    data = rows("E2/ddt-numbers/extract/how-long.csv")
    said = ("soils of warm countries", "a strongly acid soil, Brazil", "soils of the temperate zone", "light, in water", "OH, in the air")
    for k, i in enumerate((4, 0, 1, 2, 3)):
        r = data[i]
        y = 5.45 - 0.9 * k
        guess = i >= 3
        ink = GREY if guess else INK
        words(c, 4.35, y, said[i], pos="left", size=FINE)
        lo = s.x(float(r["low_days"]))
        if r["high_days"] and r["high_days"] != r["low_days"]:
            hi = s.x(float(r["high_days"]))
            c.polygon([(lo, y - 0.17), (hi, y - 0.17), (hi, y + 0.17), (lo, y + 0.17)], fill=tint(INK, 0.45), color=ink, width=1.1, layer=FILL)
        elif r["high_days"]:
            c.point((lo, y), color=ink, r=2.8, hollow=True)
        else:
            c.arrow((lo, y), (min(lo + 1.1, 12.95), y), color=ink, width=1.6)
            c.segment((lo, y - 0.17), (lo, y + 0.17), color=ink, width=1.6)
    for d, t in ((30, "a month"), (365, "a year"), (3650, "ten years")):
        c.segment((s.x(d), 1.25), (s.x(d), 5.95), color=STUFF, width=0.7, dash="dashed")
        words(c, s.x(d), 6.2, t, STUFF, size=FINE)


@figure("e2-02-ten-half-lives", size=(FULL, 3.0), kind="graph",
        alt="What is left in percent, in powers of ten, against the time from 0 to 10 years. Four straight lines fall from 100 percent. For 22 days the line reaches one part in a million after 1.2 years. For 365 days 0.1 percent is left after ten years, for 837 days 5 percent, and for 6087 days 66 percent.")
def ten_lives(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.9, 1.25, 10.7, 6.8), (0, 10), (-4, 2))
    names = {2: "100", 1: "10", 0: "1", -1: "0.1", -2: "0.01", -3: "0.001", -4: "0.0001"}
    p.axes(range(0, 11, 2), range(-4, 3), "time in years", "percent left", fy=lambda v: names[round(v)])
    for y in range(-4, 2):
        p.level(y, color=tint(GREY, 0.75), width=0.5, dash="solid")
    for days, ink, where in ((22, STUFF, "warm, fastest"), (365, "#B45309", "warm, slowest"), (837, COMPUTED, "temperate, fastest"), (6087, WATER, "temperate, slowest")):
        end = min(10, 6 * days / 365 / math.log10(2))
        p.points([0, end], [2, 2 - end * 365 / days * math.log10(2)], ink, 1.8)
        y = max(-4, 2 - 3650 / days * math.log10(2))
        if days > 22:
            left = 10**y
            p.text(10.12, y + 0.22, f"{days} days", ink, pos="right", size=FINE)
            p.text(10.12, y - 0.24, f"{left:.0f} percent left" if left > 1 else f"{left:.1f} percent left", pos="right", size=FINE)
    p.text(1.35, -3.6, "22 days", STUFF, pos="right", size=FINE)


@figure("e2-02-check-last", size=(FULL, 2.5), kind="graph",
        alt="Percent left against the time from 0 to 60 days. Curve A falls to 50 at 10 days and to 25 at 20 days. Curve B falls to 50 at 30 days and to 25 at 60 days.")
def last(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.6, 1.2, 11.9, 5.6), (0, 60), (0, 105))
    p.axes(range(0, 61, 10), (0, 25, 50, 75, 100), "time in days", "percent left")
    for y in (25, 50, 75, 100):
        p.level(y, color=tint(GREY, 0.7), width=0.5, dash="solid")
    for x in range(10, 61, 10):
        p.upright(x, 0, 100, color=tint(GREY, 0.7), width=0.5, dash="solid")
    for t, ink, dash, name, a in ((10, STUFF, "solid", "A", 13), (30, COMPUTED, "densely dashed", "B", 22)):
        p.curve(lambda x, t=t: 100 * 0.5 ** (x / t), color=ink, width=1.8, dash=dash)
        p.text(a + 1.2, 100 * 0.5 ** (a / t) + 7, rf"\textbf{{{name}}}", ink, pos="right")


@figure("e2-02-small-world", size=(FULL, 2.8), kind="drawing",
        alt="Twice the same small world: a box of air above a box of water and a box of soil. For DDT 0.16 percent are in the air, 3.3 percent in the water and 96.5 percent in the soil. For benzene 96.9 percent are in the air, 3.0 percent in the water and 0.04 percent in the soil.")
def world(c):
    page(c, FULL, 2.8)
    for x0, name, k, d in ((0.3, "DDT", KAW_DDT, 0.02 * koc("DDT")), (6.95, "benzene", kaw("benzene"), 0.02 * koc("benzene"))):
        a, w, s = 100 * small_world(k, d)
        words(c, x0 + 3.1, 6.7, rf"\textbf{{{name}}}", STUFF)
        frames = (("air", "air", x0, 3.55, x0 + 6.2, 6.3, a), ("water", "water", x0, 0.4, x0 + 3.95, 3.4, w), ("soil", "soil", x0 + 4.1, 0.4, x0 + 6.2, 3.4, s))
        for what, said, u0, v0, u1, v1, share in frames:
            store(c, u0, v0, u1, v1, what, said, level=max(share / 100 * 0.72, 0.012 if share > 0.01 else 0))
            digits = f"{share:.1f}" if share > 1 else f"{share:.2f}"
            words(c, (u0 + u1) / 2, (v0 + v1) / 2 + (0.1 if what == "air" else 0.0), rf"\textbf{{{digits} \%}}", INK)


@figure("e2-02-where-does-it-end", size=(FULL, 3.6), kind="graph",
        alt="A map with the ratio of air and water from 10 to the minus 8 to 100 along the bottom and K-oc from 1 to 10 million going up. Three regions: air at the right, water at the lower left, soil at the upper left. Benzene and tetrachloroethene lie in the region of the air, propanone and phenol in that of the water, and DDT in that of the soil.")
def where(c):
    page(c, FULL, 3.6)
    p = Plot(c, (1.9, 1.25, 12.6, 8.35), (-8, 2), (0, 7))
    p.axes(range(-8, 3), range(8), r"$K_\mathrm{aw}$, air over water", r"$K_\mathrm{oc}$ in L/kg, how well the organic carbon of a soil holds it", fx=lambda v: ten(round(v)), fy=lambda v: ten(round(v)))
    corner_x = math.log10(7e6 / 1e9)                                                 # air = water
    corner_y = math.log10(7e6 / (0.02 * 1e-3 * 6.75e7))                              # soil = water
    top = lambda x: x + math.log10(1e9 / (0.02 * 1e-3 * 6.75e7))                     # soil = air
    end = 7 - math.log10(1e9 / (0.02 * 1e-3 * 6.75e7))
    at = p.at
    c.polygon([at(-8, 0), at(corner_x, 0), at(corner_x, corner_y), at(-8, corner_y)], fill=tint(WATER, 0.82), color=None, layer=BACK)
    c.polygon([at(-8, corner_y), at(corner_x, corner_y), at(end, 7), at(-8, 7)], fill=tint(SOIL, 0.8), color=None, layer=BACK)
    c.polygon([at(corner_x, 0), at(2, 0), at(2, 7), at(end, 7), at(corner_x, corner_y)], fill=tint(AIR, 0.82), color=None, layer=BACK)
    p.points([corner_x, corner_x], [0, corner_y], INK, 1.2)
    p.points([-8, corner_x], [corner_y, corner_y], INK, 1.2)
    p.points([corner_x, end], [corner_y, top(end)], INK, 1.2)
    p.text(-6.7, 5.9, "most is in the soil", SOIL)
    p.text(-6.7, 0.5, "most is in the water", WATER)
    p.text(0.55, 0.5, "most is in the air", AIR)
    for n, pos in (("DDT", "right"), ("benzene", "right"), ("tetrachloroethene", "above"), ("propanone", "left"), ("phenol", "right")):
        k = KAW_DDT if n == "DDT" else kaw(n)
        o = koc(n)
        largest = int(np.argmax(small_world(k, 0.02 * o)))
        assert largest == {"DDT": 2, "benzene": 0, "tetrachloroethene": 0, "propanone": 1, "phenol": 1}[n]
        p.dots([math.log10(k)], [math.log10(o)], r=3.0, color=STUFF)
        dx, dy = {"right": (0.15, 0.02), "left": (-0.15, 0.02), "above": (0, 0.35)}[pos]
        p.text(math.log10(k) + dx, math.log10(o) + dy, n, pos="center" if pos == "above" else pos, size=FINE)
