"""M3, Chapter 8: the largest box, the rivals in numbers, the history, the mass, and the problems about size."""

import math

from _m3 import CERAMIC, GREY, LINE, PULL, curve, dot, mark, page, panel, plot, rect, says, words
from _m3_08 import COBALT, DOWN, FERRITE, IRON, MU0, NEO, RIVALS, UP, limit, moment

from chb.figlib import BACK, FILL, FULL, MARK, figure, tint

ND = r"Nd\textsubscript{2}Fe\textsubscript{14}B"
SM = r"SmCo\textsubscript{5}"
RED = "#B91C1C"
NAMES = {"iron": ("iron", IRON), "ferrite": ("ferrite", FERRITE), "SmCo5": (SM, COBALT), "Nd2Fe14B": (ND, NEO)}
# year, energy product in MGOe, coercivity in Oe, family (constantinides2012, after Parker)
HISTORY = ((1931, 1.1, 230, "steel"), (1931, 1.4, 490, "alnico"), (1936, 7.5, 4300, "other"), (1938, 5.5, 640, "alnico"), (1948, 6.5, 680, "alnico"), (1952, 1.0, 1800, "ferrite"),
           (1954, 3.6, 2200, "ferrite"), (1956, 9.2, 1500, "alnico"), (1966, 16, 20000, "SmCo"), (1970, 19, 25000, "SmCo"), (1976, 32, 25000, "SmCo"), (1984, 35, 11000, "NdFeB"),
           (2010, 52, 11000, "NdFeB"))
MGOE = 100 / (4 * math.pi)                               # kJ/m3


@figure("m3-08-best-box-under-a-line", size=(FULL, 2.9), kind="graph",
        alt="A straight line falls from 1.2 tesla at zero field to zero at 955 kiloampere for each metre. Three boxes stand under it. The tall narrow one has 190 kilojoule for each cubic metre, "
            "the one in the middle 286 and the low wide one 156.")
def box(c):
    page(c, FULL, 2.9)
    end = 1.2 / MU0 / 1e3

    def b(h):
        return 1.2 - MU0 * h * 1e3
    at = plot(c, (1.5, 1.35, 11.6, 6.1), (0, 1050), (0, 1.35), (0, 200, 400, 600, 800, 1000), (0, 0.4, 0.8, 1.2), "field against the magnet, $H$ in kA/m", "flux density $B$ in tesla")
    for h, want, col, share, dash in ((end / 2, 286, NEO, 0.72, "solid"), (200, 190, UP, 0.88, "dashed"), (800, 156, CERAMIC, 0.88, "dashed")):
        assert round(b(h) * h) == want
        p, q = at(0, 0), at(h, b(h))
        rect(c, *p, *q, colour=col, width=1.8, fill=tint(col, share) if dash == "solid" else None, dash=dash, layer=FILL if dash == "solid" else MARK)
        mark(c, *q, colour=col)
    c.segment(at(0, 1.2), at(end, 0), color=LINE, width=2.4)
    for h, v, t, col in ((205, 0.985, "190", UP), (485, 0.665, "286 kJ/m³", NEO), (800, 0.25, "156", CERAMIC)):
        words(c, *at(h + 10, v), rf"\textbf{{{t}}}", pos="right", colour=col)
    says(c, 13.35, 0.4, "computed")


@figure("m3-08-rivals-in-numbers", size=(FULL, 3.2), kind="graph",
        alt="A graph with the saturation from 0 to 2.4 tesla to the right and the coercivity in powers of ten from 0.1 to 10000 kiloampere for each metre upward. Samarium cobalt, neodymium iron "
            "boron and the ferrite lie at or above the curve of the coercivity that the full box needs. Iron lies thousands of times below it.")
