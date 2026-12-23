"""E1, Chapter 5, fig:tea-your-half. Half-lives of caffeine in groups of people, from three papers."""

from _e1_05 import AMBER, CAFFEINE, TEAL, page, ruler, say

from chb.figlib import FULL, figure

ROWS = (("smokers", 3.5, None, AMBER), ("people who do not smoke", 6.0, None, AMBER), ("healthy adults", 3.4, (2, 5), TEAL), ("pregnant women", 8.3, (3, 16), CAFFEINE),
        ("the last four weeks of a pregnancy", 10.5, None, CAFFEINE))


@figure("e1-05-your-half-is-not-mine", size=(FULL, 2.2), kind="graph",
        alt="Mean half-lives in hours: smokers 3.5, people who do not smoke 6.0, healthy adults 3.4 with a range from 2 to 5, pregnant women 8.3 with a range from 3 to 16, the last four "
            "weeks of a pregnancy 10.5.")
def halves(c):
    page(c, FULL, 2.2)
    x0, k = 6.1, 0.42
    ruler(c, x0, k, (0, 4, 8, 12, 16), 0.75, 4.95, "h")
    say(c, x0, 5.25, "time in which half of the caffeine goes", "mutedtext", "right")
    for i, (name, v, span, colour) in enumerate(ROWS):
        y = 4.5 - 0.8 * i
        say(c, x0 - 0.2, y, name, pos="left")
        if span:
            c.segment((x0 + k * span[0], y), (x0 + k * span[1], y), color=colour, width=1.8)
            for s in span:
                c.segment((x0 + k * s, y - 0.13), (x0 + k * s, y + 0.13), color=colour, width=1.4)
        c.circle((x0 + k * v, y), 0.12, color=colour, width=0.8, fill=colour)
        say(c, x0 + k * v + (0 if span else 0.25), y + (0.33 if span else 0), f"{v:.1f}", pos="center" if span else "right")
