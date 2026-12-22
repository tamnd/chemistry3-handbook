"""F3, Chapter 5, fig:bud-problem-put-the-finger. Six lines of a budget. The numbers are made up."""

from _f3_05 import READ, bar

from chb.figlib import WIDE, figure

SIX = (("A", 1.8), ("B", 1.5), ("C", 0.5), ("D", 0.4), ("E", 0.2), ("F", 0.1))


@figure("f3-05-problem-put-the-finger", size=(WIDE, 1.7), kind="graph",
        alt="Six bars in percent: A 1.8, B 1.5, C 0.5, D 0.4, E 0.2, F 0.1.")
def problem_put_the_finger(c):
    unit = 6.0
    for i, (name, u) in enumerate(SIX):
        bar(c, 0, -i, u * unit, 0.62, READ)
        c.text((-0.35, -i), name)
        c.text((u * unit + 0.2, -i), f"{u}" + r"\%", pos="right", gap=0, color=READ)
    c.segment((0, 0.5), (0, -5.5), width=0.7)
