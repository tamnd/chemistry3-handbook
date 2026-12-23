"""E1, Chapter 8, fig:lau-two-bleaches. Oxygen bleach and chlorine bleach side by side, with the one line that is the same for both."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FILL, FULL, figure

ROWS = (("what is in it", "sodium percarbonate", "sodium hypochlorite in water"), ("how it looks", "a white powder", "a liquid with a sharp smell"),
        ("the water it needs", "warm, or cool with a helper", "cold is enough"), ("dyes", "most of them last: see the label", "go pale"),
        ("wool and silk", "see the label of the cloth", "are harmed"))


@figure("e1-08-two-bleaches", size=(FULL, 2.4), kind="drawing",
        alt="A table with two columns, oxygen bleach and chlorine bleach. They differ in what is in them, in form, in the water they need, and in what they do to dyes, "
            "wool and silk. The last line runs over both columns: it never meets another cleaner.")
def bleaches(c):
    page(c, FULL, 2.4)
    xs = (0.25, 3.5, 8.7)
    for x, t in zip(xs[1:], ("oxygen bleach", "chlorine bleach"), strict=True):
        c.text((x, 5.75), STRUT + t, pos="right", gap=0, color="mutedtext")
    for y in (6.02, 5.45, 1.15):
        c.segment((0.1, y), (13.35, y), width=0.6)
    for k, row in enumerate(ROWS):
        for x, t in zip(xs, row, strict=True):
            c.text((x, 5.0 - 0.84 * k), STRUT + t, pos="right", gap=0)
    c.path([(0.1, 0.15), (13.35, 0.15), (13.35, 0.95), (0.1, 0.95)], closed=True, color="#B91C1C", width=1.4, fill=tint("#B91C1C", 0.88), layer=FILL)
    c.text((xs[0], 0.55), STRUT + "another cleaner", pos="right", gap=0)
    c.text((8.4, 0.55), STRUT + "it never meets one, not in a bucket and not in a drain")
