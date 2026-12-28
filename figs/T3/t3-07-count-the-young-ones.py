"""T3, Chapter 7, fig:cgr-count-the-young-ones. The share of carbon-14 that is left against the age."""

from _t3 import WRONG, arrow, page, says, words
from _t3_03 import Paper
from _t3_07 import OLD, YOUNG, cane, math

from chb.figlib import FULL, figure


@figure("t3-07-count-the-young-ones", size=(FULL, 3.2), kind="graph",
        alt="A falling curve from 1 at age 0. It passes 0.5 at 5700 years, 0.25 at 11,400 years and is near 0 at 40,000 years. Cane "
            "of last year stands at the top left. Oil lies far beyond the right end. A dashed line from 0.20 leads to 13,200 years.")
def views(c):
    page(c, FULL, 3.2)
    f = Paper(c, (1.5, 12.7), (1.6, 7.2), (0, 40), (0, 1.0))
    f.bottom([0, 5, 10, 15, 20, 25, 30, 35, 40], "age in thousand years")
    f.left([0, 0.25, 0.5, 0.75, 1.0], "share of the carbon-14 that is left", grid=True)
    c.path([f.at(0.25 * i, 0.5 ** (250 * i / 5700)) for i in range(161)], color=YOUNG, width=1.8)
    c.circle(f.at(0, 1), 0.11, fill=YOUNG, color=YOUNG)
    words(c, f.at(0, 1)[0] + 0.3, f.at(0, 1)[1] - 0.3, "cane of last year", pos="right", colour=YOUNG)
    c.circle(f.at(5.7, 0.5), 0.08, fill="white", color=YOUNG, width=1.2)
    words(c, f.at(5.7, 0.5)[0] + 0.2, f.at(5.7, 0.5)[1] + 0.18, "one half after 5700 years", pos="right")
    age = 5.7 * math.log(5) / math.log(2)
    assert round(age, 1) == 13.2
    c.path([f.at(0, 0.2), f.at(age, 0.2), f.at(age, 0)], color=WRONG, width=1.0, dash="dashed")
    words(c, f.at(age, 0.2)[0] + 0.2, f.at(age, 0.2)[1] + 0.95, ["a mixture with $f$ = 0.20, read", "as an age: 13,200 years"], pos="right", colour=WRONG)
    arrow(c, [(11.4, 2.35), (12.9, 2.35)], colour=OLD, width=1.6)
    words(c, 11.2, 2.35, "oil", pos="left")
    says(c, 12.8, 7.5, "computed with a half-life of 5700 years")
