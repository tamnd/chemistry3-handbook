"""I2, Chapter 1, fig:wer-unknown. Four values without a name and four sets of parts."""

from _i2_01 import f, needle_axis, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"
VALUES = (("X", 3.52), ("Z", 228.9), ("W", 256.8), ("Y", 522.9))
SETS = ((6, 4, 0), (4, 4, 0), (2, 4, 0), (0, 6, 2))


@figure("i2-01-problem-unknown-platinum", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Above, four letters on the axis of the molar conductivity: X 3.52, Z 228.9, W 256.8, Y 522.9. Below, four boxes of parts for one "
            "platinum with four hands: six ammonia and four chlorine; four and four; two and four; no ammonia, six chlorine and two potassium.")
def problem_unknown_platinum(c):
    page(c, FULL, 2.6)
    at = needle_axis(c, 0.6, 12.9, 4.3, hi=560)
    for k, v in VALUES:
        c.segment((at(v), 4.3), (at(v), 5.3), color="#94A3B8", width=0.8)
        c.circle((at(v), 5.3), 0.08, fill="#1D4ED8", color="#1D4ED8", width=0.4)
        dx, side = {"W": (0.0, "right"), "Z": (0.0, "left"), "X": (-0.1, "right")}.get(k, (0, "center"))
        c.text((at(v) + dx, 5.75), rf"\textbf{{{k}}} {v:g}", pos=side, gap=0, color="#1D4ED8")
    for k, (n, cl, kalium) in enumerate(SETS):
        assert 4 + kalium == cl                       # hands of platinum and of potassium against chlorine
        x = 1.72 + 3.34 * k
        c.rounded_rect(x - 1.6, 0.1, x + 1.6, 2.6, 0.12, color="light", width=1.0, fill=tint("#334155", 0.96))
        words = [f("Pt"), rf"{n} {f('NH3')}" if n else rf"no {f('NH3')}", rf"{cl} {f('Cl')}" + (rf", {kalium} {f('K')}" if kalium else "")]
        for i, w in enumerate(words):
            c.text((x, 2.15 - 0.75 * i), w, gap=0)
