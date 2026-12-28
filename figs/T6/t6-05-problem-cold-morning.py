"""T6, Chapter 5, fig:hys-problem-cold-morning. Two nights of a tank that runs hot with a feed of 290 K. The feed gets colder between 22 and 10 o'clock."""

import math

from _t6 import MADE, REMOVED, curve, page, plot, says, words
from _t6_05 import road, same, share, states, tag

from chb.figlib import FULL, figure

def feed(depth):
    return lambda s: 290 - depth * math.sin(math.pi * (s / 3600 - 4) / 12) if 4 < s / 3600 < 16 else 290


START = states(290)[-1]
same(START, 407.6, 1)
NIGHTS = [road(START, share(START), 24 * 3600, feed=feed(d), step=2) for d in (16, 23)]
same(NIGHTS[0][-1][1], 408, 0)
same(NIGHTS[1][-1][1], 290, 0)
OFF = next(s for s, t, _ in NIGHTS[1] if t < 340) / 3600
assert 7.6 < OFF < 8


@figure("t6-05-problem-cold-morning", size=(FULL, 3.4), kind="graph",
        alt="Two graphs side by side from 18 to 18 o'clock. In each a red or blue line for the tank and a thin black line for the "
            "feed. In the first night the feed falls from 290 to 274 kelvins at 4 o'clock, and the tank goes down a little and "
            "comes back to 408 kelvins. In the second night the feed falls to 267 kelvins. Shortly before 2 o'clock the tank falls "
            "to about 270 kelvins and stays cold until 18 o'clock.")
def views(c):
    page(c, FULL, 3.4)
    for x0, rows, d, title in ((1.4, NIGHTS[0], 16, "first night"), (7.9, NIGHTS[1], 23, "second night")):
        at = plot(c, (x0, 1.4, x0 + 5.0, 6.9), (0, 24), (255, 430), (0, 4, 8, 12, 16, 20, 24), (260, 300, 340, 380, 420), "time of day", "temperature, K", tick=lambda u: f"{(18 + u) % 24 or 24}")
        f = feed(d)
        curve(c, at, lambda h: f(3600 * h), 0, 24, colour="ink", width=1.2)
        hot = [at(s / 3600, t) for s, t, _ in rows[::20] if t > 340]
        cold = [at(s / 3600, t) for s, t, _ in rows[::20] if t <= 340]
        c.path(hot, color=MADE, width=2.4)
        if cold:
            c.path([hot[-1], *cold], color=REMOVED, width=2.4)
        words(c, x0 + 3.3, 7.95, title)
        tag(c, at(3, 420), "tank", colour=MADE)
        tag(c, at(3, 302), "feed")
    tag(c, at(17, 306), "tank", colour=REMOVED)
    says(c, 13.2, 0.3, "computed")
