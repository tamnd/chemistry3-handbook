"""F5, Chapter 9, Section 3: the tangent that leads below zero, the ladder of powers of ten, and the walk with short steps."""

import math

from _f5_09 import AMOUNTS, BAD, CHOSEN, FINE, GOOD, LOST, MISSES, PAPER, RAW, STRUT, TEX, Plot, box, code, cross, end, nice, page, power, say, table, tint, walk

from chb.figlib import FULL, figure

T = -3e-7                                                    # total of H+ after 0.3 umol/L of NaOH
EXACT = (T + math.sqrt(T * T + 4e-14)) / 2
assert abs(EXACT - 3.03e-8) < 1e-10 and abs(math.log10(EXACT) + 7.5189) < 1e-4


@figure("f5-09-below-zero", size=(FULL * 0.9, 2.75), kind="graph",
        alt="A curve against the amount of H plus from minus 1 to 2.2 in units of ten to the minus 7 mol/L. The left part below zero is tinted and called forbidden. The curve crosses zero at 0.30. At the guess 1.0 the balance is 3 too high, and the tangent there crosses zero at minus 0.5, in the forbidden part.")
def below_zero(c):
    page(c, FULL * 0.9, 2.75)
    p = Plot(c, (1.3, 1.25, 11.8, 6.1), (-1.0, 2.2), (-5.5, 6.5))
    u0, _ = p.at(-1.0, 0)
    u1, y0 = p.at(0, 0)
    box(c, u0, 1.25, u1, 6.1, tint(BAD, 0.9))
    c.text(((u0 + u1) / 2, 5.6), STRUT + "forbidden", color=BAD)
    c.text(((u0 + u1) / 2, 5.13), STRUT + "less than nothing", size=FINE, color=BAD)
    p.axes((-1, -0.5, 0, 0.5, 1, 1.5, 2), (-4, -2, 0, 2, 4, 6), r"amount of $\mathrm{H^+}$ in $10^{-7}$ mol/L", r"too much of $\mathrm{H^+}$, in $10^{-7}$ mol/L", fx=lambda v: f"${v:g}$", fy=lambda v: f"${v:g}$")
    c.segment((1.3, y0), (11.8, y0), color="ink", width=0.8)
    c.segment((u1, 1.25), (u1, 6.1), color="ink", width=0.8)

    def f(h):
        return h - 1 / h + 3
    lo = (-8.5 + math.sqrt(8.5 ** 2 + 4)) / 2                # f = -5.5
    hs = [lo + (2.2 - lo) * k / 120 for k in range(121)]
    p.line([(h, f(h)) for h in hs], color=CHOSEN, width=2.0)
    p.line([(-1.0, 3 + 2 * -2.0), (2.2, 3 + 2 * 1.2)], color=LOST, width=1.5, dash="dashed")
    p.dots([(1, 3)], r=2.4, color="ink")
    p.dots([(-0.5, 0)], r=2.4, color=LOST)
    p.dots([(EXACT * 1e7, 0)], r=2.4, color=GOOD)
    u, v = p.at(1, 3)
    c.segment((u, y0), (u, v), color="muted", width=0.9, dash="dotted")
    say(c, u + 0.2, v - 0.3, "the guess")
    u, v = p.at(EXACT * 1e7, 0)
    say(c, u + 0.35, v - 0.4, "the answer, 0.30", color=GOOD)
    u, v = p.at(-0.5, 0)
    c.text((u, v + 0.5), STRUT + "next guess", color=LOST)
    c.text((u, v + 0.95), STRUT + "$-0.5$", color=LOST)
    u, v = p.at(1.72, 4.44)
    c.text((u, v + 0.48), STRUT + "tangent", color=LOST)


@figure("f5-09-powers-as-a-ladder", size=(FULL * 0.8, 3.3), kind="drawing",
        alt="A ladder with nine rungs, from ten to the minus 2 mol/L at the top to ten to the minus 10. At their heights stand amounts of the well water: hydrogencarbonate and calcium a little below ten to the minus 2, carbon dioxide, HPO4 two minus, ammonia, OH minus, H plus and at the bottom phosphoric acid. An arrow below says that it goes on and never reaches zero.")