def rivals(c):
    page(c, FULL, 3.2)
    x0, y0, x1, y1 = 1.9, 1.35, 11.8, 6.9

    def at(b, h):
        return x0 + (x1 - x0) * b / 2.5, y0 + (y1 - y0) * (math.log10(h) + 1) / 5

    def need(b):
        return b / 2 / MU0 / 1e3
    for p, w in zip(range(-1, 5), ("0.1", "1", "10", "100", "1000", r"10\,000")):
        c.segment(at(0, 10**p), at(2.5, 10**p), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.1, at(0, 10**p)[1], w, pos="left", gap=1.5)
    for b in (0, 0.5, 1, 1.5, 2, 2.5):
        c.segment((at(b, 1)[0], y0 - 0.08), (at(b, 1)[0], y0), width=0.8)
        words(c, at(b, 1)[0], y0 - 0.32, f"{b:g}")
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.2)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, 0.5, r"saturation $\mu_0M_\mathrm{s}$ in tesla", colour="mutedtext")
    words(c, x0 - 0.25, 7.45, r"coercivity $H_\mathrm{c}$ in kA/m", pos="right", colour="mutedtext")
    pts = [at(0.02 * i, need(0.02 * i)) for i in range(1, 126)]
    c.path(pts + [at(2.5, 1e4), at(0.02, 1e4)], closed=True, color=None, width=0, fill=tint("#0F766E", 0.9), layer=BACK)
    c.path(pts, color="#0F766E", width=2.2)
    words(c, *at(1.95, 3500), "the full box is reached", colour="#0F766E")
    words(c, *at(1.0, 25), "it breaks down before", colour="mutedtext")
    for k, (dx, dy, pos) in {"iron": (-0.15, 0.3, "left"), "ferrite": (0.18, -0.05, "right"), "SmCo5": (-0.15, 0.1, "left"), "Nd2Fe14B": (0.18, 0.05, "right")}.items():
        b, h = RIVALS[k]
        dot(c, *at(b, h), colour=NAMES[k][1], r=0.13)
        words(c, at(b, h)[0] + dx, at(b, h)[1] + dy, rf"\textbf{{{NAMES[k][0]}}}", pos=pos, colour=NAMES[k][1])
    b, h = RIVALS["iron"]
    c.path([(at(b, h)[0], at(b, h)[1] + 0.2), (at(b, h)[0], at(b, need(b))[1] - 0.08)], arrow="->", color=RED, width=1.6)
    words(c, at(b, 1)[0] - 0.12, at(b, 8)[1], f"{need(b) / h:.0f} times".replace("5347", "5000"), pos="left", colour=RED)
    assert 5200 < need(b) / h < 5500
    says(c, 13.35, 0.5, "measured")


@figure("m3-08-equal-energy-blocks", size=(FULL, 3.0), kind="drawing",
        alt="Four blocks with the same cross section. The one of neodymium iron boron is 0.5 centimetres high, the one of samarium cobalt 0.96, the one of ferrite 5 centimetres, and the one of iron "
            "goes out of the picture: it would be more than 3 metres high.")
def blocks(c):
    page(c, FULL, 3.0)
    base, y0, w = 0.5 * 290, 1.35, 1.7
    c.segment((0.6, y0), (12.8, y0), color=GREY, width=0.9, layer=BACK)
    for x, k, v in ((1.2, "Nd2Fe14B", 290), (4.2, "SmCo5", 151), (7.2, "ferrite", 29), (10.4, "iron", 0.4)):
        name, col = NAMES[k]
        h = base / v
        top = min(y0 + h, 7.45)
        rect(c, x, y0, x + w, top, colour=col, width=1.4, fill=tint(col, 0.7))
        if h > 6:
            rect(c, x - 0.1, 6.75, x + w + 0.1, 7.0, colour="#FFFFFF", width=0, fill="#FFFFFF", layer=MARK)
            for q in (6.75, 7.0):
                c.path([(x - 0.15 + 0.2 * i, q + (0.08 if i % 2 else -0.08)) for i in range(11)], color=col, width=1.2, layer=MARK)
            assert 3.6 < h / 100 < 3.65
            words(c, x + w / 2, 4.2, ["more than", "3 m high"])
        else:
            words(c, x + w + 0.12, y0 + min(h / 2, 2.4), f"{h:.1f} cm", pos="right")
            moment(c, x + w / 2, y0 + h / 2, 90, 0.6 * min(h, 2.2), col)
        words(c, x + w / 2, 0.98, rf"\textbf{{{name}}}")
        words(c, x + w / 2, 0.55, ("below 0.4" if k == "iron" else f"{v}") + " kJ/m³", colour="mutedtext")
    says(c, 13.35, 0.18, "computed")


@figure("m3-08-magnets-by-year", size=(FULL, 3.1), kind="graph",
        alt="Points for new magnets from 1931 to 2010. Alnico rises from 11 to 73 kilojoule for each cubic metre, the ferrites stay below 30, samarium cobalt reaches 255 in 1976, and neodymium iron "
            "boron 279 in 1984 and 414 in 2010. A stepped line joins the records.")
def years(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.6, 1.3, 12.0, 6.7), (1925, 2015), (0, 450), (1930, 1950, 1970, 1990, 2010), (0, 100, 200, 300, 400), "year", "energy product in kJ/m³", grid=True)
    best, line = 0, []
    for y, e, _, fam in sorted(HISTORY, key=lambda r: (r[0], r[1])):
        v = e * MGOE
        if v > best:
            line += [at(y, best), at(y, v)] if best else [at(y, v)]
            best = v
    line.append(at(2014, best))
    c.path(line, color=GREY, width=1.4, dash="dashed")
    cols = {"steel": LINE, "alnico": "#B45309", "other": GREY, "ferrite": FERRITE, "SmCo": COBALT, "NdFeB": NEO}
    for y, e, _, fam in HISTORY:
        dot(c, *at(y, e * MGOE), colour=cols[fam], r=0.12)
    for y, v, w, col in ((1945, 105, "alnico", "#B45309"), (1961, 25, "ferrites", FERRITE), (1959, 190, "samarium and cobalt", COBALT), (1995, 350, ND, NEO)):
        words(c, *at(y, v), w, colour=col)
    says(c, 13.35, 0.4, "measured by others")


