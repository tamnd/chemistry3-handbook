"""F3, Chapter 9, fig:fit-clock-residuals. The residuals of all ten runs of the clock."""

from _f3_09 import LINE, MG, READ, REST, TEN, TIMES, dots, frame, near

from chb.figlib import WIDE, figure

XS = [x for x in MG for _ in range(2)]
PAIRS = [a - b for a, b in TIMES]
MID = [(TEN.d[2 * k] + TEN.d[2 * k + 1]) / 2 for k in range(5)]
print([round(v, 1) for v in PAIRS], [round(v, 1) for v in MID])
assert near(max(abs(v) for v in PAIRS), 32.7, 1) and READ


@figure("f3-09-clock-residuals", size=(WIDE, 2.3), kind="graph",
        alt="The residuals of ten runs against the vitamin C. The two runs of each mixture are joined. The pairs are 5, 6, 5, "
            "15 and 33 seconds apart, so they fan out to the right. The middles of the pairs form a bow: below zero at both "
            "ends and above zero at 83 and 111 milligrams.")
def clock_residuals(c):
    f = frame(c, (0, 180), (-25, 20), (0, 0, 9.0, 4.4), x="m", y="d", xunit="mg", yunit="s", xticks=(0, 40, 80, 120, 160),
              yticks=(-20, -10, 0, 10, 20), xat=-25)
    c.segment(f(0, 0), f(180, 0), width=0.8)
    c.path([f(x, m) for x, m in zip(MG, MID, strict=True)], color=LINE, width=0.9, dash="dashed")
    for k, x in enumerate(MG):
        c.segment(f(x, TEN.d[2 * k]), f(x, TEN.d[2 * k + 1]), color=REST, width=0.8)
    dots(f, XS, TEN.d, color=REST, r=2.4)
