"""I2, Chapter 12, Section 3: fig:exg-clock, fig:exg-barriers, fig:exg-charge-size, fig:exg-nanosecond, fig:exg-check-time, and the sheet of the
data lab, fig:exg-sheet."""

import math

from _i2 import METAL, STRUT, page
from _i2_10 import Frame
from _i2_12 import DAY, NINE, WATER, YEAR, barrier, name, stay
from _i2_12_draw import KNOWN, THREE_PLUS, TWO_PLUS, hue, times

from chb.figlib import FULL, figure, tint


def charges(c, x, y, gap=3.4):
    for k, (word, colour) in enumerate((("charge 2+", TWO_PLUS), ("charge 3+", THREE_PLUS))):
        c.circle((x + gap * k, y), 0.12, fill=colour, color=colour)
        c.text((x + gap * k + 0.25, y), STRUT + word, pos="right", gap=0, color=colour)


@figure("i2-12-clock-of-fifteen-powers", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A line of times from 0.1 nanoseconds to 1000 years. From the left: copper(II), chromium(II) with an arrow to faster, manganese(II), "
            "iron(II), cobalt(II), nickel(II), vanadium(III), iron(III), vanadium(II), aluminium at one second, chromium(III) at 4.8 days, "
            "rhodium(III) at 15 years, iridium(III) at 300 years. Below the line known times, from light going 30 cm to a human life.")
def clock(c):
    page(c, FULL, 3.1)
    y = 3.05
    at = times(c, 0.45, 13.0, y, -10, 10.55)
    up = {"Cu2+": 0.75, "Cr2+": 1.55, "Mn2+": 0.75, "Fe2+": 1.55, "Co2+": 2.35, "Ni2+": 0.75, "V3+": 1.55, "Fe3+": 2.35, "V2+": 0.75, "Al3+": 1.55,
          "Cr3+": 0.75, "Rh3+": 0.75, "Ir3+": 1.55}
    for ion, h in up.items():
        x = at(stay(ion))
        colour = hue(ion)
        c.segment((x, y), (x, y + h), color=colour, width=0.9)
        c.circle((x, y), 0.1, fill=colour, color=colour)
        side = {"Cr2+": "left", "Fe2+": "left", "V3+": "left", "V2+": "right"}.get(ion, "center")
        c.label((x + {"left": 0.12, "right": -0.12}.get(side, 0), y + h + 0.26), name(ion).replace(r"\ce{", r"\mathrm{"), pos=side, gap=0, color=colour)
        if ion == "Cr2+":
            c.arrow((x, y + h - 0.12), (x - 0.42, y + h - 0.12), color=colour, width=1.3)
    for k, (word, t) in enumerate(KNOWN):
        x = at(t)
        low = 1.55 if k % 2 == 0 else 0.95
        c.segment((x, y - 0.75), (x, low + 0.25), color="#94A3B8", width=0.8, dash="dotted")
        side = {0: "right", 4: "left"}.get(k)
        c.text((x - 0.2 if side == "right" else x + 0.8 if side == "left" else x, low), STRUT + word, pos=side or "center", gap=0, color="mutedtext")
    charges(c, 4.0, 0.3)
    c.text((0.2, 7.45), STRUT + "mean stay of one water molecule at 25 °C", pos="right", gap=0)


@figure("i2-12-barrier-of-nine-ions", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Nine bars for the height of the barrier in kJ/mol. Copper(II) 17, manganese(II) 31, iron(II) 35, cobalt(II) 36, nickel(II) 47, "
            "vanadium(III) 58, iron(III) 60, vanadium(II) 62, chromium(III) 105.")
def barriers(c):
    page(c, FULL, 2.7)
    f = Frame(c, 1.2, 1.15, 13.1, 6.1, (0, 9), (0, 120))
    f.axes((), (0, 20, 40, 60, 80, 100, 120), "", "barrier in kJ/mol")
    for k, ion in enumerate(NINE):
        g, colour, x = barrier(WATER[ion][2]), hue(ion), f.x(k + 0.5)
        c.rounded_rect(x - 0.42, f.low, x + 0.42, f.y(g), 0.02, fill=tint(colour, 0.55), color=colour, width=1.1)
        c.label((x, f.y(g) + 0.24), f"{g:.0f}", pos="center", gap=0, size="footnotesize", tick=True)
        c.label((x, f.low - 0.32), name(ion).replace(r"\ce{", r"\mathrm{"), pos="center", gap=0, color=colour)
    assert [round(barrier(WATER[i][2])) for i in NINE] == [17, 31, 35, 36, 47, 58, 60, 62, 105]
    charges(c, 6.4, 6.4)


