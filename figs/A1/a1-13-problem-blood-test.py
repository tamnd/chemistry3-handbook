"""A1, Chapter 13, fig:ubg-problem-blood. The person and the method in spring and in autumn, as bars of one standard uncertainty."""

from _a1_13 import END, IODINE, STRUT, W, bar, page
from chb.figlib import FULL, figure

H, K = 1.75, 0.72


@figure("a1-13-problem-blood-test", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two panels. Spring, with a result of 100, and autumn, with a result of 109. Each has a bar of 5 percent for the person and a bar of 3 percent for the method.")
def blood(c):
    page(c, FULL, H)
    for x, head in ((0.2, "in spring: 100"), (W / 2 + 0.15, "in autumn: 109")):
        c.rounded_rect(x, 0.3, x + W / 2 - 0.35, 3.45, 0.12, fill="white", color="light", width=0.9)
        c.text((x + W / 4 - 0.17, 3.95), STRUT + head)
        bar(c, x + 1.75, 2.6, 5 * K, IODINE, 0.6, "5", "person")
        bar(c, x + 1.75, 1.6, 3 * K, END, 0.6, "3", "method")
        c.text((x + 1.75, 0.8), STRUT + "in percent", pos="right", color="mutedtext")
