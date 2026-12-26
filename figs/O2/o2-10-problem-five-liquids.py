"""O2, Chapter 10, fig:dir-problem-liquids. The factor of para and the ratio of one ortho place to para for toluene in five acids."""

import csv
import math
from pathlib import Path

from _o2 import page
from _o2_10 import IN, say

from chb.figlib import FULL, figure

H = 2.6
DATA = Path(__file__).resolve().parents[2] / "data/O2/ring-shares/extract/ortho-to-para.csv"


@figure("o2-10-problem-five-liquids", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five numbered points. Across: the factor of para on a scale in powers of ten from 100 to 10 000. Up: the ratio of one ortho place to para from 0 to 1.2. Points 1 and 2 lie near 1, points 3 and 4 at 0.67 and 0.49, and point 5 far to the right at 0.28.")
def liquids(c):
    page(c, FULL, H)
    with DATA.open(newline="") as f:
        rows = [(float(r["para_factor_of_toluene"]), float(r["toluene"])) for r in csv.DictReader(f) if r["para_factor_of_toluene"]]
    ax = lambda v: 1.6 + 5.6 * (math.log10(v) - 2)
    ay = lambda v: 1.15 + 3.9 * v / 1.2
    for v in (100, 1000, 10000):
        c.segment((ax(v), 1.15), (ax(v), 5.05), color="light", width=0.6)
        c.label((ax(v), 0.85), {100: "100", 1000: "1000", 10000: r"10\,000"}[v], pos="center")
    for v in (0, 0.4, 0.8, 1.2):
        c.segment((1.6, ay(v)), (12.8, ay(v)), color="light", width=0.6)
        c.label((1.5, ay(v)), f"{v:g}", pos="left", gap=0)
    c.path([(1.6, 5.4), (1.6, 1.15), (13.1, 1.15)], color="ink", width=0.8)
    for k, (f, q) in enumerate(rows):
        c.circle((ax(f), ay(q)), 0.09, color=IN, width=0.8, fill=IN)
        c.text((ax(f) + (0.25 if k != 1 else 0.27), ay(q) + (-0.24 if k == 0 else 0.2)), r"\textbf{" + str(k + 1) + "}", color="ink")
    say(c, 7.2, 0.35, r"factor of the \textit{para} place")
    say(c, 0.3, 5.95, r"one \textit{ortho} place against \textit{para}", pos="right")
