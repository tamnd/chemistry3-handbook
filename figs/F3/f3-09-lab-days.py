"""F3, Chapter 9, fig:fit-lab-days. The 21 ratios of cylinder C05 as fractions, day by day, with the mean of each day."""

from _f3_09 import CYL, LINE, READ, SO2, frame, rows

from chb.figlib import WIDE, figure

DAYS = {}
for row in rows("F3", "tn1900-so2", "extract", "cylinder-c05.csv"):
    DAYS.setdefault(int(row["day"]), []).append((float(row["ratio"]) - SO2.a) / SO2.b)
MEANS = {d: sum(v) / len(v) for d, v in DAYS.items()}
assert [round(MEANS[d], 3) for d in sorted(MEANS)] == [49.530, 49.531, 49.490, 49.540]
ALL = (CYL - SO2.a) / SO2.b
EVERY = sorted(v for vs in DAYS.values() for v in vs)
FAR = (EVERY[0], EVERY[-1])
assert len(EVERY) == 21 and round(FAR[0], 2) == 49.36 and round(FAR[1], 2) == 49.69


@figure("f3-09-lab-days", size=(WIDE, 2.4), kind="graph",
        alt="The fraction from each of the 21 ratios of cylinder C05, in four columns for the four days. All lie between 49.36 and 49.69 "
            "micromoles per mole. The means of the days, 49.530, 49.531, 49.490 and 49.540, are short lines close to the mean of all, 49.521. "
            "The lowest and the highest point are open circles.")
def days(c):
    f = frame(c, (0, 4), (49.3, 49.75), (0, 0, 9.0, 4.2), x="", y="x_0", yunit="µmol/mol", xticks=(), yticks=(49.3, 49.4, 49.5, 49.6, 49.7),
              xat=49.3)
    c.segment(f(0, ALL), f(4, ALL), width=0.8)
    for i, d in enumerate(sorted(DAYS)):
        n = len(DAYS[d])
        c.segment(f(i + 0.14, MEANS[d]), f(i + 0.86, MEANS[d]), color=LINE, width=1.8)
        for j, v in enumerate(DAYS[d]):
            f.point(i + 0.2 + 0.6 * j / (n - 1), v, color=READ, r=2.4, hollow=v in FAR)
        c.text(f(i + 0.5, 49.3), f"day {d}", pos="below", size="footnotesize", gap=3)
