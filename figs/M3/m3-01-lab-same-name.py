"""M3, Chapter 1, Section 7. The nine quotients of the data lab."""

# names
from _m3 import LINE, METAL, mark, page, plot, says, words

from chb.figlib import BACK, FULL, figure
# end

H = 2.35
PAIRS = ((405, 394), (260, 209), (486, 452), (827, 807), (1427, 896), (745, 255), (951, 745), (247, 142), (311, 261))      # MPa, GPa in pair 8


@figure("m3-01-lab-same-name", size=(FULL, H), kind="graph", aspect="auto",
        alt="Nine columns with a square on top, the quotient of each pair: 1.03, 1.24, 1.08, 1.02, 1.59, 2.92, 1.28, 1.74 and 1.19. A line at 1 marks equal values.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.25, 12.9, 5.2), (0.4, 9.6), (0.8, 3.2), range(1, 10), (1.0, 1.5, 2.0, 2.5, 3.0), "number of the pair", "larger value divided by the smaller one", grid=False, ytick=lambda v: f"{v:.1f}")
    for v in (1.5, 2.0, 2.5, 3.0):
        c.segment(at(0.4, v), at(9.6, v), color="light", width=0.6, layer=BACK)
    c.segment(at(0.4, 1), at(9.6, 1), color=LINE, width=1.0, dash="dashed")
    for k, (a, b) in enumerate(PAIRS):
        x, y = at(k + 1, a / b)
        c.segment(at(k + 1, 1), (x, y), color=METAL, width=2.4)
        mark(c, x, y, colour=METAL)
        words(c, x, y + 0.3, f"{a / b:.2f}")
    says(c, 13.35, 0.2, "computed from the table")
