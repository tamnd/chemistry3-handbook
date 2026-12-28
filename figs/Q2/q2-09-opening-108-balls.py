"""Q2, Chapter 9, fig:spr-opening. The box of the first run at the start and after ten picoseconds."""

from _q2_09 import FULL, arrow, box_in_space, page, places, words

from chb.figlib import figure


@figure("q2-09-opening-108-balls", size=(FULL, 2.75), kind="particles",
        alt="Two boxes in space with 108 balls each. In the left box the balls stand in straight rows. In the right box the same "
            "balls lie without any rows, some close together, with small gaps between them. An arrow between the boxes has the words "
            "ten picoseconds.")
def fig(c):
    page(c, FULL, 2.75)
    a, b = places("first", 0), places("first", 10)
    assert len(a) == len(b) == 108
    box_in_space(c, a, (3.2, 3.4), 2.0)
    box_in_space(c, b, (10.2, 3.4), 2.0)
    arrow(c, (6.1, 3.4), (7.3, 3.4), width=1.4)
    words(c, 6.7, 4.35, "10 ps")
    words(c, 3.2, 0.45, "the start: good order")
    words(c, 10.2, 0.45, "the same 108 balls later")
