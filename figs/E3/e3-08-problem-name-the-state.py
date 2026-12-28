"""E3, Chapter 8. Problem: name the state."""

from _e3_08 import FULL, figure, page, side, words


@figure("e3-08-problem-name-the-state", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="The haem from the side four times, with a histidine below. A has water above the iron, B a molecule of oxygen, C "
             "a molecule of NO, and D nobody. The charge of the iron is not given.")
def problem_name_the_state(c):
    page(c, FULL, 2.1)
    for x, guest, name in ((1.75, "H2O", "A"), (5.05, "O2", "B"), (8.4, "NO", "C"), (11.7, None, "D")):
        side(c, x, 3.0, 1.1, guest)
        words(c, x, 0.75, name)
    words(c, 9.1, 4.4, "NO", pos="right", color="mutedtext")
    words(c, 5.75, 4.4, "O$_2$", pos="right", color="mutedtext")
    words(c, 2.4, 4.4, "H$_2$O", pos="right", color="mutedtext")
