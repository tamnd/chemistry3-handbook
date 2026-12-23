"""P3, Chapter 14, fig:cou-gas-in-a-furnace. What wüstite needs and what hot coal supplies."""

from _p3_14 import (
    CARBON,
    FULL,
    UP,
    burning_co,
    coal_gives,
    crossing,
    figure,
    needs,
    page,
    pl,
    tint,
    words,
)

H = 3.2


def need(t):
    return 100 * needs(burning_co, t)


def supply(t):
    return 100 * coal_gives(t)


MEET = crossing(need, supply, 800, 1100)
assert abs(MEET - 964) < 1.5


@figure("p3-14-gas-in-a-furnace", size=(FULL, H), kind="graph",
        alt="The share of carbon monoxide in per cent against the temperature from 700 to 1400 K. The curve of what wüstite needs climbs slowly from 33 to 72 per cent. The curve of what hot coal supplies climbs steeply from 2 per cent at 700 K to 98 at 1200 K. "
            "They cross at 964 K and 57 per cent. To the right of the crossing the space between the curves is shaded, and there iron forms.")
def furnace(c):
    page(c, FULL, H)
    f = pl.Frame(c, (700, 1400), (0, 100), box=(1.4, 0.95, 9.6, 7.1))
    f.axes("T", "\\mathrm{share\\ of\\ CO}", "K", "\\%", xticks=range(700, 1401, 100), yticks=range(0, 101, 20), over=0.25)
    ts = [MEET + k * (1400 - MEET) / 60 for k in range(61)]
    c.path([tuple(f(t, supply(t))) for t in ts] + [tuple(f(t, need(t))) for t in reversed(ts)], closed=True, color=None, fill=tint(UP, 0.85))
    f.curve(need, 700, 1400, color=UP, width=2.2)
    f.curve(supply, 700, 1400, color=CARBON, width=2.2)
    c.points([f(MEET, need(MEET))], r=3.2, color="ink")
    words(c, f(MEET - 12, need(MEET) + 7), f"{MEET:.0f} K", pos="left")
    words(c, f(1200, 84), "iron forms", colour=UP)
    words(c, f(1180, 40), "iron turns into wüstite", colour="mutedtext")
    words(c, f(1410, need(1400)), ["what wüstite", "needs"], pos="right", colour=UP)
    words(c, f(1410, 97), ["what hot coal", "supplies"], pos="right", colour=CARBON)
