"""P7, Chapter 6, fig:ent-ends-left-out. Entropy and heat capacity after some rows are gone."""

from _p7 import STRUT, page
from _p7_06 import FOUR, POINTS, fit, four, graph

from chb.figlib import FULL, MARK, figure

SETS = (("without 0 °C", (0,)), ("without 0, 5, 10 °C", (0, 5, 10)), ("without 60 °C", (60,)), ("without 50, 55, 60 °C", (50, 55, 60)))
NEW = [four(fit({t: v for t, v in POINTS.items() if t not in out})) for _, out in SETS]
assert [round(n[1], 1) for n in NEW] == [-62.2, -62.5, -62.0, -62.1] and [round(n[3]) for n in NEW] == [-157, -151, -166, -172]


@figure("p7-06-ends-left-out", size=(FULL, 2.6), kind="graph",
        alt="Four rows: without 0, without 0 to 10, without 60, and without 50 to 60 degrees Celsius. The entropy is -62.2, -62.5, -62.0 and -62.1, against -62.0 from all rows. The heat capacity is "
            "-157, -151, -166 and -172, against -162.")
def ends(c):
    page(c, FULL, 2.6)
    for x0, x1, j, xr, ticks, title in ((4.1, 8.0, 1, (-65, -59), (-65, -62, -59), "entropy"), (9.25, 13.1, 3, (-178, -146), (-178, -162, -146), "heat capacity")):
        f = graph(c, xr, (0, 4), (x0, 1.3, x1, 5.5), ticks, (), "J/(K mol)", xl=[f"−{-t}" for t in ticks], grid=False)
        c.text(((x0 + x1) / 2, 5.9), STRUT + title)
        c.segment(f(FOUR[j], 0), f(FOUR[j], 4), width=0.8, dash="dashed")
        for k, n in enumerate(NEW):
            c.segment(f(FOUR[j], 3.5 - k), f(n[j], 3.5 - k), width=1.4, color="accent")
            c.circle(f(n[j], 3.5 - k), 0.09, color="accent", fill="accent", layer=MARK)
    for k, (words, _) in enumerate(SETS):
        c.text((0.2, 1.3 + 4.2 * (3.5 - k) / 4), STRUT + words, pos="right", gap=0)
