"""S1, Chapter 4, fig:wet-problem-which-graph. Two graphs for one story. The second one is right."""

from _s1 import INK, STRUT, WORD, Art, box, number, page
from _s1_04 import spoons

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-problem-which-graph", size=(FULL, 2.35), kind="graph",
        alt="Two graphs side by side with rows for sock, paper and towel. In graph one the sock has one spoon, the paper has four, and the towel has six. In graph two the sock has four spoons, the paper has one, and the towel has six.")
def problem_which_graph(c):
    page(c, FULL, 2.35)
    a = Art(c)
    for k, counts in enumerate(((1, 4, 6), (4, 1, 6))):     # sock, paper, towel; the story says 4, 1, 6
        x = 0.05 + 6.76 * k
        a.shape(box(x, 0.05, x + 6.6, 5.9, 0.25), "#FFF6E3", "#C9B99C", 1.2)
        number(c, (x + 0.55, 5.35), k + 1)
        for i, (w, n) in enumerate(zip(("sock", "paper", "towel"), counts, strict=True)):
            y = 3.35 - 1.6 * i
            c.text((x + 0.2, y + 0.68), STRUT + w, pos="right", size=WORD, color=INK)
            spoons(c, x + 2.35, y, n, step=0.75, s=0.33)
