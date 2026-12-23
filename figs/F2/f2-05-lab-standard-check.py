"""F2, Chapter 5, fig:mak-lab-check. The twelve simulated portions of the supervised page, as concentrations, beside the notebook."""

import csv
from pathlib import Path

from _f2_05 import GOOD, PUSH, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = [r for r in csv.reader(line for line in (Path(__file__).resolve().parents[2] / "data/F2/salt-standards/extract/weighings.csv").read_text().splitlines() if line[0] != "#")][1:]
WATER = (float(ROWS[0][2]) + float(ROWS[0][3])) / 2


def strength(m):
    return 1.000 + (float(m) / WATER - 1.0405) / 0.0395


FOUND = [(r[0], float(r[1]) / 58.44 / 0.250, strength(r[2]), strength(r[3])) for r in ROWS[1:]]
assert [f"{(p + q) / 2:.3f}" for _, _, p, q in FOUND] == ["0.998", "1.004", "0.986", "0.966", "0.993", "0.991"]


@figure("f2-05-lab-standard-check", size=(WIDE, 3.1), kind="graph",
        alt="Concentration in moles per litre for six flasks A to F. In A, B, E and F both portions lie within one hundredth of 1.00. In C the first portion is at 0.949 and the second at 1.023. "
            "In D both portions lie near 0.966, and the notebook promises 0.969.")
def check(c):
    f = ph.Frame(c, (0.4, 6.6), (0.935, 1.035), box=(0, 0, 8.6, 5.2))
    f.axes("", r"\text{concentration (mol/L)}", "", "", xticks=(), yticks=(0.94, 0.96, 0.98, 1.00, 1.02))
    for i, (name, plan, p, q) in enumerate(FOUND, 1):
        mean = (p + q) / 2
        c.path([f(i - 0.33, mean - 0.006), f(i + 0.33, mean - 0.006), f(i + 0.33, mean + 0.006), f(i - 0.33, mean + 0.006)], closed=True, color=None, fill=tint(GOOD, 0.82))
        c.circle(f(i - 0.12, p), 0.1, fill="white", color=GOOD, width=1.1)
        c.circle(f(i + 0.12, q), 0.1, fill=GOOD, color=GOOD)
        x, y = f(i, plan)
        for s in (-1, 1):
            c.segment((x - 0.12, y - 0.12 * s), (x + 0.12, y + 0.12 * s), color=PUSH, width=1.3)
        c.text((f(i, 0.935)[0], -0.12), name, pos="below")
    c.text(f(3.4, 1.0245), "not mixed", pos="right", gap=2, color=GOOD)
    c.text(f(4.4, 0.958), "14.16 for 14.61", pos="right", gap=0, color=GOOD)
