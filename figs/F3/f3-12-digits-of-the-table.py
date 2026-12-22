"""F3, Chapter 12, fig:awt-digits-of-the-table. The relative uncertainty of all 84 atomic weights of elements.yaml on a
logarithmic axis, over the atomic number. The elements with one listed isotope are those of refs/nistisotopes2015.yaml."""

import math

from _f3_12 import LIGHT, MEAN, WEIGHT, bottom_axis, relative_uncertainty

from chb.figlib import WIDE, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

NUMBER = {s: k + 1 for k, s in enumerate(el.SYMBOLS)}
ONE_ISOTOPE = "Be F Na Al P Sc Mn Co As Y Nb Rh I Cs Pr Tb Ho Tm Au Bi Pa".split()
SPAN = [s for s, w in WEIGHT.items() if "interval" in w]
ORDER = sorted(WEIGHT, key=relative_uncertainty)
assert NUMBER["Pb"] == 82
assert len(WEIGHT) == 84 and len(ONE_ISOTOPE) == 21
assert ORDER[:5] == ["P", "F", "Cs", "Na", "Al"] and ORDER[-4:] == ["B", "Ar", "Li", "Pb"]
assert set(ORDER[:19]) <= set(ONE_ISOTOPE) and all(relative_uncertainty(s) < 2.5e-7 for s in ONE_ISOTOPE)
NAMES = {"P": "below", "F": "left", "Cs": "above", "Na": "right", "Al": "right", "Au": "below", "Bi": "right", "H": "right", "Li": "above",
         "B": "right", "Ar": "above", "Pb": "above", "Zn": "above", "Ag": "below", "Tl": "below", "U": "above"}


@figure("f3-12-digits-of-the-table", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="A dot for each of 84 elements over its atomic number, with the relative uncertainty of its atomic weight on a "
            "logarithmic axis. The 21 elements with one isotope lie lowest, from phosphorus with two parts in ten thousand "
            "million to iodine with two in ten million. Most others lie between a millionth and a ten thousandth. Lead, "
            "lithium and argon lie highest, at some parts in a thousand.")
def digits_of_the_table(c):
    f = ph.Frame(c, (0, 95), (-10.4, -1.8))
    bottom_axis(c, f, (0, 20, 40, 60, 80), ("0", "20", "40", "60", "80"), grid=False)
    c.path([f(0, -10.4), f(0, -1.8)], width=0.8)
    c.text(f(94, -11.35), "atomic number", pos="left", gap=0, size="footnotesize")
    for k in range(-10, -1, 2):
        c.path([f(0, k), f(95, k)], color="light", width=0.4)
        c.tick(f(0, k), (1, 0))
        c.text(f(-1.4, k), f"$10^{{{k}}}$", pos="left", gap=0, size="footnotesize")
    for s in WEIGHT:
        colour = LIGHT if s in ONE_ISOTOPE else MEAN if s in SPAN else "muted"
        p = f(NUMBER[s], math.log10(relative_uncertainty(s)))
        c.point(p, color=colour, r=2.4)
        if s in NAMES:
            c.text(p, s, pos=NAMES[s], gap=3, size="footnotesize", color="ink" if colour == "muted" else colour)
    c.text(f(1.5, -1.3), "uncertainty divided by the value", pos="right", gap=0)
    c.text(f(94, -9.2), "one isotope", pos="left", gap=0, color=LIGHT)
    c.text(f(52, -2.5), "an interval", pos="right", gap=0, color=MEAN)
