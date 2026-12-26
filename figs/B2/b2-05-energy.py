"""B2, Chapter 5: the energy pictures. The stairway in two ways, the seats of the phosphate groups, the cut in a thin solution."""

from _b2_05 import CARBON, ELECTRON, FINE, FULL, GIBBS, GREY, INK, NARROW, PHOSPHATE, WRONG, Plot, figure, math, np, page, rect, tint, words
from _b2_numbers import ATP0, BODY, STEPS, R, step

MINUS = "$-$"


def levels(values):
    """The heights after 0, 1, 2 ... steps."""
    return [0.0, *np.cumsum(values)]


def stairs(p, heights, color, width):
    """A stairway: tread k from k to k + 1, and step k at x = k."""
    xs, ys = [], []
    for k, h in enumerate(heights):
        xs += [k, k + 1]
        ys += [h, h]
    p.points(xs, ys, color, width)


def said(v, digits=1):
    s = f"{abs(v):.{digits}f}"
    return (MINUS if v < 0 else "+") + s


@figure("b2-05-stairs-two-ways", size=(FULL, 3.2), kind="energy-profile",
        alt="Two stairways of ten steps from the same start, Gibbs energy in kilojoules for one mole of glucose. The grey one, standard values, falls to minus 29, climbs in "
            "steps 4 to 6 to plus 15, and ends at minus 74. The green one, in the red cell, falls at steps 1, 3 and 10, is flat in between, and ends at minus 98.")
def two_ways(c):
    page(c, FULL, 3.2)
    normal = levels([s[2] * s[3] for s in STEPS])
    cell = levels([step(n) * STEPS[n - 1][3] for n in range(1, 11)])
    assert round(normal[-1], 1) == -74.0 and round(cell[-1]) == -98 and round(max(normal)) == 15
    p = Plot(c, (1.35, 1.15, 12.1, 7.35), (0, 11), (-110, 25))
    p.axes((), range(-100, 21, 20), "", "Gibbs energy, kJ for one mole of glucose", grid=True)
    for k in range(1, 11):
        words(c, p.u(k), 0.83, str(k), INK, size=FINE)
    words(c, p.u(5.5), 0.35, "step")
    stairs(p, normal, GREY, 1.8)
    stairs(p, cell, GIBBS, 2.4)
    p.text(6.15, 19.5, "standard values", GREY, "right")
    p.text(4.2, -66, "in the red blood cell", GIBBS, "right")
    for k in (1, 3, 10):
        a, b = cell[k - 1], cell[k]
        p.text(k + (0.12 if k != 10 else -0.12), (a + b) / 2 - (7 if k == 1 else 0 if k == 10 else 2), said(b - a), GIBBS, "right" if k != 10 else "left", size=FINE)
    p.text(11.1, normal[-1], said(normal[-1], 0), GREY, "right")
    p.text(11.1, cell[-1], said(cell[-1], 0), GIBBS, "right")


# the concentrations in the quotient of each step, with the ratio of NAD+ to NADH as one of them
NEAR = {n: len(STEPS[n - 1][0]) + len(STEPS[n - 1][1]) + (n == 6) for n in (2, 4, 5, 6, 7, 8, 9)}


@figure("b2-05-data-four-above-zero", size=(FULL, 2.85), kind="graph",
        alt="Seven steps side by side, Gibbs energy for one run in kilojoules per mole. Dots: step 2 at minus 2.9, step 4 at minus 0.2, step 5 at plus 2.4, step 6 at minus 1.3, "
            "step 7 at plus 0.1, step 8 at plus 0.8, step 9 at plus 1.1. From each dot a bar goes down, and all seven bars end below zero.")
def four_above(c):
    page(c, FULL, 2.85)
    p = Plot(c, (1.35, 1.1, 13.2, 6.5), (0, 7), (-10, 6))
    p.axes((), range(-10, 7, 2), "", "$\\Delta G$ for one run, kJ/mol", grid=True)
    p.level(0, color=INK, width=1.4, dash="solid")
    for k, (n, many) in enumerate(NEAR.items()):
        g, u = step(n), k + 0.5
        low = g - many * R * BODY * math.log(2)
        assert low < 0 and (g > 0) == (n in (5, 7, 8, 9)) and low > -10
        ink = WRONG if g > 0 else GIBBS
        x = p.u(u)
        rect(c, x - 0.24, p.v(low), x + 0.24, p.v(g), tint(ink, 0.72), ink, 0.8)
        c.point((x, p.v(g)), color=ink, r=2.6)
        c.text((x + 0.32, p.v(g) + (0.2 if g > 0 else -0.14)), said(-0.2 if n == 4 else g), pos="right", gap=0, color=ink, size=FINE)
        words(c, x, 0.78, f"step {n}")
    p.text(0.1, 4.9, "red: a plus sign, the step would run backwards", WRONG, "right")
    words(c, 7.27, 0.28, "bar: every concentration wrong by a factor of two at the worst", GREY)


