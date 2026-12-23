"""I1, Chapter 3, Section 3: the map of Frost, its slopes, its hills and its valleys."""

from _i1_03 import (DOWN, FINE, GOLD, MAPS, MARK, PULL, PUSH, WRONG, dot, frame, height, near, page, slope, tex, tint,
                    trace)

from chb.figlib import FULL, figure

NARROW = 0.95 * FULL


@figure("i1-03-height-is-energy", size=(NARROW, 2.75), kind="graph",
        alt="A map with four points of chlorine in acid: chloride at -1 and -1.360 volts, chlorine at 0 and 0, hypochlorous "
            "acid at +1 and 1.630, chlorous acid at +3 and 4.976. Steps beside the line show the run, 1 or 2 electrons, and "
            "the rise, 1.360, 1.630 and 2 times 1.673 volts.")
def height_is_energy(c):
    page(c, NARROW, 2.75)
    f = frame(c, (1.4, 0.95, 11.6, 6.3), (-2.1, 3.4), (-2.6, 6), range(-2, 7, 2), range(-1, 4))
    pts = [(z, h) for z, _, h in MAPS["Cl", "acid"] if z <= 3]
    for (a, ha), (b, hb), words in zip(pts, pts[1:], (r"1 \times 1.360", r"1 \times 1.630", r"2 \times 1.673"), strict=False):
        c.path([f(a, ha), f(b, ha), f(b, hb)], color=DOWN, width=1.0, dash="dashed")
        c.label(f(b, ha + (0.2 if a < 0 else 0.5) * (hb - ha)), words, pos="right", gap=4, size=FINE, color=DOWN)
        c.label(f((a + b) / 2, ha), rf"{b - a}\,e^-", pos="below", gap=3, size=FINE)
    assert abs(2 * 1.673 + 1.630 - height("Cl", "acid", 3)) < 1e-3
    trace(f, pts)
    for z, s, v, pos in ((-1, "Cl-", "-1.360", "left"), (0, "Cl2", "0", "above left"), (1, "HClO", "1.630", "above left"), (3, "HClO2", "4.976", "above left")):
        near(height("Cl", "acid", z), float(v))
        dot(f, z, height("Cl", "acid", z), tex(s) + rf"\ \ {v}", pos)


@figure("i1-03-frost-chlorine-acid", size=(FULL, 3.35), kind="graph",
        alt="The Frost map of chlorine at pH 0. From chloride at -1 and -1.360 volts the line climbs over chlorine at 0, "
            "hypochlorous acid at +1 and 1.630, chlorous acid at +3 and 4.976, chlorate at +5 and 7.291 to perchlorate at +7 "
            "and 9.742. Beside the pieces stand their slopes, 1.360, 1.630, 1.673, 1.157 and 1.226 volts.")
def frost_chlorine_acid(c):
    page(c, FULL, 3.35)
    f = frame(c, (1.2, 0.95, 12.4, 7.8), (-1.6, 7.4), (-3, 10.6), range(-2, 11, 2), range(-1, 8))
    pts = MAPS["Cl", "acid"]
    trace(f, [(z, h) for z, _, h in pts])
    prints = (-1.360, 0, 1.630, 4.976, 7.291, 9.742)
    for (z, s, h), v, pos in zip(pts, prints, ("below right", "above left", "above left", "above left", "above left", "above left"), strict=True):
        dot(f, z, h, tex(s) + r"\ \ " + (near(h, v) if v else "0"), pos)
    for (a, _, ha), (b, _, hb), v in zip(pts, pts[1:], (1.360, 1.630, 1.673, 1.157, 1.226), strict=False):
        near((hb - ha) / (b - a), v)
        c.label(f((a + b) / 2, (ha + hb) / 2), f"{v:.3f}", pos="below right", gap=6, size=FINE, color=PULL)


@figure("i1-03-slope-is-potential", size=(NARROW, 2.3), panels=2, kind="graph",
        alt="Two pieces of the map of nitrogen in acid, on the same scale. Left, from nitrogen at 0 to dinitrogen oxide at +1: "
            "one electron, a rise of 1.769, slope 1.769 volts. Right, from nitrous acid at +3 to nitrate at +5: two electrons, a "
            "rise of 1.855, slope 0.928 volts.")
