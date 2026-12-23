"""I1, Chapter 4, Sections 4 and 6: the line of Urey, heavy water, and one valley with two molecules."""

from _i1_04 import (DOWN, FULL, HYDRO, MARK, PULL, STRUT, WRONG, bond, card, el, math, np, page, tint, words)

from chb.figlib import figure
from chb.figlib import physics as ph

# codata2022: masses of the proton and of the deuteron in electron masses. A level follows 1/(1 + m/M).
PROTON, DEUTERON = 1836.152673, 3670.482967
RED_H = 656.28                                                     # nm, the red line of hydrogen in air
RED_D = RED_H * (1 + 1 / DEUTERON) / (1 + 1 / PROTON)
assert round(RED_H - RED_D, 3) == 0.179
# huberherzberg2026: vibration in 1/cm (omega, omega x), distance in pm; and the depth of the valley of H2, kJ/mol
WAVE = 0.0119626566                                                # kJ/mol for one 1/cm
SHAKE = {"H": (4401.213 / 2 - 121.336 / 4) * WAVE, "D": (3115.50 / 2 - 61.82 / 4) * WAVE}
DEPTH, PLACE = 458.0, 74.144
assert (round(SHAKE["H"], 2), round(SHAKE["D"], 2)) == (25.96, 18.45)
assert round(DEPTH - round(SHAKE["H"], 1), 1) == 432.0 and round(DEPTH - round(SHAKE["D"] + 1e-3, 1), 1) == 439.5
NEUTRON = "#8A94A0"
WATER, ICE, HEAVY_ICE = "#CFE4F1", "#FFFFFF", "#8DB3D6"


@figure("i1-04-urey-lines", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="A piece of the spectrum from 655.95 to 656.45 nm. At the top a photographic plate with a broad dark line at 656.28 nm and a thin "
            "faint line 0.179 nm to the left of it. Under it the same two lines as peaks, a high one for H and a small one for D. The small "
            "one is drawn much too strong.")
def urey(c):
    f = ph.Frame(c, (655.95, 656.45), (0, 1.75), box=(0, 0, 12.9, 4.7))
    f.axes("", "", "", "", xticks=(656.0, 656.1, 656.2, 656.3, 656.4), xticklabels=["656.0", "656.1", "656.2", "656.3", "656.4"], yticks=(), grid=False)
    c.text(f(656.46, 0.06), "nm", pos="above left", gap=2, size="footnotesize")
    c.polygon([f(655.955, 1.38), f(656.445, 1.38), f(656.445, 1.72), f(655.955, 1.72)], fill="#D8D4C8", width=0.8)
    c.polygon([f(RED_H - 0.011, 1.38), f(RED_H + 0.011, 1.38), f(RED_H + 0.011, 1.72), f(RED_H - 0.011, 1.72)], fill="#2B2B2B", color=None)
    c.polygon([f(RED_D - 0.005, 1.38), f(RED_D + 0.005, 1.38), f(RED_D + 0.005, 1.72), f(RED_D - 0.005, 1.72)], fill="#8C877B", color=None)
    c.text(f(655.965, 1.31), "photographic plate", pos="right", gap=0, size="footnotesize", color="muted")
    f.curve(lambda x: math.exp(-((x - RED_H) / 0.013) ** 2) + 0.16 * math.exp(-((x - RED_D) / 0.011) ** 2), color=WRONG, width=1.8, n=700)
    c.label(f(RED_H + 0.018, 0.85), r"\mathrm{H}\quad 656.28", pos="right", gap=2)
    c.label(f(RED_D - 0.012, 0.25), rf"\mathrm{{D}}\quad {RED_D:.2f}", pos="left", gap=2)
    c.path([f(RED_D, 0.24), f(RED_D, 0.62)], color="muted", width=0.6, dash="dashed")
    c.arrow(f(RED_H - 0.006, 0.55), f(RED_D + 0.001, 0.55), color=MARK, width=1.4)
    c.text(f((RED_H + RED_D) / 2, 0.56), "0.179 nm", pos="above", gap=3, color=MARK, size="footnotesize")


