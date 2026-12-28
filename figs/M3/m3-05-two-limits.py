"""M3, Chapter 5, fig:idx-two-limits. The mass that stiffness asks for and the mass that strength asks for, for six poles. Computed from map-of-solids."""

from _propmap import FULL, LOAD, WRONG, figure, note, page, rod, say, strong_rod, tint


@figure("m3-05-two-limits", size=(FULL, 3.0), kind="graph",
        alt="Six pairs of bars, the mass that a stiff pole needs and the mass that a strong pole needs, in grams. Steel 159 and 198, aluminium alloy 94 and 68, titanium alloy 121 and 50, magnesium alloy 76 and 51, pine 43 and 28, carbon fibre in resin 34 and 14. Only for steel is the second bar the longer one.")
def two(c):
    page(c, FULL, 3.0)
    x = lambda g: 2.3 + g * 0.05
    for g in (0, 50, 100, 150, 200):
        c.segment((x(g), 0.95), (x(g), 6.55), color="light", width=0.7)
        say(c, x(g), 0.65, str(g))
    say(c, 7.3, 0.2, "mass in g")
    for j, k in enumerate(("St", "Al", "Ti", "Mg", "Pi", "CF")):
        y = 6.2 - 0.93 * j
        a, b = rod(k)[1], strong_rod(k)[1]
        say(c, 1.6, y - 0.18, k)
        for v, ink, dy in ((a, LOAD, 0.0), (b, WRONG, -0.36)):
            first = v == max(a, b)
            c.polygon([(x(0), y + dy - 0.15), (x(v), y + dy - 0.15), (x(v), y + dy + 0.15), (x(0), y + dy + 0.15)], color=ink, width=1.2 if first else 0.6, fill=tint(ink, 0.35 if first else 0.82))
            say(c, x(v) + 0.12, y + dy, f"{v:.0f}", pos="right", color=ink)
    say(c, 2.3, 7.2, "stiff enough: bends by 10 mm", pos="right", color=LOAD)
    say(c, 8.0, 7.2, "strong enough: just holds", pos="right", color=WRONG)
    note(c, 13.3, 0.2, "computed")