def ladder(c):
    page(c, FULL * 0.8, 3.3)
    x0, x1, top, step = 2.3, 4.3, 7.75, 0.77

    def at(m):
        return top - step * (-2 - math.log10(m))
    for x in (x0, x1):
        c.segment((x, 1.0), (x, 8.1), color="ink", width=2.2)
        c.segment((x, 1.0), (x, 0.55), color="ink", width=2.2, dash="dotted")
    for k in range(9):
        y = top - step * k
        c.segment((x0, y), (x1, y), color="ink", width=1.6)
        end(c, x0 - 0.2, y, power(-2 - k))
    end(c, x0 - 0.2, 0.55, "mol/L", size=FINE, color=RAW)
    for name, push in (("HCO3-", 0.12), ("Ca+2", -0.12), ("CO2", 0), ("HPO4-2", 0), ("NH3", 0), ("OH-", 0), ("H+", 0), ("H3PO4", 0)):
        y = at(AMOUNTS[name] / 1000)
        c.point((x1 + 0.35, y), color=CHOSEN, r=2.2)
        say(c, x1 + 0.65, y + push * 1.3, nice(TEX[name]), color=CHOSEN)
    c.arrow((8.0, 6.2), (8.0, 5.45), color="ink", width=1.8)
    say(c, 8.25, 5.95, "one rung down:")
    say(c, 8.25, 5.5, "a tenth of it")
    c.arrow((3.3, 0.95), (3.3, 0.2), color=GOOD, width=1.8)
    say(c, 4.75, 0.45, "it goes on, and zero never comes", color=GOOD)


@figure("f5-09-log-is-safe", size=(FULL * 0.9, 2.65), kind="graph",
        alt="The same balance against the logarithm of the amount of H plus, from minus 8.2 to minus 6.6. The curve rises from below zero and crosses it at minus 7.52. The tangent at the guess minus 7 crosses zero at minus 7.65, close to the answer.")
def log_safe(c):
    page(c, FULL * 0.9, 2.65)
    p = Plot(c, (1.3, 1.25, 11.8, 5.85), (-8.2, -6.6), (-13, 6))

    def f(x):
        return 10 ** (x + 7) - 10 ** (-7 - x) + 3
    slope = math.log(10) * 2
    root = -7 - 3 / slope
    assert abs(root + 7.6514) < 1e-4
    p.axes((-8.2, -8, -7.8, -7.6, -7.4, -7.2, -7, -6.8, -6.6), (-10, -5, 0, 5), r"logarithm $x$ of the amount of $\mathrm{H^+}$", r"too much of $\mathrm{H^+}$, in $10^{-7}$ mol/L", fx=lambda v: f"${v:.1f}$", fy=lambda v: f"${v:g}$")
    _, y0 = p.at(0, 0)
    c.segment((1.3, y0), (11.8, y0), color="ink", width=0.8)
    xs = [-8.2 + 1.6 * k / 120 for k in range(121)]
    p.line([(x, f(x)) for x in xs if -13 <= f(x) <= 6], color=CHOSEN, width=2.0)
    p.line([(-8.2, 3 - 1.2 * slope), (-6.6, 3 + 0.4 * slope)], color=LOST, width=1.5, dash="dashed")
    p.dots([(-7, 3)], r=2.4, color="ink")
    p.dots([(root, 0)], r=2.4, color=LOST)
    p.dots([(math.log10(EXACT), 0)], r=2.4, color=GOOD)
    u, v = p.at(-7, 3)
    say(c, u + 0.1, v - 0.45, "the guess")
    u, v = p.at(root, 0)
    c.text((u - 0.1, v + 0.45), STRUT + "next guess $-7.65$", color=LOST)
    u, v = p.at(math.log10(EXACT), 0)
    say(c, u + 0.15, v - 0.45, "the answer, $-7.52$", color=GOOD)
    u, v = p.at(-7.55, -9.5)
    say(c, u, v, "no place on this axis is forbidden", color=GOOD)


def paper_steps():
    rows, x = [], -3.0
    for _ in range(2):
        h, a = 10 ** x, 10 ** (4.757 + 2 * x)
        f = h + a - 0.10
        s = math.log(10) * (h + 2 * a)
        rows.append((x, h, a, f, s, -f / s))
        x = round(x - f / s, 3)
    return rows, x


@figure("f5-09-one-step-on-paper", size=(FULL, 1.7), kind="drawing",
        alt="A table with two rows for the acetic acid. First guess minus 3: H plus 0.00100, HAc 0.0571, the sum misses by minus 0.0419, slope 0.265, step plus 0.158. Second guess minus 2.842: 0.00144, 0.1183, plus 0.0197, 0.548, minus 0.036. The new guess is minus 2.878.")