def nucleus(c, x, y, n, r=0.27):
    spots = {0: [(0, 0)], 1: [(-0.24, 0), (0.24, 0)], 2: [(0, 0.24), (-0.25, -0.16), (0.25, -0.16)]}[n]
    for i, (u, v) in enumerate(reversed(spots)):
        proton = i == len(spots) - 1
        c.circle((x + u, y + v), r, n=40, fill=el.role("positive") if proton else NEUTRON, color="ink", width=0.7)
        if proton:
            c.label((x + u, y + v), "+", pos="center", color="white", size="footnotesize", tick=True)


@figure("i1-04-three-hydrogens", size=(FULL, 2.75), kind="drawing",
        alt="Three atoms with one cloud each. H: one proton, mass 1.008, share 99.98 percent, stable. D: one proton and one neutron, mass 2.014, "
            "one in 6420, stable. T: one proton and two neutrons, mass 3.016, only traces, radioactive with a half-life of 12.32 years.")
def three_hydrogens(c):
    page(c, FULL, 2.75)
    rows = (("neutrons", ("0", "1", "2")), ("mass of the atom", ("1.008", "2.014", "3.016")), ("share in nature", ("99.98 \\%", "1 in 6420", "traces")),
            ("nucleus", ("stable", "stable", "half-life 12.32 years")))
    for i, (name, sym) in enumerate((("hydrogen", r"\mathrm{^1H}"), ("deuterium", r"\mathrm{^2H}\ \text{or D}"), ("tritium", r"\mathrm{^3H}\ \text{or T}"))):
        x = 4.7 + 3.45 * i
        for r, pale in ((1.0, 0.72), (0.8, 0.5), (0.58, 0.25)):
            c.circle((x, 4.55), r, n=72, fill=tint(HYDRO, pale), color=None)
        nucleus(c, x, 4.55, i)
        c.text((x, 6.65), STRUT + name)
        c.label((x, 6.1), sym, pos="center")
        for j, (_, cells) in enumerate(rows):
            c.text((x, 2.85 - 0.72 * j), STRUT + cells[i], size="footnotesize", color=WRONG if (i, j) == (2, 3) else "ink")
    for j, (label, _) in enumerate(rows):
        y = 2.85 - 0.72 * j
        c.text((0.15, y), STRUT + label, pos="right", gap=0, size="footnotesize")
        c.segment((0.15, y + 0.36), (13.3, y + 0.36), color="light", width=0.9)
    words(c, 0.15, 4.75, ("one proton and", "one electron", "in each"), color="muted")


def glass(c, x, y, w, h, level, fill=WATER):
    c.polygon([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], fill=fill, color=None)
    c.segment((x, y + level), (x + w, y + level), color="#5B88AA", width=1.0)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], width=1.8)


def cube(c, x, y, s, fill):
    d = 0.24 * s
    for p in ([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], [(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)],
              [(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)]):
        c.polygon(p, fill=fill, width=0.9)


@figure("i1-04-heavy-ice-sinks", size=(0.8 * FULL, 2.3), kind="drawing",
        alt="One wide glass with ice-cold common water and two cubes. The white cube of common ice swims, with a small part above the water. "
            "The blue cube of heavy ice lies on the ground. A note says that the blue is only for the drawing.")
def heavy_ice(c):
    page(c, 0.8 * FULL, 2.3)
    glass(c, 1.0, 0.5, 8.6, 5.0, 4.0)
    cube(c, 2.3, 4.5 - 0.88 * 1.4, 1.4, ICE)
    cube(c, 6.3, 0.56, 1.4, HEAVY_ICE)
    c.label((3.15, 2.6), r"\mathrm{H_2O}\text{, ice}", pos="center")
    c.label((7.15, 2.75), r"\mathrm{D_2O}\text{, ice}", pos="center")
    c.text((3.2, 1.25), "water at 0 °C", size="footnotesize")
    words(c, 7.15, 4.05, ("the blue is only", "for the drawing"), pos="center", color="mutedtext")


def valley(r, a=0.019427):
    """A Morse curve with the measured depth and place, and a stiffness that gives the measured vibration."""
    return DEPTH * (1 - math.exp(-a * (r - PLACE))) ** 2


@figure("i1-04-one-spring-two-masses", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Left: one valley of energy for H2 and D2, 458.0 kJ/mol deep, with its lowest point at 74 pm, and two arrows out of it: 432.0 for "
            "H2 and 439.5 for D2. Right: the bottom of the valley, made larger. H2 stands 25.96 above the lowest point and D2 18.45.")
