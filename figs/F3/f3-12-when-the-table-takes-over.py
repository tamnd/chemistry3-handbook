"""F3, Chapter 12, fig:awt-when-the-table-takes-over. The relative uncertainty of a weighing against the mass, and the level lines of three molar masses."""

import math

from _f3_12 import HEAVY, LIGHT, MEAN, OTHER, molar_mass

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

U_M = 0.1            # mg, one weighing
REL = {n: (lambda m: m[1] / m[0])(molar_mass(f)) for n, f in (("lead oxide", {"Pb": 1, "O": 1}),
       ("lithium carbonate", {"Li": 2, "C": 1, "O": 3}), ("carbon", {"C": 1}))}
CROSS = {n: U_M / r for n, r in REL.items()}      # mg
assert [f"{CROSS[n]:.2g}" for n in REL] == ["43", "2.2e+02", "2.1e+03"]


@figure("f3-12-when-the-table-takes-over", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="The uncertainty divided by the value against the mass, both axes in steps of ten. The line of the balance falls. Three level lines "
            "stand for the molar masses. The balance crosses the line of lead oxide at 43 milligrams, that of lithium carbonate at "
            "0.22 grams, and that of carbon at 2.1 grams. To the right of its crossing each level line is above the falling one.")
def when_the_table_takes_over(c):
    log = math.log10
    x0, x1, y0, y1 = 1, 4, -5, -2
    f = ph.Frame(c, (x0, x1), (y0, y1), box=None)
    f.axes("", "", xticks=range(1, 5), xticklabels=[rf"\mathrm{{{w}}}" for w in (r"10\ mg", r"0.1\ g", r"1\ g", r"10\ g")], yticks=range(-5, -1),
           yticklabels=[f"$10^{{{k}}}$" for k in range(-5, -1)], grid=False)
    c.text(f(x0 + 0.06, y1 + 0.28), "uncertainty divided by the value", pos="right", gap=0)
    c.text(f((x0 + x1) / 2, y0 - 0.5), "mass on the balance")
    c.path([f(x0, log(U_M / 10)), f(x1, log(U_M / 1e4))], color=LIGHT, width=1.6)
    c.text(f(1.42, -2.2), "balance, 0.1 mg", pos="right", gap=0, color=LIGHT)
    for (n, r), colour, where in zip(REL.items(), (HEAVY, OTHER, MEAN), ("43 mg", "0.22 g", "2.1 g"), strict=True):
        x, y = log(CROSS[n]), log(r)
        c.path([f(x0, y), f(x, y)], color=colour, width=0.9, dash="dashed")
        c.path([f(x, y), f(x1, y)], color=colour, width=1.8)
        c.path([f(x, y0), f(x, y)], color="muted", width=0.6, dash="dotted")
        c.point(f(x, y), color=colour, r=3)
        c.text(f(x1, y + 0.17), n, pos="left", gap=0, color=colour)
        c.text(f(x + 0.04, y0 + 0.16), where, pos="right", gap=0, color=colour)
