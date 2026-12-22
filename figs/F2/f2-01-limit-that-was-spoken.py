"""F2, Chapter 1, fig:rsk-limit-spoken. A limit that goes from mouth to mouth. The numbers are those of the report."""

from _f2_01 import CLOTH, HOT, WAY, bubble, person

from chb.figlib import FULL, figure

SAY = [["No more than", "100 mg."], ["Only very", "small amounts."], ["Two hundred?", "Three hundred?"], ["200 to 300 mg,", "like everybody."]]


@figure("f2-01-limit-that-was-spoken", size=(FULL, 1.75), kind="drawing",
        alt="Four people in a row, and each speaks to the next one. The leader: no more than 100 mg. The first student: only very small amounts. The second: two hundred? Three "
            "hundred? The third: 200 to 300 mg, like everybody.")
def limit_spoken(c):
    c.view(0, 13.4, 0, 4.4)
    c.segment((0.2, 0.1), (13.2, 0.1), width=0.9)
    for i, lines in enumerate(SAY):
        x = 1.6 + 3.4 * i
        person(c, x, 0.1, 2.35, cloth="#3A3F47" if i == 0 else CLOTH[i % 4], arms=[[(0.12, 0.7), (0.2, 0.55), (0.3 if i < 3 else 0.17, 0.62 if i < 3 else 0.42)],
                                                                                   [(-0.12, 0.7), (-0.18, 0.55), (-0.15, 0.42)]])
        bubble(c, x + 0.05, 3.75, 2.9, 1.05, lines, (x + 0.1, 2.62), colour=WAY if i == 0 else "ink" if i < 3 else HOT)
        if i < 3:
            c.path([(x + 1.0, 1.75), (x + 2.6, 1.75)], width=1.3, arrow="->", dash="solid" if i == 0 else "dashed")
