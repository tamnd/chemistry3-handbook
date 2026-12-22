"""F2, Chapter 3, fig:eha-august-1996. The time line of the case, from the report of Blayney, Winn and Nierenberg, 12 May 1997."""

from _f2_03 import GLASS, GOOD, LIQUID, STEEL

from chb.figlib import FULL, figure, tint



@figure("f2-03-august-1996", size=(FULL, 2.35), kind="map",
        alt="A line of months from August 1996 to May 1997. At the start a drop falls on the glove, and a small lens shows that it is through in 15 seconds or less. For "
            "about three months there is no sign. Then there is nausea at times. After about five months there is trouble with balance, speech, eyes and ears, and the blood has "
            "80 times the limit of mercury. About three weeks later there is a coma. The report is printed in May 1997, with a test of the glove and an advice.")
def line(c):
    c.view(0, 13.4, 0, 5.9)
    x0, k, y = 0.8, 1.3, 2.7
    c.polygon([(x0, y - 0.16), (x0 + 3 * k, y - 0.16), (x0 + 3 * k, y + 0.16), (x0, y + 0.16)], fill=tint(STEEL, 0.75), color=None)
    c.polygon([(x0 + 3 * k, y - 0.16), (x0 + 5 * k, y - 0.16), (x0 + 5 * k, y + 0.16), (x0 + 3 * k, y + 0.16)], fill=tint(LIQUID, 0.65), color=None)
    c.polygon([(x0 + 5 * k, y - 0.16), (x0 + 5.7 * k, y - 0.16), (x0 + 5.7 * k, y + 0.16), (x0 + 5 * k, y + 0.16)], fill=tint(LIQUID, 0.2), color=None)
    c.path([(x0, y), (x0 + 9.35 * k, y)], width=1.0, arrow="->")
    for m, words in zip(range(10), ("Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr", "May"), strict=True):
        c.segment((x0 + k * m, y - 0.16), (x0 + k * m, y + 0.16), width=0.7)
        c.text((x0 + k * m, y - 0.2), words, pos="below", gap=3)
    c.text((x0 + 0.0 * k, y - 0.8), "1996", pos="below", gap=1)
    c.text((x0 + 5 * k, y - 0.8), "1997", pos="below", gap=1)
    c.text((x0 + 1.5 * k, y + 0.16), "no sign", pos="above", gap=4)
    # what the test found later
    c.path([(x0, y + 0.2), (x0, 4.5)], color=LIQUID, width=0.8)
    c.text((x0 - 0.7, 5.35), "a drop on the glove:", pos="right", gap=0, color=LIQUID)
    c.text((x0 - 0.7, 4.8), "through in 15 s or less", pos="right", gap=0, color=LIQUID)
    for m, y1, lines in ((3, 3.7, ("nausea,", "at times")), (5, 4.75, ("balance, speech, eyes, ears;", r"80 times the limit in the blood")), (5.7, 3.45, ("coma",))):
        c.path([(x0 + k * m, y + 0.2), (x0 + k * m, y1 - 0.08)], color="muted", width=0.7)
        for i, words in enumerate(lines[::-1]):
            c.text((x0 + k * m - (0.1 if m != 5.7 else -0.1), y1 + 0.2 + 0.52 * i), words, pos="right", gap=0)
    c.path([(x0 + 9 * k, y + 0.2), (x0 + 9 * k, 3.45)], color=GOOD, width=0.8)
    c.text((x0 + 9.3 * k, 4.2), "the report,", pos="left", gap=0, color=GOOD)
    c.text((x0 + 9.3 * k, 3.7), "with advice", pos="left", gap=0, color=GOOD)
    c.text((6.7, 0.75), "advice: a laminate glove, a long thick glove over it, and a safer compound", color=GLASS, gap=0)


