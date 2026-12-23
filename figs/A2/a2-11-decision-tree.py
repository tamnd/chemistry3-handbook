"""A2, Chapter 11, fig:noe-decision. Three questions, and the numbers that each answer takes off the list."""

from _a2_11 import FULL, GREY, OUT, figure, page
from _a2_ideas import box, link


def out(c, x, y, w, numbers):
    """A box with struck out numbers."""
    b = box(c, x, y, w, 0.8, "out: " + numbers, colour=OUT)
    c.segment((x - w / 2, y - 0.4), (x + w / 2, y + 0.4), color=OUT, width=1.2)
    return b


@figure("a2-11-decision-tree", size=(FULL, 3.1), aspect="auto", kind="map",
        alt="A tree of three questions. First: how many signals of the ring have a large step? With three the numbers 1, 2, 3 go out, with none "
            "number 4 goes out, and with two six numbers stay, 5 to 10. Second: does the CH3 group see the carbon atom with the OH? If not, "
            "5, 7, 9 and 10 go out, and 6 and 8 stay. Third: is the hydrogen atom beside the CH3 group a doublet? If not, 8 goes out. If "
            "yes, one is left: number 6, carvacrol.")
def tree(c):
    page(c, FULL, 3.1)
    x = 6.73
    a = box(c, x, 6.95, 5.6, 1.4, ["On the list: 1 to 10", "How many ring signals", "have a large step?"])
    b = box(c, x, 4.05, 5.6, 1.4, ["On the list: 5 to 10", r"Does the CH$_3$ group see the", "carbon atom with the OH?"])
    d = box(c, x, 1.15, 5.6, 1.4, ["On the list: 6 and 8", r"Is the H beside the CH$_3$", "group a doublet?"])
    link(c, a, out(c, 1.45, 6.95, 2.4, "1, 2, 3"), "three", side=-1)
    link(c, a, out(c, 12.1, 6.95, 2.2, "4"), "none", side=1)
    link(c, a, b, "two")
    link(c, b, out(c, 12.05, 4.05, 2.7, "5, 7, 9, 10"), "no", side=1)
    link(c, b, d, "yes")
    link(c, d, out(c, 12.1, 1.15, 2.2, "8"), "no", side=1)
    link(c, d, box(c, 1.45, 1.15, 2.4, 0.95, ["6", "carvacrol"], colour=GREY, strong=True), "yes", side=-1)
