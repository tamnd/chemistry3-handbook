"""P1, Chapter 3, fig:lim-problem-tables. Three offers for the last row of a table: methane burns with too little oxygen."""

from _p1_03 import MARK, bar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

SPECIES = ("CH4", "O2", "CO2", "H2O")
START = {"CH4": 3, "O2": 4}
RIGHT = ch.react(START, {"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2})
TABLES = {"A": {"CH4": 0, "O2": -2, "CO2": 3, "H2O": 6}, "B": RIGHT, "C": {**RIGHT, "CH4": 0}}
assert RIGHT == {"CH4": 1, "CO2": 2, "H2O": 4}

ALT = ("Three bar charts of the end, in moles. Table A: methane 0, oxygen minus 2, carbon dioxide 3, water 6. Table B: "
       "methane 1, oxygen 0, carbon dioxide 2, water 4. Table C: methane 0, oxygen 0, carbon dioxide 2, water 4.")


@figure("p1-03-problem-tables", size=(FULL, 2.3), alt=ALT, kind="graph")
def problem_tables(c):
    k, step, w = 0.55, 1.05, 0.7
    for j, (name, row) in enumerate(TABLES.items()):
        x0 = 4.9 * j
        c.segment((x0 - 0.2, 0), (x0 + 3 * step + w + 0.2, 0), width=0.9)
        c.text((x0 + 0.1, 3.55), f"table {name}", pos="right", gap=0)
        for i, s in enumerate(SPECIES):
            x, n = x0 + i * step, row.get(s, 0)
            if n:
                bar(c, x, 0, x + w, k * n, width=0.9, color=MARK, fill=tint(MARK, 0.6))
            c.text((x + w / 2, k * n + (0.25 if n >= 0 else -0.25)), f"${n}$", size="footnotesize")
            c.text((x + w / 2, -1.75), f"${ch.tex(s)}$", size="footnotesize")
