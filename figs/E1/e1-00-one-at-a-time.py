"""E1, Safety at home, fig:e1-one-at-a-time. The page for the door of the cupboard: one bottle, water, then the next one."""

from _e1 import WATER, page
from _e1_09 import BAD, GOOD, IRON
from _e1_09b import bottle, frame
from _e1_ideas import STRUT

from chb.figlib import FILL, FULL, figure, tint

SAY = (("one bottle", "Read its label first."), ("plenty of water", "Rinse it all away."), ("only then the next one", "The first is back, closed."))


@figure("e1-00-one-at-a-time", size=(FULL, 3.6), kind="drawing",
        alt="A page for the cupboard door. On top: one product at a time. Three frames with arrows between them: one closed bottle, then a tap with plenty of water, then the next "
            "closed bottle. Below: if the label does not say that two products may meet, they do not meet. The examples in this book are not complete. Two empty "
            "lines, for the poison centre and the emergency number.")
def door(c):
    page(c, FULL, 3.6)
    c.rounded_rect(0.05, 0.05, 13.4, 9.08, 0.2, color=BAD, width=2.0)
    c.rounded_rect(0.2, 7.93, 13.25, 8.93, 0.12, color=None, fill=tint(BAD, 0.88), layer=FILL)
    c.text((6.72, 8.43), r"\Large\textbf{One product at a time}", pos="center")
    w = 3.75
    for k, (title, words) in enumerate(SAY):
        x = 0.4 + k * (w + 0.7)
        frame(c, x, 3.3, w, 3.9, title, k + 1)
        c.text((x + w / 2, 3.7), STRUT + words)
        if k < 2:
            c.arrow((x + w + 0.1, 5.5), (x + w + 0.6, 5.5), color="ink", width=1.8)
    bottle(c, 1.6, 4.3, 1.3, 2.7, GOOD, "A", lock=True)
    x = 0.4 + w + 0.7
    c.path([(x + 0.5, 6.9), (x + 1.9, 6.9), (x + 1.9, 6.5)], color=IRON, width=5)
    c.segment((x + 1.9, 6.4), (x + 1.9, 4.75), color=WATER, width=8)
    c.path([(x + 0.6, 5.35), (x + 0.9, 4.45), (x + 2.9, 4.45), (x + 3.2, 5.35)], color=IRON, width=2.2)
    c.path([(x + 0.75, 4.95), (x + 0.92, 4.5), (x + 2.88, 4.5), (x + 3.05, 4.95)], closed=True, color=None, fill=tint(WATER, 0.7), layer=FILL)
    bottle(c, 0.4 + 2 * (w + 0.7) + 1.2, 4.3, 1.3, 2.7, "#B45309", "B", lock=True)
    c.text((6.72, 2.8), STRUT + "If the label does not say that two products may meet, they do not meet.")
    c.text((6.72, 2.28), STRUT + r"No list of examples is complete. \textbf{This rule holds for all the others.}")
    for y, words in ((1.4, "Poison centre:"), (0.6, "Emergency number:")):
        c.text((0.5, y), STRUT + words, pos="right", gap=0)
        c.segment((4.2, y - 0.16), (12.9, y - 0.16), color="ink", width=0.8)
