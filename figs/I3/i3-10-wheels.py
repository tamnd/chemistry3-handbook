"""I3, Chapter 10: the wheel of hydrogenation, its count, its sum and what stands beside it. fig:hyg-places, fig:hyg-check-places, fig:hyg-wheel,
fig:hyg-turn, fig:hyg-count, fig:hyg-sum, fig:hyg-check-close, fig:hyg-beside, fig:hyg-styrene, fig:hyg-problem-side."""

from _i3 import EMPTY, GIFT, HYDROGEN, METAL, OTHER, PHOSPHINE, SHORE, bold, ce, cross, curl, hook, page, panel, say
from _i3_wheel import DOOR, HYDROGEN_WHEEL, count, flat, partner, ring, spot, station, wheel
from chb.figlib import FULL, figure, tint


@figure("i3-10-two-places-needed", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Two complexes. On the left the two empty places of the metal are neighbours, and a hydrogen atom can move over to the alkene. On the right the two empty "
            "places are opposite each other, and hydrogen and the alkene are too far apart.")
def places(c):
    page(c, FULL, 2.15)
    for x, title, ways, ok in ((0.1, "side by side", ("nw", "up"), True), (6.88, "opposite", ("nw", "se"), False)):
        panel(c, x, 0.1, x + 6.48, 5.36, title)
        rest = {"ne": "Cl", "sw": "L", "se": "L", "down": "L"} if ok else {"up": "L", "down": "L", "ne": "Cl", "sw": "L"}
        o = (x + 3.2, 2.2)
        flat(c, o, "Rh", {**dict.fromkeys(ways, ""), **rest}, far=1.25, r=0.29)
        if ok:
            say(c, x + 0.75, 3.95, "H", color=HYDROGEN)
            c.arrow((x + 0.95, 3.75), (x + 1.65, 3.05), color=HYDROGEN, width=1.5)
            say(c, x + 1.75, 4.45, "alkene", color=GIFT)
            c.arrow((x + 2.35, 4.25), (x + 2.85, 3.85), color=GIFT, width=1.5)
            say(c, x + 4.4, 3.95, "empty", color=EMPTY)
            c.segment((x + 3.55, 3.55), (x + 3.92, 3.82), color=EMPTY, width=0.8)
            hook(c, x + 5.7, 0.75, 0.24)
        else:
            say(c, x + 0.75, 3.95, "H", color=HYDROGEN)
            c.arrow((x + 0.95, 3.75), (x + 1.65, 3.05), color=HYDROGEN, width=1.5)
            say(c, x + 5.55, 2.75, "alkene", color=GIFT)
            c.arrow((x + 5.4, 2.45), (x + 4.75, 1.85), color=GIFT, width=1.5)
            cross(c, x + 5.7, 0.75, 0.2)


@figure("i3-10-check-who-needs-what", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four complexes of rhodium with their counts: with one chlorine and three L, 16; with one chlorine and two L, 14; with two hydrogen atoms, one chlorine and "
            "three L, 18; with two hydrogen atoms, one chlorine and two L, 16.")
def who(c):
    page(c, FULL, 1.75)
    four = (("RhClL3", {"nw": "L", "ne": "L", "sw": "L", "se": "Cl"}), ("RhClL2", {"nw": "L", "ne": "L", "se": "Cl"}),
            ("RhH2ClL3", {"up": "H", "nw": "H", "ne": "L", "sw": "L", "se": "Cl", "down": "L"}), ("RhH2ClL2", {"up": "H", "nw": "H", "ne": "L", "sw": "L", "se": "Cl"}))
    for k, (name, around) in enumerate(four):
        x = 0.08 + 3.35 * k
        panel(c, x, 0.1, x + 3.25, 4.35)
        say(c, x + 1.63, 4.0, ce(name))
        flat(c, (x + 1.63, 2.25), "Rh", around, far=1.02, r=0.26)
        n = count(9, around.values())
        assert n == (16, 14, 18, 16)[k]
        say(c, x + 1.63, 0.45, f"{n} electrons")


def steps(c, o, rx, ry, names=("2", "3", "4", "5")):
    for a, words in zip((45, -45, 225, 135), names, strict=True):
        x, y = spot(o, rx - 0.55, ry - 0.5, a)
        say(c, x, y, words, color="mutedtext")


