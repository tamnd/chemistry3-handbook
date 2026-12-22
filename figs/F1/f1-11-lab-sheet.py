"""F1, Chapter 11, fig:cha-lab-sheet. The sheet of the home lab after ten simulated throws: a cross in the first free box above the number of heads."""

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11f import OURS

from chb.figlib import FULL, figure, tint


@figure("f1-11-lab-sheet", size=(FULL, 2.9), kind="apparatus",
        alt="A sheet of squared paper with columns for 3 to 17 heads and seven boxes in each column. Ten boxes have a cross: one each above 5, 7, 14 and 15, "
            "two each above 9, 10 and 11. A row of circles, some with H and some with T, shows the first throw of twenty coins with eleven heads.")
def lab_sheet(c):
    a = 0.62
    seen = {}
    for x in OURS[:10]:
        seen[x] = seen.get(x, 0) + 1
    assert seen == {5: 1, 7: 1, 9: 2, 10: 2, 11: 2, 14: 1, 15: 1}
    for k in range(3, 18):
        x = a * (k - 3)
        for j in range(7):
            c.polygon([(x, a * j), (x + a, a * j), (x + a, a * j + a), (x, a * j + a)], fill="white", color=tint(LIGHT, 0.4), width=0.5)
            if j < seen.get(k, 0):
                c.segment((x + 0.14, a * j + 0.14), (x + a - 0.14, a * j + a - 0.14), color=HEAVY, width=1.6)
                c.segment((x + 0.14, a * j + a - 0.14), (x + a - 0.14, a * j + 0.14), color=HEAVY, width=1.6)
        c.text((x + a / 2, -0.28), str(k), pos="center", size="small")
    c.text((7.5 * a, -0.75), "heads", pos="center")
    c.segment((0, 0), (15 * a, 0), color="ink", width=1.2)
    row = "HTHHTTHTHHTHTTHHTHTH"
    assert row.count("H") == OURS[0] == 11
    for i, s in enumerate(row):
        x, y = 10.35 + 0.66 * (i % 5), 3.6 - 0.66 * (i // 5)
        c.circle((x, y), 0.28, fill=tint(MARK, 0.75) if s == "H" else "white", color=MARK, width=0.9)
        c.text((x, y), s, pos="center", size="scriptsize")
    c.text((11.67, 4.15), "one throw", pos="center")
    c.text((11.67, 1.0), "11 heads", pos="center")
    c.arrow((11.0, 0.72), (8.65 * a, 1.45), color=HEAVY, width=1.0)
