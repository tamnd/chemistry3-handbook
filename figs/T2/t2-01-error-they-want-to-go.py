"""T2, Chapter 1, fig:stw-error-they-want-to-go. The wrong picture and the count for the same two boxes."""

from _t2 import GREY, MOLECULES, RIGHT, SUGAR, WRONG, cross, hook, words
from _t2_01 import BACK, MARK, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-error-they-want-to-go", size=(FULL, 2.35), kind="particles",
        alt="On the left all arrows point from the full side to the empty side, with a cross. On the right five molecules go over to "
            "the right and two to the left, with a hook.")
def views(c):
    page(c, FULL, 2.35)
    for x, right in ((0.6, False), (7.2, True)):
        rect(c, x, 1.35, x + 2.85, 4.1, colour=GREY, fill=MOLECULES, k=0.86, width=0.9, layer=BACK)
        rect(c, x + 2.85, 1.35, x + 5.7, 4.1, colour=GREY, fill=MOLECULES, k=0.96, width=0.9, layer=BACK)
        (hook if right else cross)(c, x + 0.2, 4.75)
        words(c, x + 0.55, 4.75, "five over, two back" if right else "\"they go where there is room\"", pos="right", colour=RIGHT if right else WRONG)
        for k, (a, b) in enumerate(((0.45, 0.45), (0.45, 1.05), (0.45, 1.65), (0.45, 2.25), (1.1, 0.75), (1.1, 1.35), (1.1, 1.95), (1.75, 0.45),
                (1.75, 1.5), (1.75, 2.25))):
            c.circle((x + a, 1.35 + b), 0.12, fill=MOLECULES, color=MOLECULES, width=0.5, layer=MARK)
        for a, b in ((3.6, 0.6), (4.9, 0.95), (4.2, 1.7), (5.2, 2.2)):
            c.circle((x + a, 1.35 + b), 0.12, fill=SUGAR, color=SUGAR, width=0.5, layer=MARK)
    c.arrow((2.6, 2.75), (5.3, 2.75), color=WRONG, width=3.0)
    for k in range(5):
        y = 1.7 + 0.5 * k
        c.arrow((7.2 + 2.25, y), (7.2 + 3.3, y), color=MOLECULES, width=1.3)
    for y in (2.45, 2.95):
        c.arrow((7.2 + 4.75, y), (7.2 + 3.45, y), color=SUGAR, width=1.3)
    words(c, 3.45, 0.8, "nobody pulls them", colour=WRONG)
    words(c, 10.05, 0.8, "half of ten, half of four", colour=RIGHT)
