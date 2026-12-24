"""F5, Chapter 8, Section 5: twenty-four reactions of clean air."""

from pathlib import Path

from _f5_08 import (
    AIR,
    BAD,
    CHOSEN,
    FINE,
    GOOD,
    LOST,
    RAW,
    ROOT,
    Axes,
    Net,
    box,
    card,
    cross,
    day,
    functools,
    high,
    marks,
    np,
    num,
    page,
    powers,
    row,
    say,
    tint,
    whole_day,
)
from chb.figlib import FULL, figure

STEPS = [line for line in Path(ROOT, "data/F5/clean-air-24/extract/steps.txt").read_text().splitlines() if line and line[0] != "#"]
NOON = 144                                                 # the row of whole_day for 12 h


def at(name):
    return AIR.names.index(name)


def sub(name):
    """HO2 as TeX with a small 2."""
    return "".join(rf"$_{ch}$" if ch.isdigit() else ("$^{*}$" if ch == "*" else ch) for ch in name)


@figure("f5-08-air-as-a-network", size=(FULL, 3.0), kind="drawing",
        alt="Traces of clean air as rounded boxes with arrows between them. Light takes ozone apart, and with water this gives HO. HO attacks CO, CH4 and HCHO. These paths lead to HO2 and CH3O2. NO turns HO2 back into HO and becomes NO2, and light gives NO back. H2O2, CH3OOH and HNO3 are the ends.")
def network(c):
    page(c, FULL, 3.0)
    spots = {"O3": (1.0, 6.3), "O*": (3.9, 6.3), "HO": (6.8, 6.3), "CO": (9.3, 4.75), "CH4": (9.6, 6.3), "HO2": (6.8, 3.6), "CH3O2": (11.6, 5.0), "HCHO": (11.6, 2.9),
             "NO": (2.6, 4.4), "NO2": (2.6, 2.4), "H2O2": (6.8, 1.1), "CH3OOH": (11.6, 1.1), "HNO3": (2.6, 0.9)}
    ends = {"H2O2", "CH3OOH", "HNO3"}
    light = {"O3", "NO2", "HCHO"}

    def link(p, q, words="", color=RAW, bend=0.0, off=(0, 0.28), **kw):
        (x0, y0), (x1, y1) = (spots[p] if isinstance(p, str) else p), (spots[q] if isinstance(q, str) else q)
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / n, dy / n

        def gap(ux, uy):
            return min(0.78 / abs(ux) if ux else 9, 0.33 / abs(uy) if uy else 9) + 0.06

        g = gap(ux, uy)
        s = (-uy * bend, ux * bend)
        a, b = (x0 + ux * g + s[0], y0 + uy * g + s[1]), (x1 - ux * g + s[0], y1 - uy * g + s[1])
        c.arrow(a, b, color=color, width=1.5, **kw)
        if words:
            c.text(((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]), "\\strut " + words, size=FINE, color=color)

    link("O3", "O*", "light", LOST)
    link("O*", "HO", sub("+ H2O"), CHOSEN)
    link("HO", "CO", "", CHOSEN)
    link("HO", "CH4", "", CHOSEN)
    link("CO", "HO2", "", CHOSEN)
    link("CH4", "CH3O2", "", CHOSEN)
    link("CH3O2", "HCHO", "+ NO", CHOSEN, off=(0.6, 0))
    link("HCHO", "HO2", "light", LOST, off=(0, 0.3))
    link("HO2", "HO", "+ NO", GOOD, bend=0.0, off=(-0.6, 0))
    link("NO", "NO2", "", GOOD, bend=0.25)
    link("NO2", "NO", "", LOST, bend=0.25)
    c.text((3.5, 3.4), "\\strut " + sub("HO2, O3"), size=FINE, color=GOOD)
    c.text((1.75, 3.4), "\\strut light", size=FINE, color=LOST)
    link("HO2", "H2O2", sub("+ HO2"), RAW, off=(0.75, 0))
    link("NO2", "HNO3", "+ HO", RAW, off=(0.6, 0))
    c.path([(12.4, 5.0), (12.85, 5.0), (12.85, 1.1), (12.5, 1.1)], color=RAW, width=1.5, arrow="->")
    for name, (x, y) in spots.items():
        color = RAW if name in ends else (LOST if name in light else CHOSEN)
        card(c, x - 0.78, y - 0.33, x + 0.78, y + 0.33, color=color, fill=tint(color, 0.85), width=1.1)
        c.text((x, y), "\\strut " + sub(name), size=FINE)


@figure("f5-08-one-day-in-the-air", size=(FULL, 2.5), kind="graph",
        alt="Four small plots of one computed day from midnight to midnight. HO is zero at night and has a peak of 7 million in a cubic centimetre near noon. HO2 has a peak of about 570 million near noon. NO jumps up in the morning, falls through the day and is gone at night. HCHO climbs in the morning and falls back slowly.")
