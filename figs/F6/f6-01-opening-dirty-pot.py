"""F6, Chapter 1, fig:fcm-opening. A funnel over a wide pot, both cut open, with the crust on the wall, and an empty chair."""

from _f6_01 import CRUST, FULL, GREY, W, chair, figure, funnel, jar, page, pot, say


@figure("f6-01-opening-dirty-pot", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="On the floor of a pit stand a wide clay pot and a narrow jar, cut open. A clay funnel is over the pot. A yellow crust sits on the inner "
            "walls. At the right is an empty chair, and a question mark stands over it.")
def opening(c):
    page(c, FULL, 3.0)
    c.polygon([(0, 0), (W, 0), (W, 0.75), (0, 0.75)], color=None, fill="#EFE6D8")
    c.path([(0, 6.4), (0.7, 6.4), (0.7, 5.2), (1.4, 5.2), (1.4, 4.0), (2.1, 4.0), (2.1, 2.8), (2.8, 2.8), (2.8, 1.7), (3.4, 1.7), (3.4, 0.75), (W, 0.75)],
           color=GREY, width=1.2)
    pot(c, 6.0, 0.75, 1.75, crust=(0.1, 0.72))
    funnel(c, 6.0, 3.3, 1.5, crust=(0.05, 0.75))
    jar(c, 9.0, 0.75, 1.15, crust=(0.05, 0.5))
    say(c, 8.3, 6.1, "crust that nobody washed off", color="#7A5F00")
    c.arrow((8.2, 5.85), (6.95, 4.75), color=CRUST, width=1.1)
    c.arrow((8.4, 5.85), (7.62, 2.65), color=CRUST, width=1.1)
    chair(c, 11.7, 0.75, 1.15)
    say(c, 11.75, 3.75, "?", size="Large", color=GREY)
    say(c, 1.9, 6.1, "stairs into the pit", pos="right", color=GREY)
