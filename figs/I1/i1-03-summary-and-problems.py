"""I1, Chapter 3: the map of the summary and the pages of the problems."""

from _i1_03 import (ACID, BASE, FINE, GOLD, MAPS, PULL, PUSH, dot, frame, height, near, page, tex, tint, trace)

from chb.figlib import FULL, figure


@figure("i1-03-summary-maps", size=(FULL, 3.55), kind="graph",
        alt="The map of oxygen in acid, four times. One: the points water, peroxide and oxygen with their numbers. Two: the "
            "slope from water to oxygen is 1.229 volts. Three: peroxide lies above the straight line, a hill. Four: the "
            "dashed map at pH 14 lies higher on the left.")
def summary_maps(c):
    page(c, FULL, 3.55)
    pts = [(z, h) for z, _, h in MAPS["O", "acid"]]
    near((pts[2][1] - pts[0][1]) / 2, 1.229)
    for i, words in enumerate(("find the numbers", "read the slope", "look for hills", "ask for the pH")):
        x, y = 6.8 * (i % 2), 4.55 * (1 - i // 2)
        f = frame(c, (x + 1.0, y + 0.75, x + 6.2, y + 3.75), (-2.45, 0.45), (-3, 0.9), (-3, -2, -1, 0), (-2, -1, 0), name="", yname="")
        c.circle((x + 1.25, y + 4.15), 0.24, fill=tint(GOLD, 0.3), width=0.8)
        c.label((x + 1.25, y + 4.15), str(i + 1), pos="center", size=FINE)
        c.text((x + 1.65, y + 4.15), words, size=FINE, pos="right", gap=0)
        if i == 1:
            c.path([f(-2, pts[0][1]), f(0, pts[0][1]), f(0, 0)], width=1.0, dash="dashed")
            c.path([f(-2, pts[0][1]), f(0, 0)], color=PULL, width=1.8)
            c.label(f(-0.95, -1.15), r"1.229\,\mathrm{V}", pos="above left", gap=2, size=FINE, color=PULL, halo=True)
            c.label(f(-1, pts[0][1]), r"2\,e^-", pos="above", gap=2, size=FINE)
            for q in (pts[0], pts[2]):
                dot(f, *q)
            continue
        if i == 2:
            c.segment(f(*pts[0]), f(*pts[2]), color="muted", width=1.0)
            c.arrow(f(-1, pts[1][1]), f(-1, pts[0][1] / 2 + 0.03), color=PUSH, width=1.8)
        if i == 3:
            base = [(z, h) for z, _, h in MAPS["O", "base"]]
            trace(f, base, color=BASE, dash="dashed")
            for q in base[:2]:
                dot(f, *q, color=BASE)
            c.label(f(-1.6, -0.12), r"\text{pH 14}", pos="above", gap=1, size=FINE, color=BASE)
            c.label(f(-1.05, -1.6), r"\text{pH 0}", pos="right", gap=1, size=FINE, color=ACID)
        trace(f, pts, color=ACID)
        names = (("H2O", "right"), ("H2O2", "above left"), ("O2", "above")) if i in (0, 2) else (("", ""),) * 3
        for q, (s, pos) in zip(pts, names, strict=True):
            dot(f, *q, tex(s) if s else None, pos or "above", "hill" if i == 2 and q[0] == -1 else "plain")


@figure("i1-03-problem-two-routes", size=(0.85 * FULL, 2.75), kind="graph",
        alt="The map of manganese at pH 0 with four points: manganese at 0 and 0 volts, Mn 2+ at +2 and -2.364, manganese "
            "dioxide at +4 and 0.095, permanganate at +7 and 5.196 volts.")
def two_routes(c):
    page(c, 0.85 * FULL, 2.75)
    f = frame(c, (1.25, 0.95, 10.3, 6.35), (-0.6, 7.7), (-3, 6), range(-2, 7, 2), range(0, 8))
    pts = [(z, height("Mn", "acid", z)) for z in (0, 2, 4, 7)]
    trace(f, pts)
    for (z, h), s, v, pos in zip(pts, ("Mn", "Mn^2+", "MnO2", "MnO4-"), (0, -2.364, 0.095, 5.196), ("above", "right", "above left", "above left"), strict=True):
        near(h, v)
        dot(f, z, h, tex(s) + (rf"\ \ {v:.3f}" if v else r"\ \ 0"), pos)


@figure("i1-03-problem-unknown-map", size=(0.85 * FULL, 2.6), kind="graph",
        alt="A part of the map of a halogen at pH 0, on squared paper with no numbers on the upright axis. The point at -1 lies "
            "two squares under zero, and the point at +1 lies a little less than five and a half squares above it.")
def unknown_map(c):
    page(c, 0.85 * FULL, 2.6)
    low, high = height("I", "acid", -1), height("I", "acid", 1)
    assert round(-low / high, 2) == 0.37
    x0, x1, zero, unit = 1.2, 9.6, 2.55, 2.55              # one volt is 2.55 cm
    side = 0.6
    for i in range(int((x1 - x0) / side) + 1):
        c.segment((x0 + i * side, zero - 3 * side), (x0 + i * side, zero + 6 * side), color="#C5D5E6", width=0.5)
    for j in range(-3, 7):
        c.segment((x0, zero + j * side), (x1, zero + j * side), color="#C5D5E6", width=0.5)
    mid = x0 + 7 * side
    c.arrow((x0, zero), (x1 + 0.45, zero), width=1.0)
    c.arrow((x0, zero - 3 * side), (x0, zero + 6 * side + 0.35), width=1.0)
    c.label((x0, zero), "0", pos="left", gap=4)
    c.label((x0, zero + 6 * side), "h", pos="left", gap=4)
    c.label((x1 + 0.4, zero), "z", pos="below", gap=3)
    step = 5 * side
    pts = [(mid - step, zero + low * unit), (mid, zero), (mid + step, zero + high * unit)]
    c.path(pts, color=PULL, width=1.8)
    for p, s, pos in zip(pts, (r"\mathrm{X^-}", r"\mathrm{X_2}", r"\mathrm{HXO}"), ("below", "above left", "above left"), strict=True):
        c.point(p, r=3.0, color=PULL)
        c.label(p, s, pos=pos, gap=5, halo=True)
    for x, z in ((mid - step, "-1"), (mid + step, "+1")):
        c.segment((x, zero - 0.08), (x, zero + 0.08), width=1.0)
        c.label((x, zero), z, pos="above" if z == "-1" else "below", gap=4, size=FINE)


@figure("i1-03-problem-three-wrong-maps", size=(FULL, 2.75), panels=3, kind="graph",
        alt="Three pages. Iron: Fe 2+ at -0.409 and Fe 3+ at -0.016 volts. Chlorine: chloride at +1.360, chlorine at 0 and "
            "hypochlorous acid at 1.630 volts. Manganese: the map falls to -2.364 at +2 and climbs to 5.196 at +7, with the "
            "sentence: Mn 2+ is lowest, so it is the most stable in every solution.")
def three_wrong_maps(iron, chlorine, manganese):
    for c, name, pts, xr, yr, ticks, xs in (
            (iron, "iron", ((0, "Fe", 0, "above right"), (2, "Fe^2+", -0.409, "below"), (3, "Fe^3+", -0.016, "above")), (-0.4, 3.6), (-0.75, 0.4), (-0.6, -0.4, -0.2, 0, 0.2), range(0, 4)),
            (chlorine, "chlorine", ((-1, "Cl-", 1.360, "above"), (0, "Cl2", 0, "below"), (1, "HClO", 1.630, "above")), (-1.5, 1.6), (-0.8, 2.4), (0, 1, 2), (-1, 0, 1)),
            (manganese, "manganese", ((0, "Mn", 0, "above right"), (2, "Mn^2+", -2.364, "below right"), (4, "MnO2", 0.095, "above left"), (7, "MnO4-", 5.196, "above left")), (-0.8, 7.9), (-4, 6.8), range(-2, 7, 2), (0, 2, 4, 7))):
        c.view(0, 4.35, 0, 7.0)
        c.polygon([(0.05, 0.05), (4.3, 0.05), (4.3, 6.95), (0.05, 6.95)], fill="#FBFBF4", color="muted", width=0.8)
        c.text((2.2, 6.55), name, size=FINE)
        f = frame(c, (0.95, 2.2, 4.05, 6.05), xr, yr, ticks, xs, name="", yname="")
        trace(f, [(z, h) for z, _, h, _ in pts])
        for z, s, h, pos in pts:
            dot(f, z, h, tex(s), pos, gap=3)
    for z, v in ((2, -0.409), (3, -0.016)):
        near(height("Fe", "acid", z) / z, v)
    iron.label((0.3, 1.2), r"\mathrm{Fe^{2+}}\ {-0.409}", pos="right", gap=0, size=FINE)
    iron.label((0.3, 0.6), r"\mathrm{Fe^{3+}}\ {-0.016}", pos="right", gap=0, size=FINE)
    chlorine.label((0.3, 1.2), r"\mathrm{Cl^{-}}\ {+1.360}", pos="right", gap=0, size=FINE)
    chlorine.label((0.3, 0.6), r"\mathrm{HClO}\ {+1.630}", pos="right", gap=0, size=FINE)
    for k, row in enumerate((r"$\mathrm{Mn^{2+}}$ is lowest, so it", "is the most stable in", "every solution.")):
        manganese.text((0.2, 1.3 - 0.46 * k), row, size=FINE, pos="right", gap=0)
