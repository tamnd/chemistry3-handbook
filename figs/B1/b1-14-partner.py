"""B1, Chapter 14, Section 2: a step that goes up and its partner, the books of the sum, a shared piece, and the ten steps from glucose to pyruvate."""

import math

from _b1 import PROTEIN, blob, cross, page, tint
from _b1_14 import ATP, COLD, GREY, HOT, SUGAR, Frame, bar, coin, hexagon, minus, rows, say
from chb.figlib import FULL, figure

COLOURS = "real"
STEP = 13.8                                                # kJ/mol, glucose and phosphate, 25 °C and pH 7
SUM = STEP + ATP
assert round(SUM, 1) == -16.7
TEN = ((-16.7, -34), (1.67, -2.9), (-14.2, -19), (23.9, -0.23), (7.56, 2.4), (6.30, -1.29), (-18.9, 0.09), (4.4, 0.83), (1.8, 1.1), (-31.7, -23.0))


def sign(v):
    return ("$+$" if v > 0 else "$-$") + f"{abs(v):g}"


@figure("b1-14-hill-with-a-partner", size=(0.95 * FULL, 3.15), kind="graph",
        alt="Levels of Gibbs energy. Left, apart: glucose and phosphate go up by 13.8 kilojoules per mole to glucose phosphate, and ATP with water goes down by 30.5 to ADP and "
            "phosphate. Right, together: glucose and ATP go down by 16.7 to glucose phosphate and ADP.")
def hill(c):
    w = 0.95 * FULL
    page(c, w, 3.15)
    zero, u = 5.0, 0.115
    say(c, 4.0, 7.6, "apart", "mutedtext")
    say(c, 10.7, 7.6, "together", "mutedtext")
    c.segment((8.3, 0.4), (8.3, 7.4), color="light", width=0.8)

    def pair(x, d, a, b, colour, wide=1.45):
        y = zero + u * d
        c.segment((x, zero), (x + wide, zero), color="ink", width=2.0)
        c.segment((x + wide + 0.35, y), (x + 2 * wide + 0.35, y), color="ink", width=2.0)
        c.segment((x + wide, zero), (x + wide + 0.35, zero), color="muted", width=0.6, dash="dashed")
        c.arrow((x + wide + 0.17, zero), (x + wide + 0.17, y), color=colour, width=2.2)
        rows(c, x + wide / 2, zero + (0.52 if d < 0 else -0.5), a)
        rows(c, x + 1.5 * wide + 0.35, y + (0.5 if d > 0 else -0.5), b)
        say(c, x + wide + 0.17 + (0.15 if d < 0 else -0.15), y - 0.0 + (0.55 if d < 0 else -0.5), sign(d), colour, "right" if d < 0 else "left")

    pair(0.25, STEP, ["glucose", "$+$ phosphate"], ["glucose", "phosphate"], HOT)
    pair(4.3, ATP, ["ATP", "$+$ water"], ["ADP", "$+$ phosphate"], PROTEIN)
    pair(9.0, SUM, ["glucose", "$+$ ATP"], ["glucose phosphate", "$+$ ADP"], PROTEIN)
    say(c, 0.25, 0.55, "standard values in kJ/mol", "mutedtext", "right")


@figure("b1-14-joined-constant", size=(0.9 * FULL, 2.5), kind="graph",
        alt="Two scales, one above the other. The upper one is the standard Gibbs energy from plus 20 to minus 35 kilojoules per mole. An arrow goes to plus 13.8, and a "
            "longer one from there by minus 30.5 to minus 16.7. The lower scale has the constants for the same places: 0.0038, then times 220,000, then 840.")