SIZES = {"Mn2+": (215.0, 220.0), "Fe2+": (208.7, 215.5), "Co2+": (206.4, 210.4), "Ni2+": (204.0, 206.7), "Fe3+": (196.6, 201.4), "Cr3+": (195.6, 195.6)}


@figure("i2-12-charge-and-size", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The mean stay on a scale of powers against the distance from metal to oxygen from 194 to 222 pm. Right and low the four ions with two "
            "charges, from manganese(II) at 215 to 220 pm to nickel(II) at 204 to 207. Left iron(III) at 197 to 201 pm and 6 ms. Far above it, at "
            "196 pm, chromium(III) with 4.8 days.")
def charge_size(c):
    page(c, FULL, 3.0)
    f = Frame(c, 1.9, 1.25, 12.8, 6.7, (194, 222), (-8, 6.4))
    marks = (("1 µs", 1e-6), ("1 ms", 1e-3), ("1 s", 1.0), ("1 day", DAY))
    for v in (195, 200, 205, 210, 215, 220):
        c.segment((f.x(v), f.low), (f.x(v), f.high), color="light", width=0.6)
    f.axes((195, 200, 205, 210, 215, 220), [math.log10(t) for _, t in marks], "metal to oxygen, pm", "", yl=[""] * 4)
    for word, t in marks:
        c.text((f.left - 0.16, f.y(math.log10(t))), STRUT + word, pos="left", gap=0)
    c.text((0.2, 7.2), STRUT + "mean stay", pos="right", gap=0)
    for ion, (a, b) in SIZES.items():
        y, colour = f.y(math.log10(stay(ion))), hue(ion)
        if b - a < 0.5:
            c.circle((f.x(a), y), 0.15, fill=colour, color=colour)
        else:
            c.rounded_rect(f.x(a), y - 0.11, f.x(b), y + 0.11, 0.05, fill=tint(colour, 0.4), color=colour, width=1.1)
        up = 0.1 if ion == "Fe2+" else -0.05 if ion == "Mn2+" else 0
        right = ion in ("Mn2+", "Fe2+", "Fe3+", "Cr3+")
        c.label((f.x(b) + 0.25 if right else f.x(a) - 0.2, y + up), name(ion).replace(r"\ce{", r"\mathrm{"), pos="right" if right else "left", gap=0, color=colour)
    charges(c, 6.4, 7.2)


@figure("i2-12-how-a-nanosecond-is-measured", size=(FULL, 2.45), aspect="auto", kind="spectrum",
        alt="Three lines on the same scale from minus 400 to 400 hertz, each with the same area. For 10 per second a needle 3.2 Hz wide that goes out of "
            "the picture, for 100 per second a line 32 Hz wide, for 1000 per second a flat hill 318 Hz wide.")
def nanosecond(c):
    page(c, FULL, 2.45)
    for k, (rate, word) in enumerate(((10.0, "10"), (100.0, "100"), (1000.0, "1000"))):
        x0 = 0.4 + 4.35 * k
        f = Frame(c, x0, 1.25, x0 + 3.95, 5.1, (-400, 400), (0, 0.021))
        width = rate / math.pi
        assert abs(width - (3.183, 31.83, 318.3)[k]) < 0.01
        law = lambda v: 2 / (math.pi * width) / (1 + (2 * v / width) ** 2)
        pts = [f.at(v, min(law(v), 0.021)) for v in [-400 + n * 0.8 for n in range(1001)]]
        c.path(pts, color="#1D4ED8", width=1.6)
        c.segment((f.left, f.low), (f.right, f.low), color="ink", width=1.0)
        for v in (-300, 0, 300):
            c.segment((f.x(v), f.low), (f.x(v), f.low - 0.09), color="ink", width=0.9)
            c.label((f.x(v), f.low - 0.14), str(v), pos="below", gap=1, size="footnotesize", tick=True)
        c.label((f.x(0), 5.75), rf"k = {word}\ \mathrm{{s^{{-1}}}}", pos="center", gap=0)
        c.text((f.x(0) + 0.35, 4.6), STRUT + f"{width:.0f} Hz wide", pos="right", gap=0, color="mutedtext", halo=True)
        if law(0) > 0.021:
            c.arrow((f.x(0), 5.1), (f.x(0), 5.45), color="#1D4ED8", width=1.6)
    c.text((13.0, 0.35), STRUT + "distance from the middle, Hz", pos="left", gap=0)


