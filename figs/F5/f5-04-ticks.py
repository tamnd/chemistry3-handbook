"""F5, Chapter 4, Section 2: ticks at round numbers, and the words at an axis."""

from _f5_04 import CHOSEN, FINE, GOOD, LOST, RAW, READINGS, SECONDS, STRUT, Axes, cross, marks, math, num, page, tick, ticks, tint

from chb.figlib import FULL, figure


@figure("f5-04-good-ticks", size=(FULL, 2.25), kind="graph",
        alt="The same twelve readings on two pairs of axes. On the left the ticks stand at 0, 7.3, 14.6 and so on, on the right at 0, 10, 20 and so on. One reading is blue, and a dashed line goes from it down to the time axis, at 35 seconds.")
def good(c):
    page(c, FULL, 2.25)
    for x0, step, digits, colour in ((0.9, 7.3, 1, LOST), (7.6, 10, 0, GOOD)):
        n = int(60 / step + 1e-9)
        a = Axes(c, (x0, 1.15, x0 + 5.2, 4.6), (0, 60), (0, 0.25), marks([k * step for k in range(n + 1)], digits), marks((0, 0.1, 0.2), 1), "time in s", "absorbance")
        for t, v in zip(SECONDS, READINGS):
            a.dot(t, v, open_=True, color=CHOSEN if t == 35 else RAW, r=0.09 if t == 35 else 0.06)
        p = a(35, READINGS[6])
        c.segment((p[0], p[1] - 0.12), (p[0], 1.15), color=colour, width=1.0, dash="dashed")
        c.text((x0 + 2.9, 5.35), STRUT + f"a step of {step}", size=FINE, color=colour)


@figure("f5-04-one-two-five", size=(FULL, 1.35), kind="drawing",
        alt="The steps 1, 2, 5, 10, 20, 50 and 100 on a line where equal distances are equal factors. From one step to the next the factor is 2, 2.5 and 2 again and again, so the steps have almost the same distance.")
def one_two_five(c):
    page(c, FULL, 1.35)
    steps = (1, 2, 5, 10, 20, 50, 100)
    x = [0.9 + 5.7 * math.log10(v) for v in steps]
    c.segment((x[0] - 0.4, 1.3), (x[-1] + 0.4, 1.3), width=1.1)
    for k, v in enumerate(steps):
        big = v in (1, 10, 100)
        c.circle((x[k], 1.3), 0.42, color=CHOSEN, width=1.3, fill=tint(CHOSEN, 0.55 if big else 0.85))
        c.text((x[k], 1.3), STRUT + str(v), size="" if v < 100 else FINE)
        if k:
            c.arrow((x[k - 1] + 0.2, 1.85), (x[k] - 0.2, 1.85), color=LOST, width=1.0)
            c.text(((x[k - 1] + x[k]) / 2, 2.2), rf"\strut $\times\,{v / steps[k - 1]:g}$", size=FINE, color=LOST)
    c.text((0.5, 3.0), STRUT + "Upwards go on with 200, 500, 1000, and downwards with 0.5, 0.2, 0.1.", pos="right", gap=0, size=FINE)
    c.text((x[3], 0.45), STRUT + "one round: a factor of 10", size=FINE, color=RAW)


@figure("f5-04-log-axis-ticks", size=(FULL, 1.5), kind="graph",
        alt="A logarithmic axis from 0.001 to 1. The long ticks are at 0.001, 0.01, 0.1 and 1 with the same distance between them. Between two of them stand short ticks at 2 and 5, and they are not in the middle. The pixels under the ticks are 60, 193, 327 and 460.")
