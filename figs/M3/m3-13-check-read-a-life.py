"""M3, Chapter 13. The fatigue curve of an invented alloy, for a check question."""

from _m3 import BACK, PULL, line, page, says, words
from _m3_13 import logs

from chb.figlib import FULL, figure


@figure("m3-13-check-read-a-life", size=(FULL, 2.8), kind="graph",
        alt="Graph with powers of ten on both axes. One straight line falls from 281 megapascals at 1000 loads through 200 "
            "megapascals at 30,000 loads to 100 megapascals at 30 million loads.")
def views(c):
    page(c, FULL, 2.8)
    at = logs(c, (1.6, 1.6, 12.7, 6.0), (1e3, 1e8), (70, 300), [(p, f"$10^{p}$") for p in range(3, 9)], (100, 200, 300), "loads until the bar breaks", "highest stress in MPa")
    for p in range(3, 8):
        for m in range(2, 10):
            x = at(m * 10**p, 70)[0]
            c.segment((x, 1.6), (x, 6.0 if m == 3 else 1.72), color="light" if m == 3 else "ink", width=0.7, layer=BACK)
    s = lambda n: 200 * (n / 3e4) ** (-0.301 / 3)
    assert abs(s(3e7) - 100) < 0.1
    line(c, at, [(n, s(n)) for n in (1e3, 1e8)], colour=PULL, width=2.2)
    words(c, at(3e4, 70)[0], 6.25, r"$3\cdot10^4$", colour="mutedtext")
    words(c, at(3e7, 70)[0], 6.25, r"$3\cdot10^7$", colour="mutedtext")
    says(c, 13.3, 0.25, "invented")