GIVEN = (("a", r"5.0 \times 10^{-4}", 5.0e-4), ("b", r"2.0 \times 10^{2}", 2.0e2), ("c", r"2.0 \times 10^{3}", 2.0e3), ("d", r"4.0 \times 10^{-8}", 4.0e-8))


@figure("i2-12-check-time-from-k", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four lines and empty places for the mean stay and the half-life. a: 5.0 times ten to the minus 4 per second. b: 2.0 times ten "
            "to the 2. c: 2.0 times ten to the 3. d: 4.0 times ten to the minus 8.")
def check_time(c):
    page(c, FULL, 1.75)
    h, top = 0.78, 4.15
    cols = ((0.9, "ligand"), (2.9, r"constant in s$^{-1}$"), (6.6, "mean stay"), (10.0, "half-life"))
    c.rounded_rect(0.7, top - 5 * h, 12.8, top, 0.08, fill="white", color=METAL, width=1.1)
    for x, word in cols:
        c.text((x + 0.1, top - h / 2), STRUT + word, pos="right", gap=0, color="mutedtext")
        if x > 1:
            c.segment((x - 0.1, top), (x - 0.1, top - 5 * h), color="light", width=0.7)
    for k, (word, tex, _) in enumerate(GIVEN):
        y = top - (k + 1.5) * h
        c.segment((0.7, y + h / 2), (12.8, y + h / 2), color="light", width=0.7)
        c.text((1.0, y), STRUT + rf"\textit{{{word}}}", pos="right", gap=0)
        c.label((3.0, y), tex, pos="right", gap=0)
        for x in (6.7, 10.1):
            c.segment((x, y - 0.2), (x + 2.4, y - 0.2), color="mutedtext", width=0.8)


@figure("i2-12-sheet-fifteen-powers", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Above, an empty line of times from 0.1 nanoseconds to 10 days with a mark at each power of ten. Below, four empty boxes: manganese(II) and "
            "vanadium(II) in the upper line, iron(III) and chromium(III) in the lower one.")
def sheet(c):
    page(c, FULL, 2.75)
    times(c, 0.6, 12.9, 5.75, -10, 6)
    c.text((0.3, 6.65), STRUT + "mean stay", pos="right", gap=0)
    x0, w, h = 5.0, 3.3, 1.45
    for k, word in enumerate(("five d electrons", "three d electrons")):
        c.text((x0 + w * (k + 0.5), 4.1), STRUT + word, gap=0, color="mutedtext")
    for j, (word, ions) in enumerate((("charge 2+", ("Mn2+", "V2+")), ("charge 3+", ("Fe3+", "Cr3+")))):
        y = 3.75 - h * j
        c.text((x0 - 0.25, y - h / 2), STRUT + word, pos="left", gap=0, color="mutedtext")
        for k, ion in enumerate(ions):
            x = x0 + w * k
            c.rounded_rect(x, y - h, x + w, y, 0.02, fill="white", color="ink", width=1.0)
            c.label((x + 0.18, y - 0.33), name(ion).replace(r"\ce{", r"\mathrm{"), pos="right", gap=0, color=hue(ion))
            c.label((x + 0.75, y - 1.0), r"\log k =", pos="right", gap=0)
            c.segment((x + 1.95, y - 1.15), (x + 3.0, y - 1.15), color="mutedtext", width=0.8)
    assert YEAR
