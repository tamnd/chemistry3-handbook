"""F6, Chapter 1, fig:fcm-oldest. How "the oldest" moves with the year of the paper. The age is counted from the year 2000.

Beer: Wang and others 2016 (about 5,000 years), Wang and others 2021 (9,000 to 8,700). Egyptian blue: 2004 (about 2600 BCE) and 2016 (about 3250 BCE), after the
encyclopedia page. Tin bronze: late 4th millennium BCE, no year in our source; 2013 (about 4650 BCE)."""

from _f6_01 import BLUE, COPPER, CRUST, FULL, GREY, figure, page, say

from chb.figlib import physics as ph

KINDS = (("beer", "#7A5F00", ((2016, 5000), (2021, 8850))), ("Egyptian blue", BLUE, ((2004, 4600), (2016, 5250))), ("bronze with tin", COPPER, ((None, 5200), (2013, 6650))))


def mark(c, p, kind, colour, hollow=False):
    x, y = p
    fill, r = "white" if hollow else colour, 0.12
    if kind == 0:
        c.circle((x, y), r, color=colour, fill=fill, width=1.4)
    elif kind == 1:
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color=colour, fill=fill, width=1.4)
    else:
        c.polygon([(x, y + 1.4 * r), (x + 1.3 * r, y - r), (x - 1.3 * r, y - r)], color=colour, fill=fill, width=1.4)


@figure("f6-01-oldest-found", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="To the right the year of the paper, from 2000 to 2025; downwards the age of the find, from 4000 to 10000 years. Beer goes from 5000 years in 2016 to about 8850 in 2021. Egyptian blue goes from "
            "4600 in 2004 to 5250 in 2016. Bronze with tin goes from about 5200, with no year, to 6650 in 2013. All three lines go down.")
def oldest(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (2000, 2025), (10000, 4000), box=(3.5, 0.4, 12.6, 5.6))
    for t in range(2000, 2026, 5):
        c.segment(f(t, 10000), f(t, 4000), color="light", width=0.6)
        say(c, f(t, 4000)[0], 5.95, str(t), color=GREY)
    for a in range(4000, 10001, 2000):
        c.segment(f(2000, a), f(2025, a), color="light", width=0.6)
        say(c, 1.35, f(2000, a)[1], f"{a:,}", pos="left", color=GREY)
    c.path([f(2000, 4000), (13.1, 5.6)], color="ink", width=0.9, arrow="->")
    c.path([(3.5, 5.6), (3.5, 0.15)], color="ink", width=0.9, arrow="->")
    say(c, 12.95, 6.6, "year of the paper", pos="left")
    say(c, 0.1, 6.6, "age of the find in years", pos="right")
    say(c, 2.2, 5.95, "no year", color=GREY)
    for k, (name, colour, points) in enumerate(KINDS):
        p = [(2.2, f(2000, a)[1]) if t is None else tuple(f(t, a)) for t, a in points]
        c.path([(p[0][0] + 0.2, p[0][1] - 0.1), (p[1][0] - 0.12, p[1][1] + 0.12)] if k else [(p[0][0] + 0.06, p[0][1] - 0.18), (p[1][0] - 0.06, p[1][1] + 0.2)], color=colour, width=1.4, arrow="->",
               dash="dashed" if k == 2 else "solid")
        for (t, a), q in zip(points, p, strict=True):
            mark(c, q, k, colour, hollow=t is None)
    say(c, f(2021, 8850)[0] + 0.3, f(2021, 8850)[1], "beer", pos="right", color="#7A5F00")
    say(c, f(2016, 5250)[0] + 0.3, f(2016, 5250)[1] - 0.05, "Egyptian blue", pos="right", color=BLUE)
    say(c, f(2013, 6650)[0] - 0.25, f(2013, 6650)[1] - 0.3, "bronze with tin", pos="left", color=COPPER)