@figure("b2-05-check-the-stairs", size=(NARROW, 2.6), kind="energy-profile",
        alt="An invented stairway with five steps. Step 1 falls by 25 kilojoules per mole, step 2 by 1, step 3 goes up by 4, step 4 falls by 18, and step 5 by 2.")
def check_stairs(c):
    page(c, NARROW, 2.6)
    h = levels([-25, -1, 4, -18, -2])
    p = Plot(c, (1.35, 1.1, 12.2, 5.85), (0, 6), (-50, 5))
    p.axes((), range(-50, 1, 10), "", "Gibbs energy in the cell, kJ/mol", grid=True)
    stairs(p, h, GIBBS, 2.4)
    for k in range(1, 6):
        words(c, p.u(k), 0.78, str(k), INK, size=FINE)
    words(c, p.u(3), 0.3, "step (invented)")


@figure("b2-05-split-the-fall", size=(FULL, 3.0), kind="energy-profile",
        alt="Three levels. At the left the aldehyde at zero. Grey: down by 43.1 kilojoules per mole to the plain acid, then up by 49.4 to the acid with a phosphate at plus 6.3. "
            "Green: from the aldehyde to a dashed line for the thioester, somewhere between, and from there to the same end.")
def split(c):
    page(c, FULL, 3.0)
    acid, end = 6.3 + ATP0 - 18.9, 6.3
    assert round(acid, 1) == -43.1 and round(end - acid, 1) == 49.4
    p = Plot(c, (1.35, 0.35, 13.2, 6.75), (0, 10), (-55, 20))
    p.axes((), range(-40, 21, 20), "", "$\\Delta G'^\\circ$, kJ/mol", bottom=False, grid=True)
    p.level(0, 0.3, 2.5, INK, 2.2, "solid")
    p.level(end, 7.6, 9.8, INK, 2.2, "solid")
    p.level(acid, 3.9, 6.1, GREY, 2.2, "solid")
    p.level(-19, 3.9, 6.1, GIBBS, 1.8, "dashed")
    p.text(1.4, 4.5, "aldehyde", INK)
    p.text(8.7, 11.2, "acid with phosphate", INK)
    p.text(8.7, 2.0, "+6.3", INK, size=FINE)
    p.text(5.0, -48.2, "plain acid", GREY)
    p.text(5.0, -15.2, "thioester", GIBBS)
    p.text(5.0, -23.0, "height not measured", GIBBS, size=FINE)
    c.arrow(p.at(2.0, -1), p.at(4.15, acid + 1.2), color=GREY, width=1.4)
    c.arrow(p.at(5.85, acid + 1.2), p.at(8.6, end - 7.5), color=GREY, width=1.4)
    c.arrow(p.at(2.55, -0.5), p.at(3.8, -18.2), color=GIBBS, width=2.0)
    c.arrow(p.at(6.2, -18.2), p.at(7.55, end - 1.0), color=GIBBS, width=2.0)
    p.text(2.3, -26, said(acid), GREY, "left")
    p.text(7.75, -26, said(end - acid), GREY, "right")


@figure("b2-05-why-the-last-pays", size=(FULL, 3.0), kind="energy-profile",
        alt="Three levels that go down to the right. Phosphoenolpyruvate at the top. After a fall of 13.8 kilojoules per mole the free enol with a phosphate. After a fall of 48.1 "
            "the ketone, pyruvate. A bar at the right shows the whole fall of 61.9, and beside it a shorter bar of 30.5 for one ATP.")
def last_pays(c):
    page(c, FULL, 3.0)
    seat, whole = -ATP0 - 16.7, 61.9
    turn = whole - seat
    assert (round(seat, 1), round(turn, 1)) == (13.8, 48.1)
    p = Plot(c, (1.35, 0.3, 13.2, 6.75), (0, 12), (-68, 8))
    p.axes((), range(-60, 1, 20), "", "$\\Delta G'^\\circ$, kJ/mol", bottom=False, grid=True)
    p.level(0, 0.3, 2.9, INK, 2.2, "solid")
    p.level(-seat, 3.2, 5.8, INK, 2.2, "solid")
    p.level(-whole, 6.1, 8.7, INK, 2.2, "solid")
    p.text(1.6, 4.2, "phosphoenolpyruvate", INK)
    p.text(4.5, -9.6, "free enol", INK)
    p.text(7.4, -57.7, "ketone: pyruvate", INK)
    c.arrow(p.at(3.05, -0.4), p.at(3.05, -seat + 0.4), color=GREY, width=1.6)
    c.arrow(p.at(5.95, -seat - 0.3), p.at(5.95, -whole + 0.4), color=GIBBS, width=2.4)
    p.text(2.8, -seat / 2 - 1.5, "the seat: 13.8", GREY, "left")
    p.text(5.7, -38, "the turn: 48.1", GIBBS, "left")
    for x, d, ink, name in ((9.6, whole, GIBBS, "61.9"), (11.0, -ATP0, PHOSPHATE, "30.5")):
        rect(c, p.u(x) - 0.3, p.v(-d), p.u(x) + 0.3, p.v(0), tint(ink, 0.75), ink, 0.9)
        p.text(x, -d / 2, name, ink, size=FINE)
    p.text(9.6, 4.2, "whole", GIBBS)
    p.text(11.0, 4.2, "one ATP", PHOSPHATE)