def on_paper(c):
    page(c, FULL, 1.7)
    rows, last = paper_steps()
    assert rows[1][0] == -2.842 and abs(last + 2.878) < 5e-4 and abs(rows[0][3] + 0.04185) < 2e-5 and abs(rows[1][4] - 0.548) < 1e-3
    cells = [["guess $x$", nice("H^+"), "HAc", "miss", "slope", "step"]]
    for x, h, a, f, s, d in rows:
        cells.append([f"${x:.3f}$", f"{h:.5f}", f"{a:.4f}", f"${f:+.4f}$", f"{s:.3f}", f"${d:+.3f}$"])
    cells.append([f"${last:.3f}$", "", "", "", "", ""])
    widths = [2.2, 2.2, 2.2, 2.2, 2.2, 2.2]
    y, step = 4.15, 0.68
    table(c, 0.13, y, widths, cells, step=step, inks={(1, 5): LOST, (2, 5): LOST, (3, 0): GOOD})
    for k in range(2):
        v = y - step * (k + 2)
        c.path([(12.0, v + 0.1), (12.0, v), (1.9, v), (1.9, v - 0.12)], color=LOST, width=0.9, dash="dotted")
    c.text((6.73, 0.95), STRUT + r"guess $\rightarrow$ amounts $\rightarrow$ miss $=$ sum ${}- 0.10$ $\rightarrow$ step $= -$ miss / slope $\rightarrow$ new guess")
    c.text((6.73, 0.35), STRUT + "amounts in mol/L", size=FINE, color=RAW)


@figure("f5-09-cap-the-step", size=(FULL, 2.9), kind="graph",
        alt="The largest miss of the totals after each step, on a logarithmic axis from 1 down to ten to the minus 9. With the longest step a half the curve arrives after 17 steps, with 1 after 14, with 2 after 13 and with 5 after 16. The curve with no rule ends after the start with a cross: lost.")
def cap_step(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.45, 1.25, 9.6, 6.55), (0, 18), (-9.4, 1.6))
    p.axes(range(0, 19, 2), range(-9, 1, 3), "step", "largest miss, as a share", fy=lambda v: "1" if v == 0 else power(v), grid=True)
    ends = {}
    for cap, colour, dash, width in ((0.5, RAW, "dashed", 1.4), (2.0, GOOD, "dotted", 1.8), (5.0, LOST, "dashed", 1.4), (1.0, CHOSEN, "solid", 2.2)):
        _, _, m = walk(cap=cap)
        ends[cap] = len(m) - 1
        points = [(k, math.log10(v)) for k, v in enumerate(m)]
        cut = [q for q in points if q[1] >= -9.4]
        assert max(q[1] for q in points) < 0.01, (cap, max(q[1] for q in points))
        if len(cut) < len(points):
            a, b = cut[-1], points[len(cut)]
            t = (-9.4 - a[1]) / (b[1] - a[1])
            cut.append((a[0] + t, -9.4))
        p.line(cut, color=colour, width=width, dash=dash)
        if cap == 1.0:
            p.dots(cut[:-1], r=1.5, color=colour)
    assert ends == {0.5: 17, 1.0: 14, 2.0: 13, 5.0: 16}
    u, v = p.at(0, 1.0)
    cross(c, u + 0.35, v, color=BAD)
    say(c, u + 0.7, v, "no rule: lost in the first step", color=BAD)
    say(c, 9.95, 6.2, "longest step,", color=RAW)
    say(c, 9.95, 5.75, "in powers of ten", color=RAW)
    for k, (cap, colour, dash, words) in enumerate(((0.5, RAW, "dashed", "a half"), (1.0, CHOSEN, "solid", "one"), (2.0, GOOD, "dotted", "two"), (5.0, LOST, "dashed", "five"))):
        y = 5.0 - 0.62 * k
        c.segment((9.95, y), (10.75, y), color=colour, width=2.0, dash=dash)
        say(c, 10.95, y, f"{words}: {ends[cap]}", color=colour)
    say(c, 9.95, 2.45, "steps to the end", size=FINE, color=RAW)


@figure("f5-09-code-of-the-balances", size=(FULL, 2.15), kind="drawing",
        alt="Five lines of the program, and beside each what it is in chemistry: start with minus the total; for each species with its amount; for each stone; add how often the stone is in it times the amount; and the slope, how fast the count grows when a logarithm grows.")