def one_day(c):
    page(c, FULL, 2.5)
    t, y = whole_day()
    for k, (name, scale, top, words, ticks) in enumerate((("HO", 1e6, 8, "million", (0, 4, 8)), ("HO2", 1e6, 800, "million", (0, 400, 800)), ("NO", 1e6, 800, "million", (0, 400, 800)),
                                                          ("HCHO", 1e9, 8, "thousand million", (0, 4, 8)))):
        x0 = 0.85 + 3.3 * k
        up = [m for m in range(289) if high(t[m]) > 0]
        box(c, x0, 1.2, x0 + 2.3 * t[up[0]] / 24, 4.7, fill=tint(RAW, 0.8), color=tint(RAW, 0.8), width=0.1)
        box(c, x0 + 2.3 * t[up[-1]] / 24, 1.2, x0 + 2.3, 4.7, fill=tint(RAW, 0.8), color=tint(RAW, 0.8), width=0.1)
        a = Axes(c, (x0, 1.2, x0 + 2.3, 4.7), (0, 24), (0, top), marks((0, 12, 24)), marks(ticks), "", "")
        a.line(t, y[:, at(name)] / scale, color=(CHOSEN, GOOD, LOST, BAD)[k], width=1.8)
        c.text((x0 + 1.15, 5.95), "\\strut " + sub(name), color=(CHOSEN, GOOD, LOST, BAD)[k])
        c.text((x0 + 1.15, 5.45), "\\strut " + words, size=FINE)
    c.text((6.5, 0.35), r"\strut hour of the day; particles in 1 cm³; grey: night", size=FINE)


@figure("f5-08-twenty-powers-of-ten", size=(FULL, 2.4), kind="graph",
        alt="Nineteen substances of the list at noon on one axis with powers of ten, from 0.03 particles in a cubic centimetre for O star to 5 times 10 to the 18 for oxygen.")
def twenty(c):
    page(c, FULL, 2.4)
    y = whole_day()[1][NOON]
    x0, x1 = 0.6, 12.5

    def x(v):
        return x0 + (np.log10(v) + 2) / 21.5 * (x1 - x0)

    c.arrow((x0, 3.0), (x1 + 0.3, 3.0), width=1.1)
    for e in range(-1, 20, 4):
        c.segment((x(10.0**e), 3.0), (x(10.0**e), 2.88), width=0.9)
    for (v, words) in powers(-1, 19, 4):
        c.text((x(v), 0.35), "\\strut " + words, size=FINE)
        c.segment((x(v), 0.6), (x(v), 0.75), width=0.9)
    c.arrow((x0, 0.75), (x1 + 0.3, 0.75), width=0.9)
    c.text((6.5, 5.85), "\\strut particles in 1 cm³ of air at noon", size=FINE)
    levels = {"O*": 1, "H": 1, "CH3O": -1, "O": 1, "HO": 1, "NO": 1, "CH3O2": -1, "HO2": 2, "NO2": -2, "HNO3": 3, "HCHO": -1, "H2O2": 1, "CO2": -2, "O3": 2, "CO": -1, "H2": 1, "CH4": -1, "H2O": 1, "O2": -1}
    for name, level in levels.items():
        v = y[at(name)]
        px, py = x(v), 3.0 + 0.68 * level
        tx = px + {"NO": -0.3, "CH3O2": -0.45, "HCHO": 0.05}.get(name, 0)
        c.segment((px, 3.0), (tx, py - (0.22 if level > 0 else -0.22)), color=RAW, width=0.6)
        c.circle((px, 3.0), 0.08, color=CHOSEN, fill=CHOSEN, width=0.8)
        c.text((tx, py), "\\strut " + sub(name), size=FINE)


@functools.lru_cache(None)
def weighed():
    """The change at noon in percent when one constant after the other is 10 percent larger."""
    base, out = day(hours=12)[1][-1], []
    for j in range(len(STEPS)):
        lines = list(STEPS)
        words = lines[j].split(" ; ")
        numbers = words[1].split()
        k = 1 if numbers[0] == "sun" else 0
        numbers[k] = repr(float(numbers[k]) * 1.1)
        lines[j] = words[0] + " ; " + " ".join(numbers)
        out.append(100 * (day(Net(lines), hours=12)[1][-1] / base - 1))
    return np.array(out)


@figure("f5-08-which-step-matters", size=(FULL, 2.5), kind="graph",
        alt="A bar for each of the 24 steps: the change of HO at noon in percent when the constant of this step is 10 percent larger. Step 1 gives plus 5.7, step 8 plus 5.3, steps 6, 11 and 12 about minus 3.6, and many steps give nothing. Step 1 is marked. In the interactive version you choose the step.")
