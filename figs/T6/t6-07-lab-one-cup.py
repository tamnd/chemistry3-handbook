"""T6, Chapter 7, lab 1. The jug, the working cup, the three cups to compare with, and the bowl for the water that is taken out."""

from _t6 import GREY, TANK, page, rect, says, tint, words
from _t6_07 import FULL, ONE, WATER, cup, figure, same

H = 3.1
same(ONE[3], 0.512, 9)


@figure("t6-07-lab-one-cup", size=(FULL, H), kind="apparatus",
        alt="A tray on a table. On white paper stand the working cup and three cups to compare with. They have the labels one half, one quarter and one eighth, and each is paler than the one before. A small measuring cup with a line takes water out of the working cup for the sink, and a cup with clear water stands ready. Each cup has a label with LAB, which stands for: lab, do not drink.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.4, 0.95, 13.1, 1.2, colour=GREY, width=1.2, fill=tint(GREY, 0.6))
    rect(c, 3.3, 1.2, 12.9, 1.28, colour=GREY, width=0.7, fill="#ffffff")
    x = 1.7
    cup(c, x, 1.2, w=1.3, h=1.15, level=0.75, colour=None)
    words(c, x, 0.55, "clear water")
    for x, s, name, h in ((4.7, 1.0, "working cup", 2.7), (7.6, 0.5, "1/2", 2.7), (9.7, 0.25, "1/4", 2.7), (11.8, 0.125, "1/8", 2.7)):
        cup(c, x, 1.28, w=1.75, h=h, level=0.62, colour=s)
        rect(c, x - 0.62, 3.12, x + 0.62, 3.72, colour=GREY, width=0.7, fill="#ffffff")
        words(c, x, 3.42, "LAB", colour="ink")
        words(c, x, 0.55, name)
    cup(c, 3.0, 4.9, w=1.0, h=0.95, level=0.75, colour=1.0)
    c.arrow((4.55, 4.35), (3.7, 5.0), color=TANK, width=1.5)
    words(c, 1.95, 6.35, "1 out: 50 mL")
    c.arrow((1.9, 2.75), (4.0, 4.05), color=WATER, width=1.5)
    words(c, 1.45, 3.55, "2 in: 50 mL")
    words(c, 9.7, 5.55, ["Which of the three looks like the working cup?", "Look from above, on white paper."])
    c.path([(7.0, 4.95), (7.0, 4.75), (12.4, 4.75), (12.4, 4.95)], color=GREY, width=0.9)
    says(c, 13.3, 7.4, "drawn, LAB stands for: lab, do not drink")
