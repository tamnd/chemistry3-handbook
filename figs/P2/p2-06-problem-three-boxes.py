"""P2, Chapter 6, fig:fas-problem-three-boxes. For a problem: which box is the fastest, when the order is one in each?"""

from _p2_06 import MARK, cells

from chb.figlib import FULL, figure

OTHER = "#8C8C8C"
BOXES = (("a", 12, 2, 3), ("b", 6, 6, 8), ("c", 3, 6, 5))
RATES = {name: a * b for name, a, b, _ in BOXES}
# The box with the most particles is not the fastest: 24, 36 and 18, so b is 1.5 times as fast as a and 2 times as fast as c.
assert RATES == {"a": 24, "b": 36, "c": 18}


@figure("p2-06-problem-three-boxes", size=(FULL, 1.8), panels=3, kind="particles",
        alt="Three boxes of the same size. Box a has 12 green discs A and 2 grey squares B. Box b has 6 A and 6 B. Box c "
            "has 3 A and 6 B.")
def problem_three_boxes(*panels):
    for c, (_, a, b, seed) in zip(panels, BOXES, strict=True):
        c.path([(0, 0), (12, 0), (12, 9), (0, 9)], closed=True, color="muted", width=0.7)
        at = cells(0.3, 0.3, 11.7, 8.7, 5, 4, seed)
        for p in at[:a]:
            c.circle(p, 0.5, color=MARK, fill=MARK)
        for x, y in at[a:a + b]:
            s = 0.45
            c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], closed=True, color=OTHER, fill=OTHER)
        c.view(-0.2, 12.2, -2.0, 9.2)
    c = panels[1]
    c.circle((3.6, -1.3), 0.5, color=MARK, fill=MARK)
    c.label((4.2, -1.3), r"\mathrm{A}", pos="right", gap=1)
    c.path([(7.1, -1.75), (8.0, -1.75), (8.0, -0.85), (7.1, -0.85)], closed=True, color=OTHER, fill=OTHER)
    c.label((8.1, -1.3), r"\mathrm{B}", pos="right", gap=1)