def slope_is_potential(left, right):
    for c, (a, b), names, run, rise, v, xr, yr, side in (
            (left, (0, 1), ("N2", "N2O"), 1, "1.769", 1.769, (-0.35, 2.35), (-0.4, 2.8), "steep"),
            (right, (3, 5), ("HNO2", "NO3-"), 2, "1.855", 0.928, (2.2, 5.35), (4.0, 7.2), "flat")):
        c.view(0, 6.4, 0, 5.84)
        f = frame(c, (0.95, 0.95, 5.35, 5.2), xr, yr, [t for t in range(0, 8) if yr[0] < t < yr[1]], [z for z in range(0, 6) if xr[0] < z < xr[1]])
        ha, hb = height("N", "acid", a), height("N", "acid", b)
        near(slope("N", "acid", b, a), v)
        assert abs(hb - ha - float(rise)) < 1e-3
        c.polygon([f(a, ha), f(b, ha), f(b, hb)], fill=tint(GOLD, 0.7), color="none", width=0)
        c.path([f(a, ha), f(b, ha), f(b, hb)], width=0.9, dash="dashed")
        trace(f, [(a, ha), (b, hb)], width=2.2)
        dot(f, a, ha, tex(names[0]), "above left")
        dot(f, b, hb, tex(names[1]), "above")
        c.label(f((a + b) / 2, ha), rf"{run}\,e^-", pos="below", gap=3, size=FINE)
        c.label(f(b, (ha + hb) / 2), rise, pos="right" if run == 1 else "left", gap=4, size=FINE)
        c.caption = (r"steep: $1.769/1 = 1.769\ \mathrm{V}$" if run == 1 else r"flat: $1.855/2 = 0.928\ \mathrm{V}$")


@figure("i1-03-oxygen-map", size=(FULL, 2.55), panels=2, kind="graph",
        alt="Two maps of oxygen. In acid water stands at -2 and -2.458 volts, hydrogen peroxide at -1 and -0.695, oxygen at 0. "
            "The peroxide lies 0.534 volts above the straight line from water to oxygen. In base hydroxide stands at -0.802 and "
            "the ion HO2- at +0.065, which is 0.466 volts above the line.")
def oxygen_map(acid, base):
    for c, medium, names, prints, gap in ((acid, "acid", ("H2O", "H2O2", "O2"), (-2.458, -0.695, 0), 0.534),
                                          (base, "base", ("OH-", "HO2-", "O2"), (-0.802, 0.065, 0), 0.466)):
        c.view(0, 6.6, 0, 6.4)
        f = frame(c, (1.15, 0.95, 5.9, 5.7), (-2.4, 0.4), (-3, 1), range(-3, 2), (-2, -1, 0))
        pts = MAPS["O", medium]
        a, m, b = (h for _, _, h in pts)
        c.path([f(-2, a), f(0, b)], color="muted", width=1.0)
        trace(f, [(z, h) for z, _, h in pts])
        near(m - (a + b) / 2, gap)
        c.arrow(f(-1, m - 0.09), f(-1, (a + b) / 2 + 0.02), color=PUSH, width=2.0)
        c.label(f(-1, (a + b) / 2), f"{gap:.3f}", pos="below right", gap=4, size=FINE, color=PUSH)
        for (z, _, h), s, v, pos, kind in zip(pts, names, prints, ("right" if medium == "acid" else "below right", "above", "above"), ("plain", "hill", "plain"), strict=True):
            near(h, v)
            dot(f, z, h, tex(s) + (rf"\ \ {v:.3f}" if v else ""), pos, kind)
        c.caption = "in acid, pH 0" if medium == "acid" else "in base, pH 14"


@figure("i1-03-hill-or-valley", size=(FULL, 1.95), panels=2, kind="drawing",
        alt="Two bent wires. Left, a hill: a ball at the top splits into two, one rolls down to the left and one to the right. "
            "Right, a valley: two balls roll down from both sides and meet in one at the bottom.")
