"""T4, Chapter 2, fig:fed-what-stops-the-growth. Four reasons why a plant does not grow for ever."""

from _t4_02 import FILL, FULL, GREY, MASS, WRONG, arrow, box, cross, figure, page, rect, tank, tint, truck, unit, words


@figure("t4-02-what-stops-the-growth", size=(FULL, 2.9), kind="drawing",
        alt="Four panels. The road: a wide vessel on a truck is too high for a bridge. The crane: a hook with a load. The buyer: one large pile and few trucks. The risk: one plant stops, and everything stops.")
def views(c):
    page(c, FULL, 2.9)
    for k, (title, low) in enumerate((("the road", ["too wide", "for the bridge"]), ("the crane", ["too heavy", "for the hook"]), ("the buyer", ["more tonnes", "than buyers"]), ("the risk", ["one stop,", "and all stops"]))):
        x = 0.15 + 3.37 * k
        box(c, x, 1.6, x + 3.18, 6.3)
        words(c, x + 1.59, 6.8, title)
        words(c, x + 1.59, 0.8, low, colour="mutedtext")
    c.segment((0.3, 2.1), (3.2, 2.1), color=GREY, width=1.0)                                 # the road
    c.path([(2.25, 2.1), (2.25, 4.3), (3.25, 4.3)], color="ink", width=2.6)
    truck(c, 0.45, 2.1, 0.55)
    tank(c, 1.05, 2.65, 0.55, h=2.2)
    cross(c, 2.0, 4.95)
    c.path([(3.9, 2.1), (3.9, 5.8), (6.2, 5.8)], color="ink", width=2.6)                     # the crane
    c.segment((3.9, 5.1), (4.6, 5.8), color="ink", width=1.2)
    c.segment((5.7, 5.8), (5.7, 4.6), color="ink", width=1.0)
    tank(c, 5.7, 2.5, 0.6, h=1.8)
    c.segment((5.1, 4.35), (5.7, 4.75), color="ink", width=1.0)
    c.segment((6.3, 4.35), (5.7, 4.75), color="ink", width=1.0)
    c.segment((3.7, 2.1), (6.5, 2.1), color=GREY, width=1.0)
    c.path([(7.1, 2.4), (8.35, 5.0), (9.6, 2.4)], closed=True, color=MASS, width=1.0, fill=tint(MASS, 0.7), layer=FILL)      # the buyer
    truck(c, 8.7, 2.1, 0.45)
    c.segment((7.0, 2.1), (9.95, 2.1), color=GREY, width=1.0)
    unit(c, 11.9, 4.9, "plant", w=1.5, h=0.9, colour=WRONG, strong=True)                     # the risk
    cross(c, 12.95, 5.55)
    for a in (10.95, 11.9, 12.85):
        arrow(c, [(11.9, 4.4), (a, 3.2)], colour=GREY, dash="dashed")
        rect(c, a - 0.35, 2.4, a + 0.35, 3.1, colour=GREY, fill=GREY, k=0.85)
