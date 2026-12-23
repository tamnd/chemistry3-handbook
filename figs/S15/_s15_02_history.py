"""The nine measured values of the number in a mole, for two figures of S15, Chapter 2. The values from 1998 on are in data/P1/silicon-cell
(their sources are in its CITATION.md); 1910 is perrin1910 and 1913 is millikan1913. In units of 10^23 for each mole."""

import csv
from pathlib import Path

ROWS = {int(r["year"]): (float(r["N_A_1e23"]), float(r["u"]), r["how"]) for r in csv.DictReader(
    Path("data/P1/silicon-cell/extract/values.csv").read_text().splitlines())}
NOW = ROWS[2018][0]
EARLY = {1910: (7.05, None), 1913: (6.062, 0.012)}
LATE = {y: r[:2] for y, r in ROWS.items() if y < 2018}
BALLS = [y for y, r in ROWS.items() if y < 2018 and r[2] == "crystal"]
assert NOW == 6.02214076 and len(EARLY) + len(LATE) == 9 and BALLS == [2011, 2015]
MISS = [y for y, (v, u) in LATE.items() if abs(v - NOW) > u]
assert MISS == [1998, 2006, 2010, 2014] and abs(6.062 - NOW) > 0.012