def hill_or_valley(hill, valley):
    for c, up in ((hill, 1), (valley, -1)):
        c.view(0, 6.6, 0, 4.4)
        lo, hi = 1.05, 3.2
        ends, mid = (lo, hi) if up > 0 else (hi, lo)
        p, q, r = (0.7, ends), (3.3, mid), (5.9, ends)
        c.path([p, q, r], width=2.0, color=PULL)
        c.segment(p, r, width=0.9, color="muted", dash="dashed")
        big, small = 0.42, 0.33
        fill = tint(PUSH if up > 0 else MARK, 0.35)
        c.circle((q[0], q[1] + big + (0.02 if up > 0 else 0.18)), big, fill=fill, width=1.0)
        for s, x in ((-1, 1.45), (1, 5.15)):
            y = p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]) if s < 0 else r[1] + (q[1] - r[1]) * (r[0] - x) / (r[0] - q[0])
            c.circle((x - (0.18 if up < 0 else -0.18) * s, y + small + 0.12), small, fill=tint(PUSH if up > 0 else MARK, 0.65), width=0.9)
            if up > 0:
                c.arrow((3.3 + s * 0.65, 3.35), (3.3 + s * 1.3, 2.85), width=1.4, color=PUSH)
            else:
                c.arrow((3.3 + s * 1.35, 2.7), (3.3 + s * 0.75, 2.2), width=1.4, color=MARK)
        c.caption = "hill: one becomes two" if up > 0 else "valley: two become one"


@figure("i1-03-nitrogen-map", size=(FULL, 3.3), kind="graph",
        alt="The Frost map of nitrogen at pH 0. Ammonium at -3 and -0.82 volts, the hydrazinium ion at -2 and +0.43, nitrogen at "
            "0 and 0, dinitrogen oxide at +1 and 1.77, nitrogen monoxide at +2 and 3.36, nitrous acid at +3 and 4.39, nitrate at "
            "+5 and 6.25. Nitrogen gas is the only deep valley between the two ends.")
def nitrogen_map(c):
    page(c, FULL, 3.3)
    f = frame(c, (1.2, 0.95, 12.4, 7.6), (-3.6, 5.6), (-1.6, 7), range(-1, 8), range(-3, 6))
    pts = MAPS["N", "acid"]
    trace(f, [(z, h) for z, _, h in pts])
    for (z, s, h), v, pos, kind in zip(pts, (-0.82, 0.43, 0, 1.77, 3.36, 4.39, 6.25),
                                       ("below right", "above", "below right", "right", "above left", "above left", "above left"),
                                       ("plain", "hill", "valley", "hill", "hill", "hill", "plain"), strict=True):
        near(h, v, 2)
        dot(f, z, h, tex(s) + (rf"\ \ {v:.2f}" if v else r"\ \ 0"), pos, kind)
    for i, (words, kind) in enumerate((("hill", "hill"), ("valley", "valley"), ("end of the line", "plain"))):
        y = 7.0 - 0.55 * i
        if kind == "hill":
            c.point((1.75, y), r=3.2, color=PUSH)
        elif kind == "valley":
            c.point((1.75, y), r=3.2, color=MARK, hollow=True)
        else:
            c.point((1.75, y), r=2.8, color=PULL)
        c.text((2.05, y), words, size=FINE, pos="right", gap=0)


@figure("i1-03-one-point-two-lines", size=(FULL, 2.7), panels=2, kind="graph",
        alt="The point of manganese(III) oxide at +3 and -0.879 volts, twice. Left, the straight line from Mn 2+ to manganese "
            "dioxide passes at -1.135, below the point: a hill. Right, the straight line from Mn 2+ to permanganate passes at "
            "-0.852, a little above the point: a valley.")
