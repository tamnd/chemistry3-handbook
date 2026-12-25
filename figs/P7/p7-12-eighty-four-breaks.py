"""P7, Chapter 12, fig:pou-eighty-four-breaks. Where the skin of 83 pieces broke, in three waters."""

from statistics import median

from _p7 import STRUT, page
from _p7_12 import MARK, OXIDIZED, rows, say
from _p7_05 import graph

from chb.figlib import FULL, figure

SHIFT = 0.197
CLOUDS = {}
for row in rows("skin-316l", "breaks"):
    CLOUDS.setdefault(row["salt_mol_L"], []).append(row["E_break_V_vs_AgAgCl"])
BREAKS = {k: sorted(float(v) + SHIFT for v in vs if v.strip()) for k, vs in CLOUDS.items()}
assert [len(v) for v in CLOUDS.values()] == [28, 28, 28] and sum(map(len, BREAKS.values())) == 83
assert [round(median(v), 2) for v in BREAKS.values()] == [0.94, 0.92, 0.84]


@figure("p7-12-eighty-four-breaks", size=(FULL, 2.7), kind="graph",
        alt="Three rows of dots on a scale from 0.6 to 1.2 volts. With 0.005 moles of salt per litre the middle is 0.94 volts, with the second amount 0.92, and with 0.05 it is 0.84. Each cloud "
            "is a few tenths of a volt wide.")
def breaks(c):
    page(c, FULL, 2.7)
    f = graph(c, (0.6, 1.2), (0, 3), (3.1, 1.2, 12.9, 6.5), (0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2), (), "potential against SHE, V", "", xl=["0.6", "0.7", "0.8", "0.9", "1.0", "1.1", "1.2"], down=0.72)
    for k, (salt, vs) in enumerate(BREAKS.items()):
        y = 2.5 - k
        c.text((2.95, f(0.6, y)[1]), STRUT + f"{salt} mol/L", pos="left", gap=0)
        seen = {}
        for v in vs:
            n = seen[round(v / 0.013)] = seen.get(round(v / 0.013), 0) + 1
            c.circle(f(v, y + 0.13 * (n // 2) * (-1 if n % 2 else 1)), 0.075, color=OXIDIZED, width=0.5, fill=OXIDIZED, layer=MARK)
        mid = median(vs)
        c.segment(f(mid, y - 0.4), f(mid, y + 0.36), width=1.8, color="accent", layer=MARK)
        say(c, f(mid, y - 0.4), f"{mid:.2f}", pos="right", gap=3)
