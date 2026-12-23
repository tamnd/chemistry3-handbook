"""S14, Chapter 8, fig:met-problem-cell-of-iron. The cube of iron at room temperature: eight corners and the middle."""

import itertools

from _s14_08 import COPPER, IRON, MARK, Look, ball, page

from chb.figlib import figure

CORNERS = list(itertools.product((0, 1), repeat=3))
SIZE = (3.7, 2.1)


@figure("s14-08-problem-cell-of-iron", size=SIZE, kind="crystal",
        alt="A cube with a light ball at each of its eight corners and one brown ball in the middle. Thin lines join the middle with the corners. The edge has the length 286.64 pm.")
def problem_cell_of_iron(c):
    page(c, *SIZE)
    look = Look(2.6, 0.85, 2.95, -24.0, 20.0)
    for p, q in itertools.combinations(CORNERS, 2):
        if sum(abs(a - b) for a, b in zip(p, q, strict=True)) == 1:
            hidden = (0, 1, 0) in (p, q)
            c.segment(look(p), look(q), color="muted", width=0.7 if hidden else 1.0, dash="dashed" if hidden else "solid")
    mid = (0.5, 0.5, 0.5)
    for p in CORNERS:
        c.segment(look(p), look(mid), color="#8A4B1F", width=0.9)
    for p in sorted([*CORNERS, mid], key=look.near):
        ball(c, look(p), 0.27, COPPER if p == mid else IRON)
    (x, low), (_, top) = look((1, 0, 0)), look((1, 0, 1))
    c.arrow((x + 0.5, low), (x + 0.5, top), color=MARK, width=0.9, both=True)
    c.text((x + 0.5, (low + top) / 2), "286.64 pm", pos="right", color=MARK, gap=4)
