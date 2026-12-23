"""S14, Chapter 11, fig:gia-problem-three-nets. Flat cuts through three nets, without names."""

from _s14_11 import three_nets

from chb.figlib import FULL, figure


@figure("s14-11-problem-three-nets", size=(FULL, 1.75), kind="structure",
        alt="Three cuts, A, B and C. A: dark balls in rows and columns, each with four lines to the next dark balls. B: dark balls in rings of six, each with three lines. "
            "C: dark balls in rows and columns, each with four lines, and a light ball sits on each line between two dark ones. In all three the lines go on to the frame.")
def problem_three_nets(c):
    three_nets(c, 1.75)