@figure("m3-08-mass-shares", size=(FULL, 2.3), kind="graph",
        alt="One hundred small squares. Seventy-two of them are iron, twenty-seven neodymium and one is boron.")
def mass(c):
    page(c, FULL, 2.3)
    m = {"iron": 14 * 55.845, "neodymium": 2 * 144.242, "boron": 10.81}
    total = sum(m.values())
    n = {k: round(100 * v / total) for k, v in m.items()}
    assert n == {"iron": 72, "neodymium": 27, "boron": 1}
    order = ["neodymium"] * 27 + ["boron"] + ["iron"] * 72
    col = {"iron": IRON, "neodymium": NEO, "boron": "#B45309"}
    s = 0.46
    for i, k in enumerate(order):
        x, y = 0.6 + s * (i % 20), 5.0 - s - s * (i // 20) * 1.0
        rect(c, x + 0.03, y + 0.03, x + s - 0.03, y + s - 0.03, colour=col[k], width=0.7, fill=tint(col[k], 0.55 if k == "iron" else 0.25))
    for y, k in ((4.4, "neodymium"), (3.6, "boron"), (2.8, "iron")):
        rect(c, 10.3, y - 0.2, 10.7, y + 0.2, colour=col[k], width=0.7, fill=tint(col[k], 0.55 if k == "iron" else 0.25))
        words(c, 10.85, y, f"{k}, {n[k]} g", pos="right")
    # the formula as atoms, for comparison
    words(c, 0.6, 2.05, "the same solid, counted in atoms:", pos="right", gap=0)
    for i, k in enumerate(["neodymium"] * 2 + ["boron"] + ["iron"] * 14):
        c.circle((0.82 + s * i, 1.45), 0.18, fill=tint(col[k], 0.55 if k == "iron" else 0.25), color=col[k], width=0.8)
    says(c, 13.35, 0.4, "computed")


@figure("m3-08-check-size-of-a-magnet", size=(FULL, 1.95), kind="drawing",
        alt="Left a block of a magnet with 280 kilojoule for each cubic metre, 1 centimetre long. Right a block of another magnet with 35 kilojoule for each cubic metre and the same cross "
            "section. Its length is not given: its end is open and has a question mark.")
def size(c):
    page(c, FULL, 1.95)
    y, h = 1.5, 1.6
    rect(c, 0.9, y, 1.9, y + h, colour=NEO, width=1.6, fill=tint(NEO, 0.7))
    c.path([(0.9, y - 0.25), (1.9, y - 0.25)], arrow="<->", color=GREY, width=1.0)
    words(c, 1.4, y - 0.6, "1 cm")
    words(c, 1.4, y + h + 0.4, "280 kJ/m³")
    x = 4.2
    c.path([(x + 5.2, y), (x, y), (x, y + h), (x + 5.2, y + h)], color=FERRITE, width=1.6)
    rect(c, x, y, x + 5.2, y + h, colour=None, width=0, fill=tint(FERRITE, 0.75), layer=BACK)
    c.path([(x + 5.2 + (0.12 if i % 2 else -0.05), y + h * i / 8) for i in range(9)], color=FERRITE, width=1.2)
    words(c, x + 5.7, y + h / 2, r"\textbf{?}")
    words(c, x + 2.6, y + h + 0.4, "35 kJ/m³")
    words(c, x + 2.6, y - 0.4, "how long?")
    says(c, 13.35, 0.3, "invented, the same cross section")


@figure("m3-08-answer-one-block-only", size=(FULL, 2.8), kind="graph",
        alt="Two curves against the radius of a ball from 0 to 200 nanometres. The cost of a wall grows with the square of the radius, and the saving with the cube. They cross at 109 nanometres.")
def ball(c):
    page(c, FULL, 2.8)
    g, j2 = 0.025, 1.61**2 / MU0
    cross = 9 * g / j2 * 1e9
    assert abs(cross - 109) < 0.5
    at = plot(c, (1.6, 1.35, 9.8, 6.0), (0, 200), (0, 6), (0, 50, 100, 150, 200), (0, 2, 4, 6), "radius of the ball in nm", r"energy in $10^{-15}$ J", grid=True)
    curve(c, at, lambda r: g * math.pi * (r * 1e-9)**2 * 1e15, 0, 200, colour=RED, width=2.4)
    curve(c, at, lambda r: math.pi / 9 * j2 * (r * 1e-9)**3 * 1e15, 0, 200, colour=UP, width=2.4, dash="dashed")
    y = g * math.pi * (cross * 1e-9)**2 * 1e15
    mark(c, *at(cross, y))
    c.segment(at(cross, 0), at(cross, y), color=GREY, width=1.0, dash="dashed")
    words(c, *at(cross + 4, 0.35), "109 nm", pos="right")
    words(c, *at(203, 3.15), "cost of a wall", pos="right", colour=RED)
    words(c, *at(203, 5.75), "saved field energy", pos="right", colour=UP)
    words(c, *at(45, 3.6), ["one block", "costs less"])
    words(c, *at(152, 5.35), ["a wall", "pays"])
    says(c, 13.35, 0.4, "computed")
