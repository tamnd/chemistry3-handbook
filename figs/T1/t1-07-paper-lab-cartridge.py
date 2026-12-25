"""T1, Chapter 7, paper lab. The sheet: four boxes, and an arrow back to the first one."""

from _t1 import page, words
from _t1_07 import GREY, PROP, big_steps
from _t1_ideas import box, link

from chb.figlib import FULL, figure

H = 2.7
R = big_steps(1)
assert [round(v, 3) for v in R[0]] == [10, 3, 0.3, 2.143, 0.664] and round(R[1][1], 3) == 2.336


@figure("t1-07-paper-lab-cartridge", size=(FULL, H), kind="drawing",
        alt="Four boxes in a row with arrows between them. Box 1, the liquid: 10 mol with 3.000 mol of propane, x is 0.300. Box 2, the pressure: 2.14 bar. Box 3, the vapour: y is 0.664. Box 4, what leaves: 1 mol of gas with 0.664 mol of propane. An arrow leads from box 4 back to box 1 with the words: 9 mol, and 2.336 mol of propane.")
def way(c):
    page(c, FULL, H)
    names = ("1  the liquid", "2  the pressure", "3  the vapour", "4  what leaves")
    inside = (["10 mol", "3.000 propane", r"$x = 0.300$"], [r"$p = 2.14$ bar"], [r"$y = 0.664$"], ["1 mol of gas", "0.664 propane"])
    bs = []
    for k, (n, t) in enumerate(zip(names, inside)):
        x = 1.6 + 3.42 * k
        words(c, x, 6.2, n, colour=GREY)
        bs.append(box(c, x, 4.7, 2.75, 1.9, t, line=0.5))
    for a, b in zip(bs, bs[1:]):
        link(c, a, b)
    y = 2.2
    c.segment((bs[3][0], 3.75), (bs[3][0], y), color=PROP, width=1.2)
    c.segment((bs[3][0], y), (bs[0][0], y), color=PROP, width=1.2)
    c.arrow((bs[0][0], y), (bs[0][0], 3.7), color=PROP, width=1.2)
    words(c, 6.73, y + 0.4, "take it away, and begin again", colour=PROP)
    words(c, 6.73, y - 0.5, "left: 9 mol of liquid, 2.336 mol of propane")
    words(c, 6.73, 0.6, "round 1 is filled in, and rounds 2 to 7 are yours", colour=GREY)
