"""P2, Chapter 5, fig:far-fed-by-ammonia. 48 of 100 people of 2008 were fed by synthetic nitrogen (an estimate, ritchie2017)."""

from chb.figlib import WIDE, figure

FED, ALL = 48, 100


@figure("p2-05-fed-by-ammonia", size=(WIDE, 1.9), kind="drawing",
        alt="One hundred small figures of people in five rows of twenty. The first 48 are coloured, the other 52 are grey.")
def fed_by_ammonia(c):
    drawn = 0
    for i in range(ALL):
        x, y = i % 20, 1.9 * (4 - i // 20)
        col = "#0F766E" if i < FED else "#B8C0CA"
        drawn += i < FED
        c.circle((x, y + 1.0), 0.24, color=col, fill=col, width=0.5)
        c.path([(x - 0.30, y + 0.62), (x + 0.30, y + 0.62), (x + 0.24, y + 0.05), (x - 0.24, y + 0.05)], closed=True, color=col, fill=col, width=0.8)
        for s in (-0.13, 0.13):
            c.segment((x + s, y + 0.05), (x + s, y - 0.45), color=col, width=2.2)
    assert drawn == FED