def which_step(c):
    page(c, FULL, 2.5)
    w = weighed()
    a = Axes(c, (1.2, 0.95, 12.6, 4.9), (0.2, 24.8), (-5, 6.6), (), marks((-4, -2, 0, 2, 4, 6)), "", "change of HO at noon, in percent")
    p = a(0.2, 0)
    c.segment(p, (12.6, p[1]), color=RAW, width=0.9)
    for j in range(24):
        v = w[j][at("HO")]
        q, r = a(j + 0.66, 0), a(j + 1.34, v)
        color = LOST if j == 0 else CHOSEN
        box(c, q[0], min(q[1], r[1]), r[0], max(q[1], r[1], q[1] + 0.02), fill=color, color=color, width=0.3)
        if (j + 1) % 2 or j == 23:
            c.text(((q[0] + r[0]) / 2, 0.55), f"\\strut {j + 1}", size=FINE, color=color if j == 0 else "ink")
    c.text((6.9, 0.1), "\\strut number of the step", size=FINE)
    say(c, 6.2, 5.65, r"step 1, O$_3 \rightarrow$ O$^{*}$ + O$_2$: " + num(w[0][at("HO")], 1) + " percent", color=LOST, size=FINE)


@figure("f5-08-model-knows-only-its-list", size=(FULL, 2.0), kind="drawing",
        alt="A sheet with lines of a list. Three lines are written. Between the second and the third is an empty place with a dashed edge, for a step that nobody wrote. An arrow leads from it to three sentences: the atoms still balance, the curves are still smooth, the program misses nothing.")
def only_list(c):
    page(c, FULL, 2.0)
    card(c, 0.3, 0.4, 7.4, 4.7, color="muted", fill="#F6F4EE")
    for y, words in ((4.05, "HO2 + O3 -> HO + O2 + O2"), (3.3, "HO2 + HO2 -> H2O2 + O2"), (1.05, "HO + NO2 -> HNO3")):
        row(c, 0.7, y, words, pitch=0.25)
    box(c, 0.6, 1.6, 7.0, 2.75, fill="white", color=BAD, width=1.4, dash="dashed")
    c.text((3.8, 2.17), "\\strut a step that nobody wrote", color=BAD, size=FINE)
    c.arrow((7.15, 2.17), (8.3, 2.17), color=BAD, width=1.5)
    for k, words in enumerate(("The atoms still balance.", "The curves are still smooth.", "The program misses nothing.")):
        say(c, 8.5, 2.85 - 0.65 * k, words, size=FINE)


@figure("f5-08-check-air", size=(FULL, 2.2), kind="graph",
        alt="For the check. Three curves of the computed day, each divided by its own greatest value. P is zero at night and has its peak at noon. Q jumps up in the early morning and then falls all day. R is above one half at all hours.")
def check_air(c):
    page(c, FULL, 2.2)
    t, y = whole_day()
    a = Axes(c, (2.2, 1.2, 10.8, 4.9), (0, 24), (0, 1.08), marks((0, 6, 12, 18, 24)), marks((0, 0.5, 1), 1), "hour of the day", "share of the greatest value")
    for name, color, dash, hour, dy, words in (("HO", CHOSEN, "solid", 12, -0.55, "P"), ("NO", LOST, "dashed", 6.3, 0.12, "Q"), ("HCHO", GOOD, "solid", 1.5, 0.28, "R")):
        v = y[:, at(name)] / y[:, at(name)].max()
        a.line(t, v, color=color, width=1.9, dash=dash)
        p = a(hour, float(np.interp(hour, t, v)))
        c.text((p[0] + (-0.35 if words == "Q" else 0), p[1] + dy), "\\strut " + words, color=color)


@functools.lru_cache(None)
def forgetful():
    """The day with a list in which step 18 forgets its NO2."""
    lines = [s.replace("CH3O2 + NO -> CH3O + NO2", "CH3O2 + NO -> CH3O") for s in STEPS]
    assert lines != STEPS
    net = Net(lines)
    t, y = day(net)
    return t, sum(y[:, net.names.index(n)] for n in ("NO", "NO2", "HNO3"))


@figure("f5-08-atoms-counted", size=(FULL, 2.2), kind="graph",
        alt="The nitrogen atoms in the traces through one computed day, in thousand millions in a cubic centimetre. With the balanced list the line stays at 2.43. With the list that forgets one NO2 it falls after sunrise, and from ten in the morning only 0.12 are left.")
def atoms(c):
    page(c, FULL, 2.2)
    t, y = whole_day()
    good = sum(y[:, at(n)] for n in ("NO", "NO2", "HNO3"))
    a = Axes(c, (1.4, 1.2, 9.0, 4.9), (0, 24), (0, 3), marks((0, 6, 12, 18, 24)), marks((0, 1, 2, 3)), "hour of the day", "N atoms in the traces, thousand million in 1 cm³")
    a.line(t, good / 1e9, color=GOOD, width=2.0)
    bad = forgetful()[1]
    a.line(t, bad / 1e9, color=BAD, width=2.0)
    p, q = a(24, good[-1] / 1e9), a(24, bad[-1] / 1e9)
    say(c, p[0] + 0.25, p[1], "each step balanced", color=GOOD, size=FINE)
    say(c, q[0] + 0.25, q[1] + 0.25, "one step forgets", color=BAD, size=FINE)
    say(c, q[0] + 0.25, q[1] - 0.2, r"its NO$_2$", color=BAD, size=FINE)
    cross(c, *a(12, float(np.interp(12, t, bad)) / 1e9), 0.13)
