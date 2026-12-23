"""A1, Chapter 14, fig:qua-mend. The nine results before and after the correction with two known samples, as the report has them."""

from statistics import mean, stdev

from _a1_14 import ANALYTE, GREY, PRODUCT, WRONG, page, serum, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = {k: (float(r["s4"]), float(r["c4"])) for k, r in serum().items()}
BEFORE, AFTER = [v[0] for v in ROWS.values()], [v[1] for v in ROWS.values()]
assert [round(100 * stdev(v) / mean(v), 1) for v in (BEFORE, AFTER)] == [10.8, 4.2]


@figure("a1-14-two-controls-mend", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two columns of nine points joined by lines. Left, before the correction, from 52.8 to 73.3. Right, after it, from 53.1 to 61.6. MI goes from 73.3 to 56.2 and MJ from 62.2 to 55.2. MN goes up from 57.7 to 61.6, away from "
            "the others.")
def mend(c):
    page(c, FULL, 2.5)
    f = ph.Frame(c, (0, 1), (51, 75), box=(4.3, 0.95, 9.3, 5.6))
    names = {"MI": ANALYTE, "MJ": PRODUCT, "MN": WRONG}
    for x in (0, 1):
        c.segment(f(x, 51), f(x, 75), color="light", width=0.8)
    for lab, (a, b) in sorted(ROWS.items(), key=lambda r: r[0] in names):
        ink = names.get(lab, GREY)
        c.segment(f(0, a), f(1, b), color=ink if lab in names else "#C3C9D1", width=1.8 if lab in names else 0.9)
        for x, v in ((0, a), (1, b)):
            c.circle(f(x, v), 0.11 if lab in names else 0.08, n=22, fill=ink, color=None)
    for lab, da, db in (("MI", 0, -0.1), ("MJ", 0, -0.35), ("MN", 0.2, 0)):
        a, b = ROWS[lab]
        words(c, tuple(f(0, a) + (-0.25, da)), f"{lab} {a:.1f}", pos="left", colour=names[lab])
        words(c, tuple(f(1, b) + (0.25, db)), f"{b:.1f} {lab}", pos="right", colour=names[lab])
    words(c, (4.3, 6.0), r"\textbf{before}")
    words(c, (9.3, 6.0), r"\textbf{after}")
    words(c, (4.3, 0.5), "mean 58.4, scatter 10.8 percent", colour="mutedtext")
    words(c, (9.8, 0.5), "mean 56.5, scatter 4.2 percent", colour="mutedtext")
    words(c, (0.1, 5.6), "vitamin C, µmol/L", pos="right", colour="mutedtext")
    words(c, (4.05, f(0, 54.1)[1]), "the other six", pos="left", colour="mutedtext")
    words(c, (9.55, f(0, 53.2)[1]), "the other six", pos="right", colour="mutedtext")
