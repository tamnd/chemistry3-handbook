"""T6, Chapter 13, section 6. Two pots and one kind of lamp."""

from _t6 import page, rect, says, words
from _t6_13 import lamp
from _vessels import batch

from chb.figlib import FILL, FULL, figure

H = 2.5


@figure("t6-13-check-larger-pot-of-light", size=(FULL, H), kind="drawing",
        alt="Two pots with a stirrer, each with the same lamp on its left side. The right pot holds ten times as much of the same solution. In both the light goes only a thin layer deep.")
def draw(c):
    page(c, FULL, H)
    for x, w, h, name in ((3.0, 1.5, 1.35, "1 part of liquid"), (9.4, 3.3, 2.9, "10 parts of liquid")):
        b = batch(c, x, 1.35, w=w, h=h, level=0.82, left=0.7)
        rect(c, x - w / 2 + 0.03, 1.55, x - w / 2 + 0.17, b["top"], colour=None, width=0, fill="#F2B400", layer=FILL)
        lamp(c, x - w / 2 - 1.35, 2.0, 0.3)
        for k in (-1, 0, 1):
            c.arrow((x - w / 2 - 0.95, 2.0 + 0.15 * k), (x - w / 2 - 0.08, 2.0 + 0.15 * k), color="#C98A00", width=1.3)
        words(c, x - w / 2 - 1.35, 1.4, "lamp")
        words(c, x, 0.85, name)
    words(c, 6.1, 4.9, ["same lamp,", "same solution"])
    says(c, 13.35, 0.2, "invented, not to scale")
