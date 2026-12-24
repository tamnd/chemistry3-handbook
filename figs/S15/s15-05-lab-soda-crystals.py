"""S15, Chapter 5, fig:pct-lab-soda-crystals. The plate with washing soda on the first day and on the last day."""

from _s15 import page
from _s15_05 import crystals, powder, words

from chb.figlib import FULL, figure, tint


def plate(c, x, y):
    """A flat plate with its label on the edge."""
    c.path([(x - 2.4, y + 0.32), (x - 1.7, y), (x + 1.7, y), (x + 2.4, y + 0.32)], closed=True, width=1.0, fill=tint("ink", 0.88))
    c.rounded_rect(x - 1.55, y - 1.15, x + 1.55, y - 0.2, 0.06, width=0.8, fill="#FFFDF5")
    words(c, x, y - 0.46, ["Washing soda.", "Lab, not food"])


@figure("s15-05-lab-soda-crystals", size=(FULL, 1.65), kind="apparatus",
        alt="A plate with a label that says washing soda, lab, not food. On the first day clear crystals lie on it side by side. On the last day a dull white powder lies on the same plate.")
def f(c):
    page(c, FULL, 1.65)
    for x, name in ((3.1, "the first day"), (10.2, "the last day")):
        plate(c, x, 1.75)
        words(c, x, 3.75, name)
    crystals(c, 3.1, 2.07, w=3.3, colour="#7DB9D8", k=0.75, n=6)
    for k, (dx, w) in enumerate(((-1.25, 1.1), (-0.35, 1.0), (0.55, 1.1), (1.35, 0.9))):
        powder(c, 10.2 + dx, 2.07, w=w, h=0.42 + 0.06 * (k % 2), colour="#9CA3AF", k=0.88)
    c.arrow((5.9, 2.3), (7.4, 2.3), width=1.1)
    c.text((6.65, 2.4), "some days", pos="above")
