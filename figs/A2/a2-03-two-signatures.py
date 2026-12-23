"""A2, Chapter 3, fig:twp-two-signatures. Chloromethane and bromomethane, measured, side by side."""

from _a2_03 import FULL, STRUT, balls, figure, mass, page, record


@figure("a2-03-two-signatures", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Two measured mass spectra. Chloromethane on the left has 100 at 50 and 33 at 52, and small bars from 47 to 49. "
            "Bromomethane on the right has 100 at 94 and 97 at 96, and small bars at 79, 81 and from 91 to 95. A ball model "
            "stands beside each group.")
def two_signatures(c):
    page(c, FULL, 2.6)
    for x0, name, rec, lo, hi, ticks, tall in ((0.3, "chloromethane", "CH3CL", 40, 58, range(40, 59, 5), ((50, "100"), (52, "33"))),
                                               (7.1, "bromomethane", "CH3BR", 76, 100, range(80, 101, 5), ((94, "100"), (96, "97")))):
        peaks = record(rec, 3)
        s = mass(c, (x0, x0 + 6.05, 1.35, 5.4), peaks, lo, hi, ticks, width=3.4, mark=False)
        for at, words in tall:
            s.name(at, max(h for m, h in peaks if round(m) == at) / 100, words, dx=-0.12 if words == "100" else 0.12)
        c.text((x0, 6.2), STRUT + name, pos="right", gap=0)
        balls(c, name, x0 + 1.4, 4.3, 0.42, turn=0, tilt=20)