def joined(c):
    w = 0.9 * FULL
    page(c, w, 2.5)
    x0, x1 = 0.6, w * 2.54 - 0.6

    def at(g):
        return x0 + (20 - g) / 55 * (x1 - x0)

    y1, y2 = 3.2, 1.55
    c.segment((x0, y1), (x1, y1), color="ink", width=0.9)
    c.segment((x0, y2), (x1, y2), color="ink", width=0.9)
    for g in range(20, -36, -10):
        c.segment((at(g), y1), (at(g), y1 - 0.1), color="ink", width=0.8)
        say(c, at(g), y1 - 0.32, minus(g) if g <= 0 else f"$+${g}")
    ten = COLD * math.log(10)
    assert round(ten, 1) == 5.7
    for n in range(-3, 7):
        x = at(-n * ten)
        c.segment((x, y2), (x, y2 - 0.1), color="ink", width=0.8)
        say(c, x, y2 - 0.35, f"$10^{{{n}}}$" if n not in (0, 1) else ("1", "10")[n])
    say(c, x0 - 0.3, 6.0, "energies are added", "mutedtext", "right")
    c.arrow((at(0), 5.1), (at(STEP), 5.1), color=HOT, width=2.4)
    say(c, (at(0) + at(STEP)) / 2, 5.45, "$+$13.8", HOT)
    c.arrow((at(STEP), 4.35), (at(SUM), 4.35), color=PROTEIN, width=2.4)
    say(c, (at(STEP) + at(SUM)) / 2 + 0.6, 4.68, "$-$30.5", PROTEIN)
    for g, y in ((0, 5.1), (STEP, 5.1), (SUM, 4.35)):
        c.segment((at(g), y2), (at(g), y), color="muted", width=0.6, dash="dashed")
    say(c, at(SUM) + 0.15, 4.35, "$-$16.7", "ink", "right")
    k = [math.exp(-g / COLD) for g in (STEP, ATP, SUM)]
    assert abs(k[0] * k[1] / k[2] - 1) < 1e-9 and 838 < k[2] < 845 and 0.0038 < k[0] < 0.0039
    for g, t in ((STEP, "$K$ = 0.0038"), (SUM, "$K$ = 840")):
        c.point((at(g), y2), color="ink", r=2.6)
        say(c, at(g) + 0.12, y2 + 0.3, t, "ink", "right")
    say(c, (at(STEP) + at(SUM)) / 2 + 0.8, y2 + 0.3, "times 220,000", PROTEIN)
    say(c, x0 - 0.3, 0.45, "constants are multiplied", "mutedtext", "right")


@figure("b1-14-not-by-heat", size=(FULL, 2.75), kind="mechanism",
        alt="Left: ATP gives its last phosphate to water, and wavy lines of heat go out. Beside it, glucose and a free phosphate, and nothing happens; a red cross stands on the arrow between "
            "the two reactions. Right: an enzyme holds glucose and ATP side by side, and an arrow leads the last phosphate from ATP to the glucose.")
def heat(c):
    page(c, FULL, 2.75)
    say(c, 3.3, 6.6, "side by side", "mutedtext")
    say(c, 10.2, 6.6, "joined", "mutedtext")
    c.segment((6.75, 0.4), (6.75, 6.3), color="light", width=0.8)
    coin(c, 0.55, 5.2, 3)
    say(c, 2.95, 5.2, "$+$ water", "ink", "right")
    c.arrow((1.6, 4.75), (1.6, 3.95), color="ink", width=1.4)
    coin(c, 0.55, 3.4, 2)
    say(c, 2.05, 3.4, "$+$", "ink", "right")
    coin(c, 2.85, 3.4, 1, base=False)
    for k in range(3):
        x = 3.75 + 0.32 * k
        c.path([(x + 0.09 * math.sin(6 * t), 3.6 + 1.1 * t) for t in [i / 24 for i in range(25)]], color=HOT, width=1.3)
    say(c, 5.0, 4.15, "heat", HOT, "right")
    hexagon(c, 1.1, 1.75, 0.42)
    say(c, 1.1, 0.85, "glucose")
    say(c, 1.75, 1.75, "$+$")
    coin(c, 2.35, 1.75, 1, base=False)
    c.arrow((2.95, 1.75), (4.0, 1.75), color=GREY, width=1.4, dash="dashed")
    cross(c, 3.4, 1.75, 0.24, width=2.4)
    say(c, 4.15, 1.75, "nothing", "ink", "right")
    # the enzyme
    blob(c, 10.05, 3.2, 2.8, seed=6, colour=PROTEIN, k=0.82, rough=0.05)
    c.polygon([(8.05 + 4.0 * u, 3.4 + 1.2 * v) for u, v in ((0, 0.4), (0.12, 1), (0.88, 1), (1, 0.4), (1, -0.4), (0.88, -1), (0.12, -1), (0, -0.4))], fill="white", color=PROTEIN, width=1.0)
    hexagon(c, 8.75, 3.35, 0.42)
    coin(c, 11.62, 3.35, 3, left=True)
    c.path([(9.8 + 0.42 * math.cos(math.radians(t)), 3.75 + 0.42 * math.sin(math.radians(t))) for t in range(15, 150, 5)], color=HOT, width=1.8)
    c.arrow((9.44, 3.96), (9.25, 3.62), color=HOT, width=1.8)
    say(c, 10.05, 1.5, "enzyme", PROTEIN)
    say(c, 8.9, 2.65, "glucose")


