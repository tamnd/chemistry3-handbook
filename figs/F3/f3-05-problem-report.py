"""F3, Chapter 5, fig:bud-problem-report. A page of a report on the iron in a tablet. The numbers are made up."""

from _f3_05 import MEAN

from chb.figlib import WIDE, figure

LINES = (("balance", "0.02"), ("flask", "0.05"), ("pipette", "0.3"), ("standard solution", "0.5"), ("one tablet to another", "0.8"))


@figure("f3-05-problem-report", size=(WIDE, 2.3), kind="drawing",
        alt="A page with the title Iron in a tablet and a table of five lines in percent: balance 0.02, flask 0.05, pipette 0.3, standard solution 0.5, "
            "one tablet to another 0.8. Below stands: The result is good to 0.02 percent, because our balance is.")
def problem_report(c):
    c.polygon([(0, 0), (15, 0), (15, 8.6), (0, 8.6)], width=1.0, fill="white")
    c.text((0.7, 7.9), "Iron in a tablet", pos="right", gap=0)
    c.text((14.3, 7.9), r"$u$, in \%", pos="left", gap=0)
    c.segment((0.7, 7.35), (14.3, 7.35), width=0.8)
    for i, (name, u) in enumerate(LINES):
        y = 6.75 - 0.9 * i
        c.text((0.7, y), name, pos="right", gap=0)
        c.text((14.3, y), u, pos="left", gap=0)
        c.segment((0.7, y - 0.45), (14.3, y - 0.45), color="light", width=0.6)
    c.text((0.7, 1.75), "The result is good to 0.02" + r"\%,", pos="right", gap=0, color=MEAN)
    c.text((0.7, 0.85), "because our balance is.", pos="right", gap=0, color=MEAN)