def one_point_two_lines(left, right):
    a, m = height("Mn", "acid", 2), height("Mn", "acid", 3)
    for c, z2, name, v, xr, yr, ticks in ((left, 4, "MnO2", -1.135, (1.7, 4.4), (-2.6, 0.5), (-2, -1, 0)),
                                          (right, 7, "MnO4-", -0.852, (1.7, 7.6), (-2.9, 6), (-2, 0, 2, 4, 6))):
        c.view(0, 6.6, 0, 6.85)
        f = frame(c, (0.95, 0.95, 5.7, 6.1), xr, yr, ticks, [z for z in range(2, 8) if xr[0] < z < xr[1]])
        b = height("Mn", "acid", z2)
        on = a + (b - a) / (z2 - 2)
        near(on, v)
        c.path([f(2, a), f(z2, b)], color=PUSH if z2 == 4 else MARK, width=1.6, dash="dashed")
        dot(f, 2, a, tex("Mn^2+"), "right")
        dot(f, z2, b, tex(name), "above left")
        dot(f, 3, m, tex("Mn2O3"), "above left" if z2 == 4 else "below right", "hill" if z2 == 4 else "valley")
        if z2 == 4:
            c.arrow(f(3, m - 0.05), f(3, on + 0.01), color=PUSH, width=1.8)
            c.label(f(3, (m + on) / 2), "0.26", pos="left", gap=4, size=FINE, color=PUSH)
            assert round(m - on, 2) == 0.26
        else:
            assert round(on - m, 2) == 0.03
        c.caption = r"above the line to $\mathrm{MnO_2}$" if z2 == 4 else r"0.03 below the line to $\mathrm{MnO_4^-}$"


@figure("i1-03-misconception-lowest-is-best", size=(FULL, 2.7), panels=2, kind="graph",
        alt="Iron at pH 0 on two maps. Left, with hydrogen as the partner: iron 0, Fe 2+ at -0.818 is lowest, Fe 3+ at -0.049. "
            "Right, with oxygen as the partner: iron 0, Fe 2+ at -3.276, and Fe 3+ at -3.736 is lowest. A ring marks the lowest "
            "point on each map.")
def lowest_is_best(left, right):
    o = -height("O", "acid", -2) / 2                                         # the potential of oxygen to water
    near(o, 1.229)
    for c, e, v2, v3, words in ((left, 0.0, -0.818, -0.049, "electrons go to hydrogen ions"), (right, o, -3.276, -3.736, "electrons go to oxygen")):
        c.view(0, 6.6, 0, 6.85)
        f = frame(c, (1.1, 0.95, 5.8, 6.1), (-0.35, 3.5), (-4.4, 0.7), range(-4, 1), range(0, 4))
        pts = [(z, s, h - z * e) for z, s, h in MAPS["Fe", "acid"]]
        near(pts[1][2], v2), near(pts[2][2], v3, slack=1e-3)
        trace(f, [(z, h) for z, _, h in pts])
        low = min(pts, key=lambda t: t[2])
        c.circle(f(low[0], low[2]), 0.3, fill="none", color=WRONG, width=1.4)
        for (z, s, h), pos, v in zip(pts, ("above right", "below left" if e == 0 else "above right", "above" if e == 0 else "below left"), (None, v2, v3), strict=True):
            dot(f, z, h, tex(s) + (rf"\ {v:.3f}" if v else ""), pos, gap=8 if z == low[0] else 4)
        c.caption = words


@figure("i1-03-check-who-falls-apart", size=(0.85 * FULL, 2.7), kind="graph",
        alt="The map of an invented element X: X at 0 and 0 volts, X+ at +1 and 0.9, X2+ at +2 and 1.0, X3+ at +3 and 2.6, and "
            "X5+ at +5 and 3.4 volts.")
def who_falls_apart(c):
    page(c, 0.85 * FULL, 2.7)
    f = frame(c, (1.2, 0.95, 10.2, 6.15), (-0.4, 5.5), (0, 4), range(0, 5), range(0, 6))
    pts = ((0, "X", 0.0, "above"), (1, "X+", 0.9, "above"), (2, "X^2+", 1.0, "below right"), (3, "X^3+", 2.6, "above left"), (5, "X^5+", 3.4, "above"))
    trace(f, [(z, h) for z, _, h, _ in pts])
    for z, s, h, pos in pts:
        name = r"\mathrm{X}" if z == 0 else (r"\mathrm{X^+}" if z == 1 else rf"\mathrm{{X^{{{z}+}}}}")
        dot(f, z, h, name + rf"\ \ {h:.1f}" if z else name, pos)
