"""E1, Chapter 14, fig:day-repeat-it. Your page and the page of a friend: two bands that do not touch."""

from _e1 import page
from _e1_14 import say

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


def person(c, x, y, coat, hair):
    c.circle((x, y + 0.95), 0.27, color="ink", width=0.9, fill="#D9A27E")
    c.path([(x - 0.27, y + 1.0), (x - 0.2, y + 1.25), (x, y + 1.33), (x + 0.2, y + 1.25), (x + 0.27, y + 1.0), (x, y + 1.13)], closed=True, color="ink", width=0.7, fill=hair)
    c.path([(x - 0.5, y), (x + 0.5, y), (x + 0.4, y + 0.55), (x + 0.15, y + 0.67), (x - 0.15, y + 0.67), (x - 0.4, y + 0.55)], closed=True, color="ink", width=0.9, fill=coat)


@figure("e1-14-repeat-it", size=(FULL, 2.25), kind="graph",
        alt="Two people beside one line of numbers, the litres that a tap loses in a day. You, between 9 and 11 in the morning: 11.5 plus or minus 0.2. Your friend, at 11 at "
            "night: 14.1 plus or minus 0.2. The two bands are far apart.")
def repeat_it(c):
    page(c, FULL, 2.25)
    f = ph.Frame(c, (10, 15), (0, 2), box=(4.6, 1.2, 12.8, 5.2))
    f.axes("", "", xticks=[10, 11, 12, 13, 14, 15], yticks=[])
    say(c, 8.7, 0.35, "litres that the tap loses in one day")
    for y, who, when, v, fill, colour, coat, hair in ((1.5, "you", "9 to 11 in the morning", 11.5, "#9DB4E0", "#1D4ED8", "#9DB4E0", "#4B3621"),
                                                      (0.5, "your friend", "11 at night", 14.1, "#F6C9A0", "#B45309", "#F6C9A0", "#1F2937")):
        c.path([f(v - 0.2, y - 0.3), f(v + 0.2, y - 0.3), f(v + 0.2, y + 0.3), f(v - 0.2, y + 0.3)], closed=True, color=colour, width=0.6, fill=fill, layer=FILL)
        c.segment(f(v, y - 0.3), f(v, y + 0.3), color=colour, width=1.8)
        side = 1 if v < 13 else -1
        say(c, f(v + 0.35 * side, y)[0], f(0, y)[1], f"{v} ± 0.2", colour, pos="right" if side > 0 else "left")
        person(c, 0.65, f(0, y)[1] - 0.65, coat, hair)
        say(c, 1.4, f(0, y)[1] + 0.25, who, pos="right")
        say(c, 1.4, f(0, y)[1] - 0.25, when, "muted", pos="right")