@figure("i3-10-wheel-of-hydrogen", size=(FULL, 3.05), aspect="auto", kind="mechanism",
        alt="A wheel with four stations. The door leads from RhClL3, 16 electrons, to RhClL2, 14, and L leaves. Hydrogen comes, RhH2ClL2, 16, rhodium three. The alkene S "
            "comes, 18. One hydrogen atom goes over, RhH(R)ClL2, 16. The alkane RH leaves, and the wheel is back at 14.")
def whole(c):
    page(c, FULL, 3.05)
    o, rx, ry = (7.75, 3.6), 3.75, 2.75
    at = wheel(c, o, rx, ry, HYDROGEN_WHEEL, mark=0)
    station(c, (1.55, at[0][1]), DOOR, fill=tint(PHOSPHINE, 0.88))
    c.arrow((3.0, at[0][1]), (6.3, at[0][1]), color=METAL, width=2.0)
    say(c, 3.65, at[0][1] + 0.33, "1", color="mutedtext")
    curl(c, (4.3, at[0][1] + 0.05), (5.1, at[0][1] + 0.75), -0.12, PHOSPHINE, width=1.6)
    say(c, 5.32, at[0][1] + 0.85, "L", color=PHOSPHINE)
    partner(c, o, rx, ry, 45, "H2")
    partner(c, o, rx, ry, -45, "S")
    partner(c, o, rx, ry, 137, "RH", leaves=True, turn=-4, out=1.0)
    steps(c, o, rx, ry)
    x, y = spot(o, rx + 0.2, ry + 0.3, 225)
    say(c, x - 0.1, y - 0.15, "H goes over", pos="left", color=HYDROGEN)


@figure("i3-10-turn-the-hydrogen-wheel", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="On the left a small wheel with the stations 14, 16, 18 and 16. The station 18 is marked. On the right the complex of this station: rhodium with two hydrogen "
            "atoms, one chlorine, two L and the alkene S, 18 electrons, rhodium three.")
def turn(c):
    page(c, FULL, 2.75)
    o = (3.4, 3.35)
    ring(c, o, 2.35, 2.35, [90, 0, -90, 180], [(0.45, 0.45)] * 4)
    for k, (_, n, _) in enumerate(HYDROGEN_WHEEL):
        p = spot(o, 2.35, 2.35, 90 - 90 * k)
        c.circle(p, 0.45, fill=tint(GIFT, 0.8) if k == 2 else "white", color=METAL, width=2.2 if k == 2 else 1.3)
        say(c, *p, bold(str(n)) if k == 2 else str(n))
    partner(c, o, 2.35, 2.35, 45, "H2", out=0.7, gap=0.25)
    partner(c, o, 2.35, 2.35, -45, "S", out=0.7, gap=0.22)
    partner(c, o, 2.35, 2.35, 135, "RH", leaves=True, out=0.7, gap=0.25)
    say(c, 3.4, 3.35, "electrons", color="mutedtext")
    panel(c, 7.1, 0.15, 13.3, 6.85, ce(HYDROGEN_WHEEL[2][0]))
    around = {"up": "H", "nw": "H", "ne": "S", "sw": "L", "se": "L", "down": "Cl"}
    flat(c, (10.2, 3.75), "Rh", around, far=1.5, r=0.36, size="normalsize")
    assert count(9, around.values()) == 18
    say(c, 10.2, 1.35, "The alkene has come. The metal is full.")
    say(c, 10.2, 0.65, "18 electrons, rhodium(III)")


