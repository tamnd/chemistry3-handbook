"""The time for a grain against its size, on paper with powers of ten. The moving twin is interactive/time-against-grain."""

from _m2_making import *


@figure("m2-12-time-against-grain", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A straight line on paper with powers of ten on both axes. The grain goes from 10 nanometres to 1 centimetre, the time from a hundredth of a second to ten to the eleven seconds. Points: 10 nanometres 0.05 seconds, 1 micrometre 8 minutes, 10 micrometres 14 hours, 1 centimetre 1600 years. At the right edge stand the second, the minute, the hour, the day, the year and a thousand years.")
def grain_clock(c):
    page(c, FULL, 3.2)
    at = plot(c, 1.6, 1.3, 9.6, 5.9, (-8, -2), (-2, 11), list(range(-8, -1)), list(range(-2, 12, 2)), "size of the grain", "time in s",
              xwords=["10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm", "1 cm"], ywords=[tens(k) for k in range(-2, 12, 2)])
    for t, name in ((1, "a second"), (60, "a minute"), (HOUR, "an hour"), (DAY, "a day"), (YEAR, "a year"), (1000 * YEAR, "1000 years")):
        p = at(-2, math.log10(t))
        c.segment(at(-8, math.log10(t)), p, color=tint(AMBER, 0.45), width=0.8, dash="dashed")
        words(c, p[0] + 0.12, p[1], name, "right", AMBER)
    c.segment(at(-8, math.log10(clock(1e-8))), at(-2, math.log10(clock(1e-2))), color=TEAL, width=2.4)
    for a, t, side in ((-8, "0.05 s", 1), (-6, "8 minutes", 1), (-5, "14 hours", 1), (-2, "1600 years", -1)):
        p = at(a, math.log10(clock(10.0**a)))
        c.circle(p, 0.11, fill="white", color=TEAL, width=1.8)
        words(c, p[0] + (0.42 if a == -8 else 0.22) * side, p[1] - (0.02 if a == -8 else 0.24) * side, t, "right" if side > 0 else "left", TEAL)
    note(c, 1.6, 0.42, r"model with $D_\mathrm{eff} = 10^{-15}$ m²/s", "right")
