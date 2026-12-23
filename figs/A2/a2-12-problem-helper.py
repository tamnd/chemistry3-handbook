"""A2, Chapter 12, fig:hnd-problem-helper. The two OCH3 lines of the exercise, with their areas."""

from _a2_12 import FULL, figure, page, two_lines, words


@figure("a2-12-problem-helper", size=(0.7 * FULL, 1.9), aspect="auto", kind="spectrum",
        alt="Two single lines over one axis. The left one has the area 1.00 and the right one 0.14.")
def helper(c):
    page(c, 0.7 * FULL, 1.9)
    two_lines(c, 0.4, 9.0, 0.95, 3.2, 1.00, 0.14, most=1.0)
    words(c, 4.7, 0.4, r"OCH$_3$ lines of the two products", "mutedtext")