@figure("i3-10-count-round-the-wheel", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two lines over six stations. The count goes 16, 14, 16, 18, 16, 14. The oxidation number goes 1, 1, 3, 3, 3, 1.")
def counts(c):
    page(c, FULL, 2.7)
    row = (DOOR, *HYDROGEN_WHEEL, HYDROGEN_WHEEL[0])
    ox = [{"I": 1, "III": 3}[s[2]] for s in row]
    X = lambda k: 2.75 + 1.94 * k
    N, Q = lambda n: 3.6 + 0.62 * (n - 14), lambda q: 1.35 + 0.46 * (q - 1)
    c.rounded_rect(X(1) - 0.62, 0.95, X(5) + 0.62, 6.55, 0.12, color=None, fill="#F1F5F9")
    say(c, X(1) - 0.45, 6.27, "the wheel", pos="right", color="mutedtext")
    for n in (14, 16, 18):
        c.segment((X(0) - 0.4, N(n)), (X(5) + 0.55, N(n)), color="light", width=0.6)
        say(c, 2.15, N(n), str(n), pos="left")
    for q, name in ((1, "I"), (3, "III")):
        c.segment((X(0) - 0.4, Q(q)), (X(5) + 0.55, Q(q)), color="light", width=0.6)
        say(c, 2.15, Q(q), name, pos="left")
    say(c, 0.1, N(16), "count", pos="right", color=GIFT)
    say(c, 0.1, Q(2), "rhodium", pos="right", color=OTHER)
    c.path([(X(k), N(s[1])) for k, s in enumerate(row)], color=GIFT, width=2.0)
    c.path([(X(k), Q(q)) for k, q in enumerate(ox)], color=OTHER, width=2.0)
    for k, s in enumerate(row):
        c.circle((X(k), N(s[1])), 0.1, fill=GIFT, color=GIFT, width=1.0)
        c.circle((X(k), Q(ox[k])), 0.1, fill="white", color=OTHER, width=1.8)
        say(c, X(k), 0.6, ce(s[0]), size="small")


@figure("i3-10-sum-of-the-wheel", size=(FULL, 2.4), aspect="auto", kind="mechanism",
        alt="The four steps of the wheel under each other. Each complex of rhodium stands once on the left and once on the right and is struck out. What is left is C6H10 and "
            "H2 on the left and C6H12 on the right.")
def total(c):
    page(c, FULL, 2.4)
    a, b, d, e = "RhClL2", "RhH2ClL2", "RhH2Cl(C6H10)L2", "RhH(C6H11)ClL2"
    rows = ((a, "H2", b, ""), (b, "C6H10", d, ""), (d, "", e, ""), (e, "", a, "C6H12"))
    hues = {a: "#475569", b: "#B45309", d: "#1D4ED8", e: "#7C3AED"}
    for k, (left, inn, right, out) in enumerate(rows):
        y = 5.55 - 0.98 * k
        for x, what in ((1.9, left), (8.9, right)):
            say(c, x, y, ce(what), color=hues[what])
            w = 0.62 + 0.105 * len(what)
            c.segment((x - 0.72 * w, y - 0.16), (x + 0.72 * w, y + 0.16), color=OTHER, width=1.3)
        c.arrow((5.95, y), (6.85, y), color=METAL, width=1.4)
        if inn:
            say(c, 4.1, y, "+")
            say(c, 4.95, y, bold(ce(inn)))
        if out:
            say(c, 11.0, y, "+")
            say(c, 11.95, y, ce(out))
    c.segment((0.3, 1.95 - 0.0), (13.1, 1.95), color="ink", width=1.0)
    say(c, 4.1, 1.15, ce("C6H10") + "$\\; + \\;$" + ce("H2"))
    c.arrow((5.95, 1.15), (6.85, 1.15), color=METAL, width=1.4)
    say(c, 8.9, 1.15, ce("C6H12"))
    say(c, 0.3, 1.15, "the sum", pos="right", color="mutedtext")


@figure("i3-10-check-close-the-wheel", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="The wheel with three stations named: RhClL2 with 14 electrons, RhH2Cl(S)L2 with 18 and RhH(R)ClL2 with 16. The station between the first and the second has a "
            "question mark. No partner is named.")
def close(c):
    page(c, FULL, 2.5)
    o = (6.73, 3.18)
    row = [HYDROGEN_WHEEL[0], None, *HYDROGEN_WHEEL[2:]]
    wheel(c, o, 4.2, 2.45, row, dash=(1,))


@figure("i3-10-inside-and-beside", size=(FULL, 3.25), aspect="auto", kind="mechanism",
        alt="The wheel with its four stations in the middle. Three pockets stand outside: RhClL3 and RhCl(S)L2 with 16 electrons and the pair Rh2Cl2L4 with 16 for each metal, "
            "both beside the station with 14, and RhH2ClL3 with 18 beside the station RhH2ClL2.")
def beside(c):
    page(c, FULL, 3.25)
    o, rx, ry = (5.9, 2.75), 3.6, 2.1
    c.path([spot(o, rx - 0.0, ry - 0.0, 3 * k) for k in range(120)], color=None, fill="#F1F5F9", closed=True)
    at = wheel(c, o, rx, ry, HYDROGEN_WHEEL, w=2.6, h=1.0)
    say(c, o[0], o[1] + 0.2, "not seen")
    say(c, o[0], o[1] - 0.25, "with cyclohexene", size="small", color="mutedtext")
    hue = PHOSPHINE
    pockets = (((0.1, 6.35, 3.5, 8.1), (ce("RhClL3") + ", " + ce("RhCl(S)L2"), "16")), ((8.0, 6.35, 11.9, 8.1), (ce("Rh2Cl2L4") + ", 16 for each Rh", "also with one " + ce("H2") + " more")),
               ((10.75, 4.05, 13.35, 5.6), (ce("RhH2ClL3"), "18")))
    for (x0, y0, x1, y1), (one, two) in pockets:
        c.rounded_rect(x0, y0, x1, y1, 0.2, color=hue, width=1.4, fill=tint(hue, 0.9))
        say(c, (x0 + x1) / 2, (y0 + y1) / 2 + 0.27, one)
        say(c, (x0 + x1) / 2, (y0 + y1) / 2 - 0.3, two, size="small", color="mutedtext")
    for p, q in (((3.6, 6.9), (4.95, 5.55)), ((7.9, 6.9), (6.85, 5.55)), ((10.65, 4.6), (9.95, 3.4))):
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.arrow(m, p, color=hue, width=1.6)
        c.arrow(m, q, color=hue, width=1.6)
    assert at[0][1] < 5


@figure("i3-10-styrene-has-a-second-road", size=(FULL, 2.4), aspect="auto", kind="mechanism",
        alt="Two roads for styrene from the complex with two phosphines. The first is the wheel of the chapter, with one styrene. On the second road two styrene molecules sit "
            "on the metal before hydrogen comes. Both end at the same product.")
def styrene(c):
    page(c, FULL, 2.4)
    station(c, (1.6, 3.05), ("RhClL2", 14, "I"), w=2.5)
    station(c, (11.7, 3.05), ("product", None, ""), w=2.6)
    for y, s, one, two in ((4.75, 1, "one styrene", "the wheel of this chapter"), (1.35, -1, "two styrene", "the second road")):
        c.rounded_rect(4.3, y - 0.75, 9.0, y + 0.75, 0.2, color=GIFT if s > 0 else OTHER, width=1.4, fill=tint(GIFT if s > 0 else OTHER, 0.92))
        say(c, 6.65, y + 0.28, one + " on the metal")
        say(c, 6.65, y - 0.3, two, size="small", color="mutedtext")
        c.arrow((2.95, 3.05 + 0.35 * s), (4.2, y - 0.3 * s), color=METAL, width=2.0)
        c.arrow((9.1, y - 0.3 * s), (10.3, 3.05 + 0.35 * s), color=METAL, width=2.0)


@figure("i3-10-problem-side-road", size=(FULL, 1.9), aspect="auto", kind="mechanism",
        alt="A ring with an arrow that goes round, and M stands on it. A two-way arrow leads to a box outside with M2, a pair.")
def side_road(c):
    page(c, FULL, 1.9)
    o = (4.2, 2.4)
    ring(c, o, 1.75, 1.75, [0], [(0.55, 0.55)])
    c.circle((5.95, 2.4), 0.52, fill="white", color=METAL, width=1.6)
    say(c, 5.95, 2.4, "M", size="large")
    say(c, 4.2, 2.6, "the wheel")
    say(c, 4.2, 2.05, "rate $k[\\mathrm{M}]$", size="small", color="mutedtext")
    c.arrow((7.6, 2.4), (6.6, 2.4), color=PHOSPHINE, width=1.8)
    c.arrow((7.6, 2.4), (8.6, 2.4), color=PHOSPHINE, width=1.8)
    say(c, 7.6, 2.85, "$K$", color=PHOSPHINE)
    c.rounded_rect(8.7, 1.6, 11.7, 3.2, 0.2, color=PHOSPHINE, width=1.4, fill=tint(PHOSPHINE, 0.9))
    c.segment((9.75, 2.6), (10.65, 2.6), color=SHORE, width=2.4)
    for x in (9.65, 10.75):
        c.circle((x, 2.6), 0.32, fill="white", color=METAL, width=1.4)
        say(c, x, 2.6, "M", size="small")
    say(c, 10.2, 1.92, "the pair " + ce("M2"), size="small")
