"""P1, Chapter 14, fig:sti-two-energies. Pulls between molecules and bonds inside them, on a scale of factors of ten."""

import math

from _p1_14 import CC, OH, PULL, R, heat

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

ROWS = (("two argon atoms", 1.19, True, "1.2"), ("boiling argon", heat("argon"), True, "6.5"),
        ("one hydrogen bond in ice", 25.5, True, "25.5"), ("boiling water", heat("water"), True, "40.7"),
        ("a C-C bond", CC, False, "331"), ("an O-H bond", OH, False, "464"))
RT = R * 298.15
assert round(RT, 2) == 2.48 and round(heat("argon"), 1) == 6.5


@figure("p1-14-two-energies", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Bars on a scale where each step is ten times the last. Pulls between molecules: two argon atoms 1.2, boiling "
            "argon 6.5, one hydrogen bond in ice 25.5, boiling water 40.7 kilojoules per mole. Bonds inside molecules: C-C "
            "331, O-H 464. A dashed line marks RT at 25 degrees Celsius, 2.48.")
def two_energies(c):
    f = ph.Frame(c, (0, 3), (0, 6.9))
    for k in range(4):
        c.segment(f(k, 0), f(k, 6.2), color="light", width=0.6)
        c.text(f(k, 0), str(10 ** k) + (" kJ/mol" if k == 3 else ""), pos="below", size="footnotesize")
    c.segment(f(0, 0), f(3, 0), width=0.8)
    for i, (words, e, between, value) in enumerate(ROWS):
        y, x = 5.7 - i, math.log10(e)
        c.polygon([f(0, y - 0.3), f(x, y - 0.3), f(x, y + 0.3), f(0, y + 0.3)], fill=tint(PULL, 0.45) if between else tint("ink", 0.45),
                  width=0.8)
        c.text(f(0, y), words, pos="left", gap=4)
        c.text(f(x, y), value, pos="right", gap=3, halo=True)
    c.segment(f(math.log10(RT), 0), f(math.log10(RT), 6.35), width=1.0, dash="dashed")
    c.label(f(math.log10(RT), 6.35), r"RT = 2.48", pos="above")
