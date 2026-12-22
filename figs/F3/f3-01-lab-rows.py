"""F3, Chapter 1, fig:val-lab-rows. The 24 students in the order of their means, each with four results."""

from _f3_01 import CLASS, MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GOOD = {k: [v for v in row if v != 0.0466] for k, row in CLASS.items()}
MEANS = {k: sum(v) / len(v) for k, v in GOOD.items()}
ORDER = sorted(MEANS, key=MEANS.get)
WIDTH = {k: max(v) - min(v) for k, v in GOOD.items()}
assert ORDER[:4] == ["D", "T", "M", "E"] and ORDER[-1] == "P"
assert f"{MEANS['D']:.4f} {MEANS['P']:.4f}" in ("0.0699 0.0817", "0.0700 0.0816") and f"{MEANS['P'] - MEANS['D']:.4f}" == "0.0117"
assert f"{sum(WIDTH.values()) / 24:.4f}" == "0.0047" and f"{min(WIDTH.values()):.4f} {max(WIDTH.values()):.4f}" == "0.0013 0.0099"


@figure("f3-01-lab-rows", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with one column of four dots for each of 24 students, sorted from the lowest mean, student D near 0.070 millimetres, to the "
            "highest, student P near 0.082. Short strokes mark the means. The columns are from 0.0013 to 0.0099 millimetres high. One open dot, "
            "at 0.0466, belongs to student U and lies far below all others.")
def lab_rows(c):
    f = ph.Frame(c, (0, 25), (0.044, 0.089))
    yt = (0.05, 0.06, 0.07, 0.08)
    f.axes("", "", xticks=range(1, 25), xticklabels=[""] * 24, yticks=yt, yticklabels=[f"{t:.2f}" for t in yt], grid=False, over=(0, 0))
    for i, k in enumerate(ORDER, start=1):
        c.segment(f(i, min(GOOD[k])), f(i, max(GOOD[k])), color=READ, width=0.7)
        for v in GOOD[k]:
            c.point(f(i, v), color=READ, r=1.8)
        c.segment(f(i - 0.36, MEANS[k]), f(i + 0.36, MEANS[k]), color=MEAN, width=1.9)
        c.text(f(i, 0.0416), k, pos="center", size="footnotesize")
    u = ORDER.index("U") + 1
    c.point(f(u, 0.0466), color=READ, r=2.8)
    c.point(f(u, 0.0466), color="white", r=1.7)
    c.text(f(u + 0.6, 0.0466), "0.0466, left out", pos="right", gap=0, color=READ)
    c.text(f(0, 0.0908), "Thickness of one sheet (mm)", pos="right", gap=0)
    c.text(f(12.5, 0.0383), "Student, in the order of the means", pos="center")
