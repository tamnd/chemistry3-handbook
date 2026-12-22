"""F4, Chapter 8, fig:chn-problem-boiling. The boiling points of the nine heptanes in rows by the number of branches, from Table 3m of Rossini 1947."""

from _f4_chain import CHAIN, page

from chb.figlib import FULL, figure

POINTS = {0: (98.428,), 1: (90.05, 91.95, 93.468), 2: (79.205, 80.51, 86.071, 89.79), 3: (80.871,)}
MEAN = {k: sum(v) / len(v) for k, v in POINTS.items()}
assert sum(map(len, POINTS.values())) == 9 and [round(MEAN[k], 1) for k in range(4)] == [98.4, 91.8, 83.9, 80.9]


@figure("f4-08-problem-boiling-heptanes", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A scale from 76 to 100 degrees Celsius and four rows of dots. No branch: one dot at 98.4. One branch: three dots between 90 and 94. Two "
            "branches: four dots between 79 and 90. Three branches: one dot at 80.9. The dot of "
            "three branches lies to the right of the lowest dot with two.")
def problem_boiling_heptanes(c):
    page(c, FULL, 2.2)
    x = lambda t: 2.9 + 0.405 * (t - 76)       # noqa: E731
    for k, ts in POINTS.items():
        y = 4.9 - 1.05 * k
        c.text((0.2, y), rf"\strut {('no branch', 'one branch', 'two branches', 'three branches')[k]}", pos="right", gap=0, color="mutedtext")
        c.segment((2.9, y), (12.8, y), color="muted", width=0.5)
        for t in ts:
            c.circle((x(t), y), 0.12, n=30, fill=CHAIN, color="white", width=0.8)
    c.segment((2.9, 0.95), (12.8, 0.95), width=0.9)
    for t in range(76, 101, 4):
        c.segment((x(t), 0.95), (x(t), 0.85), width=0.9)
        c.label((x(t), 0.6), str(t), pos="center", tick=True)
    c.text((13.35, 0.6), r"\strut °C", pos="left", gap=0, color="mutedtext")
