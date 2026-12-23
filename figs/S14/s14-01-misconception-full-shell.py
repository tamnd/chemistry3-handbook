"""S14, Chapter 1, fig:tie-full-shell. The story with a wish beside the picture with a pull."""

from _s14_01 import MARK, PULL, cloud, page, panel, sign

from chb.figlib import WIDE, figure


@figure("s14-01-misconception-full-shell", size=(WIDE, 2.15), kind="story",
        alt="Two panels. On the left a chlorine atom has a bubble with the words: I want eight. The panel is crossed out. On the right the plus nucleus of one atom "
            "pulls with an arrow on the electron of the other atom.")
def shell(c):
    page(c, WIDE, 2.15)
    for x in (0.1, 5.5):
        panel(c, x, 0.75, x + 5.1, 5.35)
    c.segment((0.35, 1.0), (4.95, 5.1), color="#B3471B", width=1.6)
    c.circle((1.7, 2.2), 1.05, color="#6B7280", width=0.8, fill="#E5E7EB")
    c.label((1.7, 2.2), r"\mathrm{Cl}", pos="center", size="large")
    c.rounded_rect(2.2, 3.75, 4.9, 4.85, 0.2, color="#6B7280", width=0.9, fill="white")
    c.path([(2.75, 3.75), (2.35, 3.2), (3.1, 3.75)], color="#6B7280", width=0.9, fill="white")
    c.text((3.55, 4.3), "I want eight!", pos="center")
    c.text((2.65, 0.35), "a story", pos="center", color="#B3471B")
    cloud(c, (7.0, 2.9), 1.15)
    cloud(c, (9.1, 2.9), 1.15)
    sign(c, (7.0, 2.9), True, 0.2)
    sign(c, (9.1, 2.9), True, 0.2)
    sign(c, (8.75, 3.7), False, 0.15)
    sign(c, (6.6, 2.1), False, 0.15)
    c.arrow((8.55, 3.62), (7.65, 3.2), color=PULL, width=1.8)
    c.text((8.05, 4.55), "a pull across", pos="center", color=PULL)
    c.text((8.05, 0.35), "the reason", pos="center", color=MARK)
