"""F3, Chapter 9, fig:fit-residuals-in-order. The fifty ratios of sulfur dioxide, less the line, in the order of the runs."""

from _f3_09 import FRACTION, ORDER, REST, RUNS, SO2, frame, near

from chb.figlib import FULL, figure

REST_OF = {k: [1000 * (v - SO2.at(FRACTION[k])) for v in RUNS[k]] for k in ORDER}
ALL = [v for k in ORDER for v in REST_OF[k]]
print(min(ALL), max(ALL), {k: round(sum(v) / 10, 2) for k, v in REST_OF.items()})
assert len(ALL) == 50 and near(sum(ALL), 0, 6)


@figure("f3-09-residuals-in-order", size=(FULL, 2.2), kind="graph",
        alt="Fifty residuals in thousandths of a ratio, in five groups of ten runs, one group for each cylinder. The points "
            "scatter between -4 and +4 on both sides of zero. A short bar marks the mean of each group; all five "
            "lie within 1.1 of zero.")
def in_order(c):
    f = frame(c, (0, 54), (-5, 5), (0, 0, 13.0, 4.2), x="", y=r"10^3\,d", xticks=(), yticks=(-4, -2, 0, 2, 4), xat=-5)
    c.segment(f(0, 0), f(54, 0), width=0.8)
    for g, k in enumerate(ORDER):
        x0 = 11 * g + 0.5
        for j, v in enumerate(REST_OF[k]):
            f.point(x0 + j, v, color=REST, r=1.9)
        m = sum(REST_OF[k]) / 10
        c.segment(f(x0 - 0.3, m), f(x0 + 9.3, m), color=REST, width=1.6)
        c.text(f(x0 + 4.5, -5), k, pos="below", gap=5)
        c.text(f(x0 + 4.5, -5), "runs 1 to 10", pos="below", gap=17, color="muted", size="footnotesize")