def one_spring(c):
    f = ph.Frame(c, (30, 270), (0, 540), box=(0, 0, 6.4, 6.0))
    f.axes(r"\mathrm{distance}", "", "pm", "", xticks=(50, 100, 150, 200, 250), yticks=(0, 200, 400), grid=False)
    c.text(f(33, 540), "energy (kJ/mol)", pos="right", gap=4, size="footnotesize")
    f.curve(valley, 36.6, 270, color="ink", width=1.8)
    c.path([f(30, DEPTH), f(270, DEPTH)], color="muted", width=0.8, dash="dashed")
    c.text(f(82, DEPTH), "two free atoms", pos="above", gap=2, size="footnotesize", color="muted")
    for s, x, colour, out in (("H", 172, DOWN, "432.0"), ("D", 226, PULL, "439.5")):
        e = SHAKE[s]
        c.path([f(PLACE, e), f(x + 14, e)], color=colour, width=0.8, dash="dashed")
        c.arrow(f(x, e), f(x, DEPTH), color=colour, width=2.4)
        c.label(f(x, 205), out, pos="left", gap=4, color=colour, size="footnotesize")
        c.label(f(x, 150), rf"\mathrm{{{s}_2}}", pos="left", gap=4, color=colour)
    g = ph.Frame(c, (55, 95), (0, 42), box=(9.5, 0, 13.0, 6.0))
    g.axes("", "", "", "", xticks=(60, 70, 80, 90), yticks=(0, 10, 20, 30, 40), grid=False)
    xs = np.linspace(55, 95, 200)
    xs = [x for x in xs if valley(x) <= 38]
    g.curve((xs, [valley(x) for x in xs]), color="ink", width=1.8)
    c.text(g(56, 42), "the bottom, larger", pos="right", gap=4, size="footnotesize")
    for s, colour in (("H", DOWN), ("D", PULL)):
        e = SHAKE[s]
        ok = [x for x in xs if valley(x) <= e]
        c.path([g(ok[0], e), g(ok[-1], e)], color=colour, width=2.2)
        c.label(g(PLACE, e), rf"\mathrm{{{s}_2}}\ {e:.2f}", pos="above" if s == "H" else "below", gap=3, color=colour, size="footnotesize")


@figure("i1-04-check-same-chemistry", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="Four cards with a pair of numbers for H2 and D2. Bond length 74.144 and 74.152 pm. Depth of the valley 458.0 and 458.0 kJ/mol. Bond "
            "energy at 25 degrees 435.9 and 443.3 kJ/mol. Mass of one mole 2.016 and 4.028 g.")
def same_chemistry(c):
    page(c, 0.95 * FULL, 1.75)
    cards = (("bond length", "pm", "74.144", "74.152"), ("depth of the valley", "kJ/mol", "458.0", "458.0"),
             ("bond energy, 25 °C", "kJ/mol", "435.9", "443.3"), ("mass of one mole", "g", "2.016", "4.028"))
    for i, (name, unit, a, b) in enumerate(cards):
        x = 0.1 + 3.17 * i
        card(c, x, 0.15, x + 3.05, 4.3)
        c.text((x + 1.52, 3.85), STRUT + name, size="footnotesize")
        c.text((x + 1.52, 3.4), STRUT + unit, size="footnotesize", color="muted")
        for y, s, v in ((2.35, "H", a), (1.1, "D", b)):
            c.rounded_rect(x + 0.2, y - 0.45, x + 2.85, y + 0.45, 0.1, fill=HYDRO if s == "H" else tint(HEAVY_ICE, 0.5), color=None)
            c.label((x + 0.35, y), rf"\mathrm{{{s}_2}}", pos="right", gap=0)
            c.label((x + 2.72, y), v, pos="left", gap=0)


@figure("i1-04-data-heavy", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Six ratios, heavy water over common water, on one line from 1.00 to 1.14. Mass 1.1117, density 1.1076, melting point 1.0140, "
            "boiling point 1.0038, heat to evaporate 1.0316, heat to warm by one degree 1.1203. A dashed line marks the ratio of the masses. "
            "Mass, density and the heat to warm lie near it, and the three others near 1.")