@figure("b2-05-check-pay-day", size=(NARROW, 2.35), kind="graph",
        alt="Five bars for what a phosphate seat gives off to water, in kilojoules per mole. Fructose 1,6-bisphosphate on carbon 1: 16.3. Phosphoenolpyruvate: 61.9. "
            "Glucose 6-phosphate: 13.8. 1,3-bisphosphoglycerate at the acid end: 49.4. ATP at its last phosphate: 30.5.")
def check_pay(c):
    page(c, NARROW, 2.35)
    rows = [("fructose 1,6-bisphosphate, carbon 1", -ATP0 - 14.2, 16.3), ("phosphoenolpyruvate", 61.9, 61.9), ("glucose 6-phosphate", -ATP0 - 16.7, 13.8),
            ("1,3-bisphosphoglycerate, acid end", -ATP0 + 18.9, 49.4), ("ATP, last phosphate", -ATP0, 30.5)]
    p = Plot(c, (5.9, 1.05, 11.6, 5.7), (0, 60), (0, 5))
    p.axes(range(0, 61, 20), (), "given off to water, kJ/mol", "")
    for k, (name, v, plan) in enumerate(rows):
        assert abs(v - plan) < 0.05
        y = p.v(4.5 - k)
        rect(c, p.u(0), y - 0.26, p.u(v), y + 0.26, tint(PHOSPHATE, 0.6), PHOSPHATE, 0.8)
        words(c, 5.7, y, name, INK, "left")
        words(c, p.u(v) + 0.12, y, f"{plan}", PHOSPHATE, "right", size=FINE)


K = math.exp(-23.9 / (R * BODY))                 # step 4 at 37 °C, mol/L


def share(c0):
    """The share a that is cut: a a c0 / (1 - a) = K."""
    return (-K + math.sqrt(K * K + 4 * K * c0)) / (2 * c0)


@figure("b2-05-dilution-helps-the-cut", size=(FULL, 2.8), kind="graph",
        alt="The share that is cut against the amount at the start, from 1 mole per litre at the left to a tenth of a micromole at the right. The curve starts at 1 percent, "
            "passes 50 percent at 0.19 millimole per litre, and reaches 99 percent at 1 micromole per litre.")
def dilution(c):
    page(c, FULL, 2.8)
    assert f"{K:.1e}" == "9.4e-05" and round(100 * share(1)) == 1 and round(100 * share(1e-6)) == 99 and abs(share(2 * K) - 0.5) < 1e-9
    p = Plot(c, (1.6, 1.3, 13.0, 6.1), (1, 1e-7), (0, 100), logx=True)
    p.axes([10.0**-k for k in range(8)], range(0, 101, 25), "fructose 1,6-bisphosphate at the start, mol/L", "share that is cut, \\%", grid=True)
    xs = np.logspace(0, -7, 200)
    p.points(xs, [100 * share(x) for x in xs], GIBBS, 2.4)
    p.dots((1, 2 * K, 1e-6), (100 * share(1), 50, 100 * share(1e-6)), 2.4, GIBBS)
    c.text((p.u(1) + 0.12, p.v(100 * share(1)) + 0.32), "1 in 100", pos="right", gap=0, color=GIBBS)
    c.text((p.u(2 * K) + 0.22, p.v(50)), "one half, at 0.19 mmol/L", pos="right", gap=0, color=GIBBS)
    c.text((p.u(1e-6), p.v(100 * share(1e-6)) - 0.38), "99 in 100", pos="center", gap=0, color=GIBBS)
    words(c, 2.9, 4.6, "thick", GREY)
    words(c, 11.9, 2.1, "thin", GREY)


@figure("b2-05-check-step-six", size=(NARROW, 2.5), kind="graph",
        alt="Gas that has come against time, an invented curve. It rises fast, bends over and becomes nearly flat. At an arrow something is added, and the curve rises fast again and bends over later.")
def check_six(c):
    page(c, NARROW, 2.5)
    p = Plot(c, (1.2, 0.85, 12.2, 5.6), (0, 10), (0, 10))
    p.axes((), (), "time", "gas")
    t = np.linspace(0, 10, 300)

    def gas(x):
        return 3.6 * (1 - math.exp(-x / 1.1)) + 0.05 * x + (4.6 * (1 - math.exp(-(x - 5) / 1.2)) if x > 5 else 0)

    p.points(t, [gas(x) for x in t], CARBON, 2.4)
    y = gas(5)
    c.arrow(p.at(5, y + 3.3), p.at(5, y + 0.45), color=ELECTRON, width=2.0)
    p.text(5, y + 4.0, "something is added", ELECTRON)
