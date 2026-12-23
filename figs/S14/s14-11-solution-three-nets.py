"""S14, Chapter 11, fig:gia-solution-three-nets. The three nets of the problem with their names and one atom of each kind picked out."""

from _s14_11 import three_nets

from chb.figlib import FULL, figure


@figure("s14-11-solution-three-nets", size=(FULL, 2.1), kind="structure",
        alt="The three cuts of the problem again. In A one atom is picked out with its 4 lines: diamond or silicon. In B one atom is picked out with 3 lines: graphite. "
            "In C a dark atom is picked out with 4 lines and a light atom with 2 lines: quartz.")
def solution_three_nets(c):
    three_nets(c, 2.1, solved=True)
