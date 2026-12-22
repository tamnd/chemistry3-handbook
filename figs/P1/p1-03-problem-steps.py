"""P1, Chapter 3, fig:lim-problem-steps. Five steps to a medicine, each with its own yield."""

from _p1_03 import MARK, bar

from chb.figlib import FULL, figure, tint

YIELDS = (90, 85, 50, 90, 80)

ALT = ("Five bars of the same height, one for each step. The filled part is what the step leaves of what it gets: 90, 85, "
       "50, 90 and 80 percent.")


@figure("p1-03-problem-steps", size=(FULL, 1.75), alt=ALT, kind="graph")
def problem_steps(c):
    h, step, w = 2.2, 2.7, 1.4
    for i, y in enumerate(YIELDS):
        x = step * i
        bar(c, x, 0, x + w, h, width=0.8, dash="dashed")
        bar(c, x, 0, x + w, h * y / 100, width=0.9, color=MARK, fill=tint(MARK, 0.6))
        c.text((x + w / 2, h * y / 200), f"{y} \\%")
        c.text((x + w / 2, -0.35), f"step {i + 1}")
        if i:
            c.arrow((x - step + w + 0.25, h / 2), (x - 0.25, h / 2), width=1.1)
