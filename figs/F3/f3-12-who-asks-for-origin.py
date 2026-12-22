"""F3, Chapter 12, fig:awt-who-asks-for-origin. Three waters and the question that is put to their hydrogen: the uses named in
refs/usgsranges2002.yaml, pages 5 and 6."""

from _f3_12 import HEAVY, JUICE, LIGHT, tint, tumbler

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f3-12-who-asks-for-origin", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures. A glass of juice with the question whether its water comes from the fruit or from a tap. A long core "
            "of ice, cut into pieces, with the question whether the snow fell in a warm or in a cold time. A well with ground "
            "water below, with the question where this water fell as rain.")
def who_asks(c):
    for x, head, lines in ((1.9, "a glass of juice", ("From the fruit", "or from a tap?")), (7.2, "a core of ice", ("From a warm time", "or from a cold one?")),
                           (12.6, "a well", ("Where did this", "water fall as rain?"))):
        c.text((x, 5.0), head)
        for k, words in enumerate(lines):
            c.text((x, 0.55 - 0.48 * k), words, color=HEAVY)
    tumbler(c, 1.9, 1.5, 1.8, 2.6, JUICE)
    for k in range(6):
        a = 4.75 + 0.82 * k
        c.polygon([(a, 2.3), (a + 0.76, 2.3), (a + 0.76, 3.1), (a, 3.1)], fill=tint(LIGHT, 0.85 - 0.1 * (k % 3)), color=LIGHT, width=0.8)
    c.polygon([(10.5, 1.4), (14.7, 1.4), (14.7, 3.4), (10.5, 3.4)], fill="#C9BE9F", color=None)
    c.polygon([(10.5, 1.4), (14.7, 1.4), (14.7, 2.1), (10.5, 2.1)], fill="#A9C6D9", color=None)
    c.polygon([(12.3, 2.1), (12.9, 2.1), (12.9, 3.4), (12.3, 3.4)], fill="#FFFFFF", color=None)
    c.polygon([(12.3, 1.7), (12.9, 1.7), (12.9, 2.1), (12.3, 2.1)], fill="#A9C6D9", color=None)
    c.path([(12.3, 3.85), (12.3, 1.7), (12.9, 1.7), (12.9, 3.85)], width=1.0)
    c.path([(12.05, 3.85), (12.6, 4.4), (13.15, 3.85)], closed=True, fill="#8C6B4A", color="#8C6B4A", width=0.6)
