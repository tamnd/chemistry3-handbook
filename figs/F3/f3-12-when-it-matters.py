"""F3, Chapter 12, fig:awt-when-it-matters. The relative uncertainty of eleven molar masses, computed from elements.yaml, beside the
relative uncertainty of a burette and of a balance."""

import math

from _f3_12 import HEAVY, LIGHT, MEAN, bottom_axis, molar_mass

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

FORMULAS = (("PbO", {"Pb": 1, "O": 1}), ("Ar", {"Ar": 1}), ("Li₂CO₃", {"Li": 2, "C": 1, "O": 3}), ("ZnO", {"Zn": 1, "O": 1}),
            ("H₃BO₃", {"H": 3, "B": 1, "O": 3}), ("NaCl", {"Na": 1, "Cl": 1}), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}),
            ("C₆H₁₂O₆", {"C": 6, "H": 12, "O": 6}), ("H₂O", {"H": 2, "O": 1}), ("Na₂CO₃", {"Na": 2, "C": 1, "O": 3}), ("Al₂O₃", {"Al": 2, "O": 3}))
REL = {n: (lambda m: m[1] / m[0])(molar_mass(f)) for n, f in FORMULAS}
assert list(REL.values()) == sorted(REL.values(), reverse=True)
assert [f"{REL[n]:.1e}" for n in ("PbO", "Ar", "Li₂CO₃", "Al₂O₃")] == ["2.3e-03", "1.2e-03", "4.6e-04", "6.3e-06"]
assert [round(0.1 / REL[n]) for n in ("PbO", "Li₂CO₃")] == [43, 217]


@figure("f3-12-when-it-matters", size=(WIDE, 3.2), aspect="auto", kind="graph",
        alt="Eleven formulas over a logarithmic axis of the uncertainty divided by the value. Lead oxide, 2.3 parts in a thousand, and "
            "argon lie above the line of a burette at one in a thousand. Lithium carbonate and zinc oxide lie above the line of a "
            "good weighing, one in ten thousand. Boric acid, sodium chloride, calcium carbonate, glucose, water, sodium "
            "carbonate and aluminium oxide lie below both, down to six in a million.")
def when_it_matters(c):
    log, n = math.log10, len(FORMULAS)
    f = ph.Frame(c, (-5.6, -2), (0, n))
    bottom_axis(c, f, range(-5, -1), [f"10^{{{k}}}" for k in range(-5, -1)])
    for k, (name, r) in enumerate(REL.items()):
        y = n - k - 0.5
        c.text(f(-5.66, y), name, pos="left", gap=0, size="footnotesize")
        c.path([f(-5.6, y), f(log(r), y)], color="light", width=0.6)
        c.point(f(log(r), y), color=MEAN, r=3.0)
    for x, words, colour in ((-3, "burette", HEAVY), (-4, "balance", LIGHT)):
        c.path([f(x, 0), f(x, n + 0.2)], color=colour, width=1.2, dash="dashed")
        c.text(f(x, n + 0.6), words, color=colour)
    c.text(f(-3.8, -1.75), "uncertainty divided by the value")
