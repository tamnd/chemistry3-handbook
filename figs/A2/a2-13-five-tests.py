"""A2, Chapter 13, fig:wrg-five-tests. Five tests for a verdict, with the question of each and the case that it would have caught."""

from _a2_13 import A, FULL, cells, figure, page


@figure("a2-13-five-tests", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="A table with five rows. 1, a suspect outside the list: which structures are missing; the hexacyclinol of today was "
            "on no list. 2, a line without an atom: aquatolide, two neighbours without a coupling. 3, a forecast: hexacyclinol, 23 lines "
            "computed in 2006. 4, a wider error: suspects A and B, 1.6 million to one becomes 35 to one. 5, another reader: "
            "aquatolide, read again after 23 years.")
def five_tests(c):
    page(c, FULL, 2.7)
    cells(c, 0.05, 6.8, (0.75, 3.9, 4.35, 4.35), (0.65,) + (1.2,) * 5, [
        ["", "test", "what you ask", "the case it would have caught"],
        ["1", ["a suspect", "outside the list"], ["Which two structures", "are missing here?"], ["hexacyclinol: the structure", "of today was on no list"]],
        ["2", ["a line that", "nothing explains"], ["Which atom", "makes you?"], ["aquatolide: two neighbours", "without a coupling"]],
        ["3", ["a forecast", "of a new experiment"], ["What must I see,", "and what would a rival give?"], ["hexacyclinol: 23 lines,", "computed in 2006"]],
        ["4", ["a wider error"], ["Does the verdict", r"live at twice the $\sigma$?"], ["suspects A and B: from", "1.6 million to 35 to one"]],
        ["5", ["another reader"], ["What do you see?"], ["aquatolide: read again", "after 23 years"]]], left=(1, 2, 3), colours={(k, 0): A for k in range(1, 6)})
