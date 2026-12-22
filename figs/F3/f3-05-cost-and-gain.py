"""F3, Chapter 5, fig:bud-cost-and-gain. Five ways to spend an afternoon: minutes against the total that is left."""

from _f3_05 import CHANGES, LATER, MEAN, READ, TOTAL, total

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PLACE = {"temperature to 0.3 °C": (2.5, 0.22, "right"), "20 fills": (2.5, -0.17, "right"), "ten coins": (0, -0.28, "center"),
         "better balance": (0, -0.28, "center"), "ten syringes": (0, -0.28, "center")}


@figure("f3-05-cost-and-gain", size=(FULL * 0.9, 2.4), aspect="auto", kind="graph",
        alt="Points on a graph of the total in percent against the work in minutes. Measuring the temperature takes 5 minutes and leaves "
            "2.62 percent, 20 fills take 15 and leave 2.59, ten coins 10 and 2.36, a better balance 60 and 2.35, ten syringes 60 and "
            "1.40. A dashed line at 2.62 is the total of today.")
def cost_and_gain(c):
    f = ph.Frame(c, (0, 72), (0, 3.1))
    f.axes("", "", xticks=(0, 15, 30, 45, 60), yticks=(0, 1, 2, 3), over=(0, 0))
    c.text(f(36, -0.62), "work, in minutes", pos="center")
    c.text(f(0, 3.3), r"total, in \%", pos="right", gap=0)
    c.segment(f(0, TOTAL), f(72, TOTAL), color=LATER, width=0.9, dash="dashed")
    c.text(f(72, 2.8), "today", pos="left", gap=0, color=LATER)
    for name, minutes, lines, words in CHANGES:
        y = total(lines.values())
        colour = MEAN if name in ("ten coins", "ten syringes") else READ
        c.point(f(minutes, y), color=colour, r=3.2)
        dx, dy, pos = PLACE[name]
        c.text(f(minutes + dx, y + dy), name if name.startswith("temp") else f"{name}, {words}", pos=pos, gap=0, color=colour)