@figure("b1-14-ten-steps-twice", size=(FULL, 3.2), kind="graph",
        alt="Bars for the ten steps, two for each, in kilojoules per mole. Standard: -16.7, 1.67, -14.2, 23.9, 7.56, 6.3, -18.9, 4.4, 1.8, -31.7. In a red blood cell: -34, -2.9, -19, -0.23, "
            "2.4, -1.29, 0.09, 0.83, 1.1, -23. Only the steps 1, 3 and 10 have long dark bars.")
def ten(c):
    page(c, FULL, 3.2)
    at = Frame(c, (1.35, 1.2, 13.2, 7.0), (0.4, 10.6), (-40, 30), (), range(-40, 31, 10), "", "kJ/mol", plus=True)
    dark = "#7C2D12"
    zero = at(0, 0)[1]
    c.segment((1.35, zero), (13.2, zero), color="ink", width=1.0)
    for i, (std, real) in enumerate(TEN, 1):
        x = at(i, 0)[0]
        for d, v, fill, edge in ((-0.36, std, tint(SUGAR, 0.75), "#D6A08C"), (0.02, real, dark, dark)):
            y = at(i, v)[1]
            h = y - zero
            if abs(h) < 0.05:
                h = 0.05 if h > 0 else -0.05
            bar(c, x + d, zero, 0.34, h, edge, fill, 0.8)
        say(c, x, 0.85, f"{i}")
    say(c, 7.3, 0.35, "step", "mutedtext")
    bar(c, 4.9, 2.6, 0.34, 0.3, "#D6A08C", tint(SUGAR, 0.75))
    say(c, 5.4, 2.75, "standard, 1 mol/L", "ink", "right")
    bar(c, 4.9, 2.05, 0.34, 0.3, dark, dark)
    say(c, 5.4, 2.2, "in a red blood cell", "ink", "right")


@figure("b1-14-check-join", size=(0.9 * FULL, 2.7), kind="graph",
        alt="Four bars in kilojoules per mole. Step P plus 12, step Q plus 28, step R plus 41, and the step of ATP minus 30.5.")
def check(c):
    page(c, 0.9 * FULL, 2.7)
    at = Frame(c, (1.4, 0.7, 11.8, 6.0), (0, 4), (-40, 50), (), range(-40, 51, 20), "", "standard value, kJ/mol", plus=True)
    zero = at(0, 0)[1]
    c.segment((1.4, zero), (11.8, zero), color="ink", width=1.0)
    for k, (name, v, colour) in enumerate((("P", 12, SUGAR), ("Q", 28, SUGAR), ("R", 41, SUGAR), ("ATP", ATP, PROTEIN))):
        x, y = at(k + 0.5, v)
        bar(c, x - 0.5, zero, 1.0, y - zero, colour, tint(colour, 0.7))
        say(c, x, y + (0.28 if v > 0 else -0.28), sign(v))
        say(c, x, zero + (-0.32 if v > 0 else 0.32), name if v < 0 else f"step {name}")



