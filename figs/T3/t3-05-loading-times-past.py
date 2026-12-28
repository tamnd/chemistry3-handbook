"""T3, Chapter 5, fig:cbr-loading-times-past. What the past of a catalyst adds, against its loading by mass."""

from _t3 import GONE, ROUND, STRUT, page, says
from _t3_05 import Paper, beside, dot

from chb.figlib import figure


@figure("t3-05-loading-times-past", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="Three rising straight lines on scales with steps of ten, for pasts of 10, 100 and 1000 kg for one kilogram of catalyst. At a loading of 1 percent by mass they add 0.1, 1 and 10 kg to one kilogram of product. A dashed line at 1.24 kg shows what the change from chromium to oxygen saves.")
def loads(c):
    page(c, 5.3, 3.3)
    p = Paper(c, (1.6, 10.8), (1.5, 7.2), (0.01, 10), (0.001, 100), True, True)
    p.left([10.0 ** k for k in range(-3, 3)], "added to 1 kg of product, in kg", ["0.001", "0.01", "0.1", "1", "10", "100"], grid=True)
    p.bottom([0.01, 0.1, 1, 10], "loading by mass, in percent", ["0.01", "0.1", "1", "10"], grid=True)
    c.segment(p.at(0.01, 1.24), p.at(10, 1.24), color=ROUND, width=1.2, dash="dashed")
    c.text((1.8, p.at(1, 1.24)[1] + 0.05), STRUT + "saved: 1.24 kg", pos="above right", gap=0, color=ROUND)
    for past, w, t in ((10, 1.4, "past 10 kg"), (100, 1.8, "past 100 kg"), (1000, 2.4, "past 1000 kg")):
        c.segment(p.at(0.01, past * 1e-4), p.at(10, past * 0.1), color=GONE, width=w)
        dot(c, p.at(1, past * 0.01), "dot", GONE, 0.09)
        beside(c, p.at(10, past * 0.1), t, "right", 0.15, color=GONE)
    says(c, 13.2, 7.85, "computed from our pasts")
