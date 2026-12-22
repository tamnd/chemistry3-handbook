"""F2, Chapter 3, fig:eha-forty-nine. Days until the eye was healed, from the abstract of Ikeda and others, 2006."""

from _f2_03 import GLASS, LIQUID

from chb.figlib import WIDE, figure, tint

DAYS = [(49, "rinsed at once", 8, GLASS), (29, "not rinsed", 29, LIQUID)]
assert DAYS[1][2] / DAYS[0][2] > 3


@figure("f2-03-forty-nine-and-twenty-nine", size=(WIDE, 1.55), kind="graph", aspect="auto",
        alt="Two bars on a line of days from 0 to 30. The 49 eyes that were rinsed at once healed in 8 days as a mean. The 29 eyes that were not rinsed needed 29 days.")
def days(c):
    c.number_line(0, 30, 5, arrows="", over=1.2)
    for i, (n, words, d, colour) in enumerate(DAYS):
        y = 2.1 - 1.35 * i
        c.polygon([(0, y - 0.42), (d, y - 0.42), (d, y + 0.42), (0, y + 0.42)], fill=tint(colour, 0.5), color=colour, width=0.8)
        c.text((-0.5, y), f"{n} eyes, {words}", pos="left", gap=3)
        c.text((d, y), f"{d} days", pos="right" if i == 0 else "left", gap=4)
    c.text((15, -0.3), "days until healed, mean", pos="below", gap=3)
