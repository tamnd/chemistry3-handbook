"""A1, Chapter 13, fig:ubg-twice. The scatter of the repeats and the bone of the burette, with one cause that stands in both."""

from _a1 import cross, hook
from _a1_13 import GLASS, REPEATS, STRUT, WRONG, page, tint
from chb.figlib import FULL, figure

H = 1.95


@figure("a1-13-counted-twice", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two boxes. The scatter of the repeats holds the tablets, the last drop and the reading between two marks. The bone of the burette holds the wrong marks, with a hook, and the reading between two marks once more, with a cross. A dashed line joins the two readings.")
def twice(c):
    page(c, FULL, H)
    for a, b, head, colour in ((0.15, 5.6, "the scatter of the repeats", REPEATS), (7.85, 13.3, "the bone of the burette", GLASS)):
        c.rounded_rect(a, 0.3, b, 3.85, 0.12, fill=tint(colour, 0.92), color=colour, width=1.2)
        c.text(((a + b) / 2, 4.3), STRUT + head)
    for y, t in ((3.25, "the tablets"), (2.35, "the last drop"), (1.1, "the reading between two marks")):
        c.text((0.4, y), STRUT + t, pos="right")
    c.text((8.65, 2.8), STRUT + "the marks are wrong", pos="right")
    hook(c, 8.3, 2.8, 0.18)
    c.text((8.65, 1.1), STRUT + "the reading between two marks", pos="right", size="footnotesize")
    cross(c, 8.3, 1.1)
    c.arrow((5.75, 1.1), (7.7, 1.1), color=WRONG, width=1.1, dash="dashed", both=True)
    c.text((6.72, 1.5), STRUT + "the same", color=WRONG)