def log_axis(c):
    page(c, FULL, 1.5)
    x0, x1, y = 0.7, 12.5, 2.0

    def at(v):
        return x0 + (math.log10(v) + 3) / 3 * (x1 - x0)

    c.segment((x0, y), (x1, y), width=1.2)
    for e in range(-3, 1):
        for k in (1, 2, 5):
            v = k * 10.0**e
            if v > 1.0001:
                continue
            big = k == 1
            c.segment((at(v), y), (at(v), y - (0.22 if big else 0.13)), width=1.3 if big else 0.9)
            c.text((at(v), y - 0.52), STRUT + f"{v:.{max(0, -e)}f}", size=FINE, color="ink" if big else RAW)
            if big:
                px = 60 + (e + 3) / 3 * 400
                c.text((at(v), 0.75), STRUT + f"pixel {px:.0f}", size=FINE, color=LOST)
    for e in range(-3, 0):
        a, b = at(10.0**e), at(10.0 ** (e + 1))
        c.arrow((a + 0.05, y + 0.4), (b - 0.05, y + 0.4), color=CHOSEN, width=1.1)
        c.text(((a + b) / 2, y + 0.78), r"\strut $\times\,10$", color=CHOSEN)
    c.text((x0, 3.35), STRUT + "concentration in mol/L", pos="right", gap=0, size=FINE)
    c.text((x1, 0.3), STRUT + "each factor of ten has the same length", pos="left", gap=0, size=FINE, color=RAW)


@figure("f5-04-unit-on-the-axis", size=(FULL, 2.0), kind="drawing",
        alt="Four ways to write the words at an axis where the tick 2 stands for 0.002 mole per litre. The word concentration alone has no unit. The words c times 10 to the 3, mole per litre, can be read as 0.002 and as 2000. "
            "The words c in millimole per litre can be read in only one way. The words c over millimole per litre are right for readers who know the rule.")
def unit(c):
    page(c, FULL, 2.0)
    cases = (("concentration", "2 of what?", 0), (r"$c \times 10^3$ (mol/L)", "0.002 or 2000 mol/L?", 0),
             ("$c$ in mmol/L", "2 mmol/L, one reading", 1), (r"$c$ / (mmol/L)", "good for those who know the rule", 1))
    for k, (words, says, good) in enumerate(cases):
        y = 4.35 - 1.1 * k
        c.segment((0.3, y), (4.9, y), width=1.1)
        for v in range(4):
            c.segment((0.5 + 1.35 * v, y), (0.5 + 1.35 * v, y - 0.11), width=0.9)
            c.text((0.5 + 1.35 * v, y - 0.36), STRUT + str(v), size=FINE, color="ink" if v == 2 else RAW)
        c.text((5.1, y - 0.1), STRUT + words, pos="right", gap=0)
        (tick if good else cross)(c, 9.4, y - 0.1, 0.13)
        c.text((9.7, y - 0.1), STRUT + says, pos="right", gap=0, size=FINE)


@figure("f5-04-check-ticks", size=(FULL, 2.0), kind="graph",
        alt="A range from 0.4 to 9.7 and three proposals for ticks. A has 0.40, 2.26, 4.12, 5.98, 7.84 and 9.70. B has 2, 4, 6 and 8. C has the nine numbers from 1 to 9.")
def check_ticks(c):
    page(c, FULL, 2.0)
    x0, x1 = 1.6, 12.6

    def at(v):
        return x0 + (v - 0.4) / 9.3 * (x1 - x0)

    assert ticks(0.4, 9.7, 6) == [2, 4, 6, 8]
    for name, y, values, digits in (("A", 4.0, [0.4 + 1.86 * k for k in range(6)], 2), ("B", 2.55, [2, 4, 6, 8], 0), ("C", 1.1, list(range(1, 10)), 0)):
        c.text((0.5, y), STRUT + r"\textbf{" + name + "}")
        c.segment((x0, y), (x1, y), color=CHOSEN, width=2.0)
        for x in (x0, x1):
            c.segment((x, y + 0.16), (x, y - 0.16), color=CHOSEN, width=2.0)
        for v in values:
            c.segment((at(v), y), (at(v), y - 0.2), width=1.0)
            c.text((at(v), y - 0.5), STRUT + num(v, digits), size=FINE)
    c.text((x0, 4.7), STRUT + "0.4", size=FINE, color=CHOSEN)
    c.text((x1, 4.7), STRUT + "9.7", size=FINE, color=CHOSEN)
