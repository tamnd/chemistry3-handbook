"""E1, Chapter 14, fig:day-opening. An empty page with three lines, a bottle with no label, and a pen."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import FILL, WIDE, figure


@figure("e1-14-empty-page", size=(WIDE, 2.7), kind="drawing",
        alt="An open page with three lines, my thing, my question and my number, and nothing on them. A pen lies across its corner. Beside the page stands a "
            "bottle whose label has only a question mark.")
def empty_page(c):
    page(c, WIDE, 2.7)
    box(c, 0.5, 0.35, 7.3, 6.5, width=1.2)
    c.segment((1.1, 0.35), (1.1, 6.5), color="#E11D48", width=0.6)
    for k in range(13):
        c.segment((0.5, 0.75 + 0.42 * k), (7.3, 0.75 + 0.42 * k), color="light", width=0.5)
    for y, words in ((5.4, "my thing"), (4.14, "my question"), (2.88, "my number")):
        say(c, 1.35, y + 0.2, words, pos="right")
        c.segment((3.5, y - 0.03), (6.9, y - 0.03), color="ink", width=0.9)
    p, q = (4.6, 0.8), (6.8, 2.2)
    c.segment(p, q, color="ink", width=6.5)
    c.segment(p, q, color="#FCD34D", width=4.5)
    c.path([p, (4.22, 0.56), (4.52, 0.92)], closed=True, color="ink", width=0.6, fill="ink")
    x = 9.1
    c.path([(x - 1.05, 0.35), (x + 1.05, 0.35), (x + 1.05, 3.8), (x + 0.4, 4.5), (x - 0.4, 4.5), (x - 1.05, 3.8)], closed=True, color="ink", width=1.2, fill="#E3EAF2", layer=FILL)
    c.rounded_rect(x - 0.5, 4.5, x + 0.5, 5.2, 0.06, color="ink", width=1.1, fill="#9CA3AF")
    box(c, x - 0.8, 1.2, x + 0.8, 3.2, width=0.8)
    c.label((x, 2.2), "?", pos="center", size="Large", math=False)
