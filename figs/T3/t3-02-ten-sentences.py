"""T3, Chapter 2, fig:hzx-ten-sentences. Ten sentences that one hears about the same bottle."""

from _t3 import GREY, MASS, page, words
from _t3_02 import WALL, bottle
from chb.figlib import FULL, figure


@figure("t3-02-ten-sentences", size=(FULL, 3.4), kind="drawing",
        alt="Ten numbered sentences in boxes, in two columns, with a bottle between them. 1 It burns. 2 The bottle is open. 3 Its "
            "vapour makes people dizzy. 4 Two people work beside it. 5 It boils at 40 degrees. 6 The window does not open. 7 It "
            "eats holes into steel. 8 Nobody has tested it on lungs. 9 The lid closes badly. 10 It is dangerous.")
def views(c):
    page(c, FULL, 3.4)
    L = ["It burns.", "The bottle is open.", "Its vapour makes people dizzy.", "Two people work beside it.", "It boils at 40 °C.", "The window does not open.",
         "It eats holes into steel.", "Nobody has tested it on lungs.", "The lid closes badly.", "It is dangerous."]
    for i, t in enumerate(L):
        x, y = (0.3 if i % 2 == 0 else 7.6), 7.75 - 1.7 * (i // 2)
        left = i % 2 == 0
        c.rounded_rect(x, y - 0.55, x + 5.6, y + 0.55, 0.15, color=WALL, width=1.0, fill="#FFFFFF")
        words(c, x + 0.25, y, str(i + 1), pos="right", colour=MASS)
        words(c, x + 0.8, y, t, pos="right")
        c.segment((x + 5.6, y) if left else (x, y), (6.25 if left else 7.2, 4.35 + 0.3 * (2 - i // 2)), color=GREY, width=0.7)
    bottle(c, 6.73, 3.3, 0.85, 2.1, lid=False)
