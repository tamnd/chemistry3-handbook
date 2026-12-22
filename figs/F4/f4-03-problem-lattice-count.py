"""F4, Chapter 3, fig:sal-problem-cell. One cell of calcium fluoride with letters in place of the symbols. In this structure
the calcium ions sit at the corners and in the faces, and the fluoride ions at one quarter and three quarters."""

import itertools

from chb.figlib import WIDE, crystal, figure

FCC = [(0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0)]
CELL = crystal.Crystal([("Ca^2+", p) for p in FCC] + [("F-", p) for p in itertools.product((0.25, 0.75), repeat=3)])


@figure("f4-03-problem-lattice-count", size=(WIDE, 2.7), view=(24, 16), kind="crystal",
        alt="A cube. Large balls sit at its eight corners and in the middle of its six faces. Eight small balls sit inside, "
            "one in the middle of each eighth of the cube.")
def problem_lattice_count(c):
    n = crystal.draw(c, CELL, r={"Ca^2+": 0.085, "F-": 0.055}, show="none")
    assert n["Ca^2+"] == 4 and n["F-"] == 8
