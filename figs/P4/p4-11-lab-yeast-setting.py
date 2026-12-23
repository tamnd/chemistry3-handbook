"""P4, Chapter 11, fig:hel-lab-yeast-setting. Four labelled cups, one of them on the scale, and the phone at the side."""

from _p4_11 import FORWARD, FULL, WATER, cup, page, tint

from chb.figlib import figure


@figure("p4-11-lab-yeast-setting", size=(FULL, 2.6), kind="apparatus",
        alt="A table from the side. On the left a phone leans against a book and looks at the number of a pocket scale. On the scale stands a wide "
            "open cup with the label 1 and foam in it. To the right stand three more cups with the labels 2, 3 and 4, each with a little clear "
            "liquid, and safety glasses.")
def setting(c):
    page(c, FULL, 2.6)
    c.segment((0, 0.75), (13.46, 0.75), width=1.2)
    c.path([(2.75, 0.75), (6.4, 0.75), (6.4, 1.35), (3.25, 1.35)], closed=True, width=0.9, fill=tint("ink", 0.86))
    c.path([(2.85, 0.86), (3.17, 1.25)], color=FORWARD, width=3.0)
    cup(c, 4.85, 1.37, 2.3, 2.6, 0.13, 0.42, "1", seed=8, label_y=0.72)
    c.path([(0.35, 0.75), (0.7, 0.75), (0.7, 2.2), (0.35, 2.2)], closed=True, width=0.8, fill=tint("ink", 0.75))
    c.path([(0.95, 0.78), (1.09, 0.83), (0.85, 2.3), (0.71, 2.25)], closed=True, width=0.8, fill=tint("ink", 0.35))
    for y in (0.9, 1.22):
        c.segment((0.95, 1.95), (2.95, y), color=FORWARD, width=0.6, dash="dashed")
    for i, x in enumerate((7.55, 9.35, 11.15)):
        cup(c, x, 0.75, 1.65, 2.1, 0.13, 0, str(i + 2), label_y=0.6)
    for x in (12.42, 13.02):
        c.rounded_rect(x - 0.25, 0.8, x + 0.25, 1.15, 0.1, width=1.0, fill=tint(WATER, 0.9))
    c.rounded_rect(0.35, 3.5, 2.95, 4.6, 0.15, color=FORWARD, width=0.9, fill="white")
    c.text((1.65, 4.05), "96.39 g", pos="center", tick=True)
    c.text((0.3, 5.0), "what the phone sees", pos="right", gap=0, color=FORWARD)
    c.segment((1.2, 3.5), (1.0, 2.35), color=FORWARD, width=0.5)
    c.text((4.85, 5.0), "with yeast, it foams", pos="center")
    c.text((9.35, 3.6), "the next cups, no yeast in them yet", pos="center")
    for x, words in ((0.8, "phone"), (4.6, "scale"), (9.35, "wide open cups, half a litre"), (12.72, "glasses")):
        c.text((x, 0.35), words, pos="center")
