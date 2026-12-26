"""P7, Chapter 12, fig:pou-rates-side-by-side. Losses in micrometres in a year, from a skin to acid."""

import math

from _p7 import STRUT, page
from _p7_06 import bar
from _p7_12 import CEILING, OXIDIZED, thickness, tint

from chb.figlib import FULL, figure

# (name, from, to, weighed) in micrometres in a year [galvanizers2026; aga2021; schwerdtfeger1971]; the others are computed
RATES = (("stainless steel, 84 curves", thickness(0.02), None), ("zinc in air", 0.7, 2.1), ("pipes at the Mississippi", 1.8, 65), ("steel in a city", 25, 50),
         ("steel at a coast", 80, 200), ("iron in still water", thickness(CEILING), None), ("iron in acid, pH 2", thickness(86), None))
assert [round(r[1], 1) for r in RATES if r[2] is None] == [0.2, 250.7, 998.0]


@figure("p7-12-rates-side-by-side", size=(FULL, 3.1), kind="graph",
        alt="Seven bars on a scale of powers of ten in micrometres in a year. Computed: stainless steel 0.2, iron in still water 251, iron in acid 1000. Weighed: zinc in air 0.7 to 2.1, "
            "pipes at the Mississippi 1.8 to 65, steel in a city 25 to 50, steel at a coast 80 to 200.")
def rates(c):
    page(c, FULL, 3.1)
    x0, k, y = 5.0, 1.62, 7.1
    for p in range(-1, 4):
        x = x0 + k * (p + 1)
        c.segment((x, 1.15), (x, 7.3), color="light", width=0.6)
        c.text((x, 0.85), "0.1" if p < 0 else f"{10**p}")
    c.text((x0 + 2 * k, 0.35), STRUT + "loss in a year, µm")
    for name, a, b in RATES:
        at = [x0 + k * (math.log10(v) + 1) for v in (a, b or a)]
        if b:
            bar(c, at[0], y - 0.52, at[1], y, OXIDIZED, tint(OXIDIZED, 0.35))
            words = f"{a:g} to {b:g}"
        else:
            bar(c, x0, y - 0.52, at[0], y, OXIDIZED, "white")
            words = {0.2: "0.2", 251: "251", 998: "1000"}[round(a, 1) if a < 1 else round(a)]
        c.text((x0 - 0.15, y - 0.26), STRUT + name, pos="left", gap=2)
        c.text((at[1], y - 0.26), STRUT + words, pos="right", gap=4)
        y -= 0.83
    c.segment((x0, 1.15), (x0, 7.3), width=1.0)