def code_balances(c):
    page(c, FULL, 2.15)
    program = ["tooMuch[j] = -total", "for i, c := range t.amounts(x) {", "tooMuch[j] + row[j]*c", "math.Ln10*row[j]*row[k]*c"]
    y, step = 5.2, 1.18
    notes = (("the total is wanted,", "so begin with minus the total"), ("go through all species;", "c is the amount of one of them"), ("add its stones: how often", "it has the stone, times c"), ("the slope: how fast this grows", "if a logarithm grows"))
    for k, words in enumerate(program):
        v = y - step * k
        code(c, 0.1, v, [words], 6.75, step=0.55, fill=PAPER)
        c.arrow((6.95, v - 0.4), (7.6, v - 0.4), color=CHOSEN, width=1.3)
        say(c, 7.8, v - 0.18, notes[k][0])
        say(c, 7.8, v - 0.63, notes[k][1])


@figure("f5-09-twelve-steps", size=(FULL * 0.9, 2.65), kind="graph",
        alt="The largest miss of the five totals after each of 14 steps, on a logarithmic axis. For nine steps it stays between 1 and one third. Then it falls: 0.11, 0.011, one in ten thousand, one in a hundred million, and nothing that a computer can see.")
def fourteen(c):
    page(c, FULL * 0.9, 2.65)
    p = Plot(c, (1.45, 1.25, 11.8, 5.85), (0, 14.4), (-16, 0.8))
    p.axes(range(0, 15), (0, -4, -8, -12, -16), "step", "largest miss, as a share", fy=lambda v: "1" if v == 0 else power(v), grid=True)
    pts = [(k, max(math.log10(m), -15.0)) for k, m in enumerate(MISSES)]
    assert abs(MISSES[9] - 0.351) < 1e-3 and abs(MISSES[13] - 1.33e-8) < 1e-10 and MISSES[14] < 1e-13
    p.line(pts, color=CHOSEN, width=1.2, dash="dotted")
    p.dots(pts, r=2.2, color=CHOSEN)
    u, v = p.at(4.5, 0)
    c.text((u, v - 0.55), STRUT + "it climbs, one rung for each step", color=RAW)
    for k, words in ((10, "0.11"), (11, "0.011"), (12, "0.0001"), (13, power(-8)), (14, "a rounding error is left")):
        u, v = p.at(*pts[k])
        end(c, u - 0.15, v - (0.33 if k < 14 else 0.05), words, size=FINE)
    u, v = p.at(6.9, -9)
    c.text((u - 1.6, v), STRUT + "twice as many right digits", color=GOOD)
    c.text((u - 1.6, v - 0.45), STRUT + "with each step", color=GOOD)


@figure("f5-09-check-step", size=(FULL * 0.9, 2.1), kind="drawing",
        alt="A ladder of powers of ten lying on its side, from ten to the minus 9 to ten to the minus 2 mol/L. Step A goes from ten to the minus 7 up to about ten to the minus 4.6. Step B goes from ten to the minus 5 down to ten to the minus 5.6. Step C goes from ten to the minus 3 down to ten to the minus 4.4.")
def check_step(c):
    page(c, FULL * 0.9, 2.1)
    x0, u = 1.0, 1.48
    for v in (0.95, 1.75):
        c.segment((x0 - 0.4, v), (x0 + 7 * u + 0.4, v), color="ink", width=2.0)
    for k in range(8):
        x = x0 + u * k
        c.segment((x, 0.95), (x, 1.75), color="ink", width=1.5)
        c.text((x, 0.6), STRUT + power(k - 9))
    c.text((x0 + 3.5 * u, 0.15), STRUT + "mol/L", size=FINE, color=RAW)
    for name, a, d, y in (("A", -7, 2.4, 2.6), ("B", -5, -0.6, 3.5), ("C", -3, -1.4, 4.4)):
        xa, xb = x0 + u * (a + 9), x0 + u * (a + d + 9)
        c.point((xa, y), color="ink", r=2.2)
        c.arrow((xa, y), (xb, y), color=CHOSEN, width=2.2)
        c.segment((xa, 1.75), (xa, y), color="light", width=0.8, dash="dotted")
        c.segment((xb, 1.75), (xb, y), color="light", width=0.8, dash="dotted")
        c.text((xa + (0.35 if d < 0 else -0.35), y), STRUT + name)
        c.text(((xa + xb) / 2, y + 0.35), STRUT + f"${d:+.1f}$", size=FINE)
