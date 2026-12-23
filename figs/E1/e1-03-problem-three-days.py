"""E1, Chapter 3, fig:tee-exr-days. Meals and sweets on the days of three children."""

from _e1 import page, tint
from _e1_03 import ACID, HYDROXIDE, STRUT, minutes_below

from chb.figlib import FULL, figure

MEALS = (7.5, 12.5, 18.5)
DAYS = (("Mia", ()), ("Tom", tuple(14 + 0.5 * k for k in range(6))), ("Lena", (15.0,)))
assert all(abs(minutes_below([60 * t for t in MEALS + s]) - m) < 0.15 for (_, s), m in zip(DAYS, (24.6, 73.8, 32.8)))


@figure("e1-03-problem-three-days", size=(FULL, 2.2), kind="graph",
        alt="Three lines of time from 6 in the morning to 10 in the evening. Mia has three meals. Tom has three meals and six sweets, half an hour apart, from 2 pm on. Lena has "
            "three meals and six sweets at once at 3 pm.")
def days(c):
    page(c, FULL, 2.2)
    X = lambda h: 1.6 + 0.7 * (h - 6)
    for k, (name, sweets) in enumerate(DAYS):
        y = 4.3 - 1.25 * k
        c.text((0.3, y), STRUT + name, pos="right", gap=0)
        c.segment((X(6), y), (X(22), y), color="muted", width=0.8)
        for m in MEALS:
            c.circle((X(m), y), 0.2, color=HYDROXIDE, width=0.9, fill=tint(HYDROXIDE, 0.45))
        for s in sweets:
            for j in range(6 if len(sweets) == 1 else 1):
                p = (X(s) + (0.21 * (j % 2) if len(sweets) == 1 else 0), y + 0.21 * (j // 2))
                c.path([(p[0] - 0.09, p[1] - 0.09), (p[0] + 0.09, p[1] - 0.09), (p[0] + 0.09, p[1] + 0.09), (p[0] - 0.09, p[1] + 0.09)], closed=True, color=ACID, width=0.8,
                       fill=tint(ACID, 0.4))
    for h in range(6, 23, 2):
        c.text((X(h), 1.0), STRUT + str(h))
        c.path([(X(h), 1.25), (X(h), 4.75)], color="light", width=0.5, dash="dotted")
    c.text((X(14), 0.52), STRUT + "hour of the day")
    c.circle((4.6, 5.2), 0.2, color=HYDROXIDE, width=0.9, fill=tint(HYDROXIDE, 0.45))
    c.text((4.95, 5.2), STRUT + "a meal", pos="right", gap=0)
    c.path([(7.6, 5.11), (7.78, 5.11), (7.78, 5.29), (7.6, 5.29)], closed=True, color=ACID, width=0.8, fill=tint(ACID, 0.4))
    c.text((8.0, 5.2), STRUT + "a sweet", pos="right", gap=0)
