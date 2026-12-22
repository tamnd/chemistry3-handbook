"""P1, Chapter 10, fig:lew-lab-lengths. How much shorter a bond gets, against the number of its pairs. Data: data/P1/bond-lengths-18."""

import csv
from pathlib import Path

from _p1_10 import BAD, MARK

from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data/P1/bond-lengths-18/extract/lengths.csv"
with open(DATA, encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))
ONE = {r["bond"]: float(r["length_pm"]) for r in ROWS if r["pairs"] == "1"}
OFF = [(r["bond"], float(r["pairs"]), round(ONE[r["bond"]] - float(r["length_pm"]), 1), r["formula"]) for r in ROWS]
MEAN = {}
for _n in (1.0, 1.5, 2.0, 3.0):
    _v = [d for b, n, d, _ in OFF if b != "NO" and n == _n]
    MEAN[_n] = sum(_v) / len(_v)
assert len(OFF) == 18 and [round(MEAN[n], 1) for n in (1.5, 2.0, 3.0)] in ([15.6, 23.2, 32.7], [15.7, 23.2, 32.7])
SIGN = {"CC": ("#4B5563", "C and C"), "CO": (BAD, "C and O"), "NN": ("#1D4ED8", "N and N"), "OO": ("#B91C1C", "O and O")}


@figure("p1-10-lab-lengths", size=(FULL, 3.0), kind="graph",
        alt="Graph of the shortening in picometres against the number of shared pairs, from 1 to 3. The filled points of four couples "
            "lie near one curve through 0, 15.7, 23.2 and 32.7. Two open circles at one and a half pairs, for the N-O bonds of N2O and NO2, "
            "lie at 26 and 27, far above the curve. A third open circle, HNO at two pairs, lies on it.")
def lengths(c):
    c.fixed = 1.0
    sx, sy = 4.5, 5.6 / 40
    X, Y = (lambda n: sx * (n - 0.9)), (lambda d: sy * d)
    c.segment((0, 0), (X(3.15), 0), width=1.0)
    c.segment((0, 0), (0, Y(39)), width=1.0)
    for d in (0, 10, 20, 30):
        c.segment((-0.1, Y(d)), (0, Y(d)), width=0.8)
        c.text((-0.2, Y(d)), str(d), pos="left", gap=0)
    for n, w in ((1, "1"), (1.5, "1½"), (2, "2"), (2.5, "2½"), (3, "3")):
        c.segment((X(n), -0.1), (X(n), 0), width=0.8)
        c.text((X(n), -0.32), w, pos="center")
    c.text((X(2), -0.85), "number of shared pairs", pos="center")
    c.text((0.15, Y(38.5)), "shorter than the single bond, pm", pos="right", gap=0)
    c.path([(X(n), Y(d)) for n, d in MEAN.items()], width=1.0, color="muted", dash="dashed")
    c.point((X(1), 0), r=2.3, color="ink")
    c.text((X(1) + 0.5, Y(2.2)), "all single bonds", pos="right", gap=0, color="muted")
    names = {"C6H6": r"\mathrm{C_6H_6}", "C2H4": r"\mathrm{C_2H_4}", "C2H2": r"\mathrm{C_2H_2}", "CH2O": r"\mathrm{H_2CO}", "CO2": r"\mathrm{CO_2}",
             "CO": r"\mathrm{CO}", "N2O": r"\mathrm{N_2O}", "N2": r"\mathrm{N_2}", "O3": r"\mathrm{O_3}", "O2": r"\mathrm{O_2}", "NO2": r"\mathrm{NO_2}", "HNO": r"\mathrm{HNO}"}
    for b, n, d, f in OFF:
        if n == 1:
            continue
        p = (X(n), Y(d))
        if b == "NO":
            ring = f == "HNO"                               # it lies on the point of O2, so its circle goes round that point
            c.circle(p, 0.16 if ring else 0.09, n=40, width=1.4, color=MARK, fill=None if ring else "white", layer=3)
            up = {"N2O": 0.16, "NO2": -0.16, "HNO": 0.2}[f]
            c.label((p[0] - (0.22 if ring else 0.16), p[1] + up), names[f] + r"\,(\mathrm{N{-}O})", pos="left", gap=0, color=MARK, size="footnotesize")
        else:
            c.point(p, r=2.6, color=SIGN[b][0])
            right, up = f != "O3", 0.12 if f == "N2" else 0.08 if f == "O3" else -0.06 if f == "C2H2" else 0.2 if f == "O2" else 0.24 if f == "CO2" else -0.06 if f == "CH2O" else 0
            c.label((p[0] + (0.24 if right else -0.14), p[1] + up), names[f], pos="right" if right else "left", gap=0, color=SIGN[b][0], size="footnotesize")
