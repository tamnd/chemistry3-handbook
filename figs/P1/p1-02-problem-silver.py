"""P1, Chapter 2, fig:mol-problem-silver. A coin of silver and a sheet of silver in a solution of silver ions, on paper."""

from _p1_02 import tint

from chb.figlib import FULL, figure

SILVER = tint("ink", 0.78)


@figure("p1-02-problem-silver", size=(FULL, 2.3), kind="apparatus",
        alt="A glass with a solution of silver ions. On the left a coin of silver hangs in it, joined to the positive pole "
            "of a battery; an arrow shows a silver ion that leaves the coin. On the right a sheet of silver, joined "
            "through a meter to the negative pole; an arrow shows a silver ion that arrives. The meter shows 100 mA.")
def silver(c):
    left, right, water = 0.0, 11.0, 4.2
    c.polygon([(left, 0), (right, 0), (right, water), (left, water)], color=None, fill=tint("accent", 0.88))
    c.path([(left, 5.2), (left, 0), (right, 0), (right, 5.2)], width=1.6)
    c.segment((left, water), (right, water), color="accent", width=0.8)
    c.path([(2.2, 3.4), (2.2, 8.4), (4.0, 8.4)], width=1.1)
    c.circle((2.2, 2.2), 1.25, width=1.0, fill=SILVER)
    c.text((2.2, 2.2), "coin", pos="center", gap=0)
    c.polygon([(8.7, 0.8), (9.05, 0.8), (9.05, 3.6), (8.7, 3.6)], width=0.9, fill=SILVER)
    c.path([(8.88, 3.6), (8.88, 6.6)], width=1.1)
    ion = "\\mathrm{Ag}^+"
    for x0, x1, y in ((3.6, 4.9, 2.9), (7.0, 8.5, 1.6)):
        c.arrow((x0, y), (x1, y), width=1.2, color="#0F6868")
    c.label((5.0, 2.9), ion, pos="right")
    c.label((6.9, 1.6), ion, pos="left")
    c.rounded_rect(4.0, 7.4, 6.4, 9.4, 0.2, width=1.0, fill=tint("ink", 0.88))
    c.label((4.45, 8.4), "+", pos="center", gap=0)
    c.label((5.95, 8.4), "-", pos="center", gap=0)
    c.path([(6.4, 8.4), (7.6, 8.4)], width=1.1)
    c.rounded_rect(7.6, 6.6, 10.4, 9.4, 0.2, width=1.0, fill=tint("ink", 0.88))
    c.rounded_rect(7.85, 7.7, 10.15, 9.0, 0.08, width=0.6, fill="white")
    c.text((9.0, 8.35), "100 mA", pos="center", gap=0)
    c.text((11.6, 2.9), "The coin loses silver.", pos="right", gap=0)
    c.text((11.6, 1.9), "The sheet gains silver.", pos="right", gap=0)