def data_heavy(c):
    rows = (("mass of one mole", 20.028 / 18.015), ("density", 1.1056 / 0.9982), ("melting point (K)", 276.97 / 273.15),
            ("boiling point (K)", 374.55 / 373.15), ("heat to evaporate", 45.40 / 44.01), ("heat to warm by 1 K", 84.35 / 75.29))
    printed = (1.1117, 1.1076, 1.0140, 1.0038, 1.0316, 1.1203)
    f = ph.Frame(c, (1.0, 1.14), (0, 6.4), box=(3.7, 0, 12.2, 4.7))
    f.axes("", "", "", "", xticks=(1.0, 1.02, 1.04, 1.06, 1.08, 1.10, 1.12, 1.14), xticklabels=["1.00", "1.02", "1.04", "1.06", "1.08", "1.10", "1.12", "1.14"],
           yticks=(), grid=False)
    c.path([f(printed[0], 0), f(printed[0], 6.4)], color=DOWN, width=1.2, dash="dashed")
    for i, ((name, v), p) in enumerate(zip(rows, printed, strict=True)):
        assert abs(v - p) < 6e-5, (name, v)
        y = 5.7 - i
        near = i in (0, 1, 5)
        c.path([f(1.0, y), f(p - (0.021 if i == 1 else 0), y)], color="light", width=1.4)
        f.point(p, y, color=DOWN if near else PULL, r=3)
        c.label(f(p, y), f"{p:.4f}", pos="left" if i == 1 else "right", gap=6, size="footnotesize")
        c.text(f(1.0, y), STRUT + name, pos="left", gap=6, size="footnotesize")


# -------------------------------------------------------------------------------------------------- the problem of the two waters
def small_water(c, x, y, turn, heavy, k=0.52):
    for s in (-1, 1):
        a = math.radians(turn + s * 52.25)
        q = (x + k * math.cos(a), y + k * math.sin(a))
        bond(c, (x, y), q, width=1.8)
        c.circle(q, 0.2, n=30, fill="white", color="ink", width=0.7)
        if heavy:
            c.circle(q, 0.075, n=20, fill=PULL, color=None)
    el.atom(c, (x, y), "O", r=0.29, show="mark")


SPOTS = ((0.8, 2.35, 250), (2.15, 2.1, 100), (3.5, 2.3, 290), (0.85, 0.65, 80), (2.1, 0.95, 265), (3.45, 0.7, 110))


def two_waters(c, solved):
    h = 3.22
    page(c, FULL, h)
    for j, (name, y0) in enumerate((("common water", 4.4), ("heavy water", 0.45))):
        c.text((0.1, y0 + 3.55), STRUT + name, pos="right", gap=0, size="footnotesize")
        for i in range(3):
            x0 = 0.1 + 4.45 * i
            card(c, x0, y0, x0 + 4.3, y0 + 3.2, r=0.05, color="ink")
            if j and not solved:
                continue
            if i == 0:
                glass(c, x0 + 0.95, y0 + 0.3, 2.4, 2.6, 1.9)
                cube(c, x0 + 1.65, y0 + 2.2 - 0.62, 0.7, ICE)
            elif i == 1:
                for u, v, turn in SPOTS:
                    small_water(c, x0 + u, y0 + v + 0.1, turn, bool(j))
            else:
                c.label((x0 + 2.15, y0 + 1.6), r"\mathrm{D_2O}" if j else r"\mathrm{H_2O}", pos="center", size="Large")
    for i, word in enumerate(("what you see", "what the particles do", "what the symbols say")):
        c.text((0.1 + 4.45 * i + 2.15, 0.15), word, size="footnotesize", color="muted")


@figure("i1-04-problem-two-waters", size=(FULL, 3.22), kind="three-views",
        alt="Six frames. Upper row, common water: a glass with a swimming cube of ice, six water molecules, the formula H2O. Lower row, heavy "
            "water: three empty frames.")
def problem_two_waters(c):
    two_waters(c, False)


@figure("i1-04-solution-two-waters", size=(FULL, 3.22), kind="three-views",
        alt="Six frames. Upper row, common water: a glass with a swimming cube of ice, six molecules, the formula H2O. Lower row, heavy water: "
            "the same glass, six molecules with the same shape and a dot in each hydrogen for its neutron, the formula D2O.")
def solution_two_waters(c):
    two_waters(c, True)
