"""F3, Chapter 9, fig:fit-forced-through-zero. What the free line and the line through zero leave over at the five gas standards."""

from _f3_09 import LINE, REST, SO2, dots, drops, frame, near

from chb.figlib import FULL, figure

FORCED = sum(x * y for x, y in zip(SO2.x, SO2.y, strict=True)) / sum(x * x for x in SO2.x)      # the best slope if A = 0
D_FREE = [1e4 * d for d in SO2.d]
D_ZERO = [1e4 * (y - FORCED * x) for x, y in zip(SO2.x, SO2.y, strict=True)]
assert [round(d) for d in D_FREE] == [-5, 10, -5, -2, 1] and [round(d) for d in D_ZERO] == [-20, 2, -6, 4, 14]
assert FORCED < SO2.b                                                 # the forced line is the flatter one
assert near(0.8 / FORCED, 39.94, 2) and near((0.8 - SO2.a) / SO2.b, 40.01, 2)


@figure("f3-09-forced-through-zero", size=(FULL, 2.4), panels=2, cols=2, kind="graph",
        alt="The residuals of the five gas standards in ten-thousandths of the ratio, twice on the same scale. Left, the free "
            "line: -5, 10, -5, -2 and 1, with no order. Right, the line forced through zero: -20, 2, -6, 4 and 14, which rise from left to "
            "right along a dashed line.")
def forced_through_zero(*cs):
    for c, ds, name in zip(cs, (D_FREE, D_ZERO), ("the free line", "forced through zero"), strict=True):
        f = frame(c, (37, 63), (-26, 21), (0, 0, 5.8, 3.9), x="x", y=r"10^4\,d", xunit="µmol/mol", xticks=(40, 45, 50, 55, 60),
                  yticks=(-20, -10, 0, 10, 20), xat=-26)
        c.segment(f(37, 0), f(63, 0), width=0.8)
        if ds is D_ZERO:                                              # the free line, seen from the forced one
            ends = [1e4 * (SO2.a + (SO2.b - FORCED) * x) for x in (38.5, 61.5)]
            c.segment(f(38.5, ends[0]), f(61.5, ends[1]), color=LINE, width=1.1, dash="dashed")
        drops(f, SO2.x, ds, 0, 0, width=0.8)
        dots(f, SO2.x, ds, color=REST, r=2.4)
        c.caption = name
