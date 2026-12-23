"""S14, Chapter 3, fig:brg-two-waves-in-step. Two waves in step give twice the height; half a wave late, they give nothing."""

from _s14_03 import LATE, MARK, RAY, STRUT, page, wave

from chb.figlib import FULL, figure


@figure("s14-03-two-waves-in-step", size=(FULL, 2.6), kind="graph",
        alt="Two columns. On the left two equal waves stand over each other with hill over hill, and their sum is a wave of twice the height. On the right the second wave has a valley under each hill of the first, and their sum is a straight line.")
def two_waves(c):
    page(c, FULL, 2.6)
    for x, late, words in ((1.95, 0.0, "in step"), (8.0, 0.5, "half a wave late")):
        for y in (5.2, 3.85, 1.9):
            c.segment((x, y), (x + 5.2, y), color="light", width=0.8)
        for k in range(4):
            u = x + 1.3 * (k + 0.25)
            c.segment((u, 5.75), (u, 0.95), color="muted", width=0.5, dash="dashed")
        wave(c, x, x + 5.2, 5.2, 1.3, 0.42, colour=RAY, width=1.6)
        wave(c, x, x + 5.2, 3.85, 1.3, 0.42, late=late, colour=LATE, width=1.6)
        if late:
            c.segment((x, 1.9), (x + 5.2, 1.9), color=MARK, width=2.4)
        else:
            wave(c, x, x + 5.2, 1.9, 1.3, 0.84, colour=MARK, width=2.4)
        c.text((x + 2.6, 6.2), STRUT + words)
    for y, words, colour in ((5.2, "wave 1", RAY), (3.85, "wave 2", LATE), (1.9, "the sum", MARK)):
        c.text((1.7, y), STRUT + words, pos="left", color=colour, gap=0)
