"""F3, Chapter 1, fig:val-result-as-a-band. The result 0.0770 +- 0.0006 mm on three lines, each a piece of the line above it. The
moving picture is interactive/result-as-a-band."""

import statistics

from _f3_01 import MEAN, READ, SHEET_MM, tint

from chb.figlib import FULL, figure

X, U = 0.0770, 0.0006
assert f"{statistics.mean(SHEET_MM):.4f}" == f"{X:.4f}" and f"{statistics.stdev(SHEET_MM) / 2:.4f}" == f"{U:.4f}"
LINES = ((0.0, 0.10, 0.02, 2), (0.070, 0.080, 0.002, 3), (0.0760, 0.0780, 0.0005, 4))          # from, to, step, decimals


@figure("f3-01-result-as-a-band", size=(FULL, 2.6), kind="drawing",
        alt="Three lines of thicknesses. On the first, from 0 to 0.10 millimetres, the result is a thin stroke. On the second, from 0.070 to "
            "0.080, it is a narrow band. On the third, from 0.0760 to 0.0780, it is a wide band from 0.0764 to 0.0776, with the value "
            "0.0770 in its middle.")
def result_as_a_band(c):
    w = 16.0
    ys = (5.6, 2.8, 0.0)

    def x(line, v):
        a, b = line[:2]
        return w * (v - a) / (b - a)

    for k, (y, line) in enumerate(zip(ys, LINES, strict=True)):
        a, b, step, digits = line
        c.polygon([(x(line, X - U), y), (x(line, X + U), y), (x(line, X + U), y + 0.9), (x(line, X - U), y + 0.9)], color=None,
                  fill=tint(MEAN, 0.6))
        c.segment((x(line, X), y), (x(line, X), y + 0.9), color=MEAN, width=1.0)
        c.segment((0, y), (w, y), width=0.8)
        for j in range(round((b - a) / step) + 1):
            v = a + j * step
            c.segment((x(line, v), y), (x(line, v), y - 0.2), width=0.7)
            c.text((x(line, v), y - 0.6), f"{v:.{digits}f}", pos="center", size="footnotesize")
        if k < 2:                                      # the piece that the next line shows
            n = LINES[k + 1]
            for v, to in ((n[0], 0.0), (n[1], w)):
                c.segment((x(line, v), y - 0.95), (to, ys[k + 1] + 1.0), color=READ, width=0.6, dash="dashed")
    c.text((x(LINES[2], X), 1.25), "0.0770 ± 0.0006 mm", pos="center", color=MEAN)
