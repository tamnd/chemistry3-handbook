"""S14, Chapter 2, fig:giv-problem-wrong-lattice. A floor of salt with two ions at wrong places."""

from _s14_02 import floor, page

from chb.figlib import figure


@figure("s14-02-problem-wrong-lattice", size=(3.2, 2.45), kind="crystal",
        alt="A floor of 30 ions in five rows of six. In the second row the third ion is a plus and the fourth is a minus, and the other ions take turns without a mistake.")
def problem_wrong_lattice(c):
    page(c, 3.2, 2.45)
    at = floor(c, 1.0, 5.4, 5, 6, 1.2, r=(0.3, 0.42), swap={(1, 2), (1, 3)})
    assert len(at) == 30
