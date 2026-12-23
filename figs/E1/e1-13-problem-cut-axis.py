"""E1, Chapter 13, the figure of exr:cla-cut-axis. Four bars on an axis that begins at 86."""

from _e1 import page
from _e1_13 import FRONT, GREY, note, quad

from chb.figlib import WIDE, figure, tint

BARS = (("A", 88), ("B", 90), ("C", 91), ("ours", 93))


@figure("e1-13-problem-cut-axis", size=(WIDE, 2.2), kind="graph",
        alt="Four bars on an axis from 86 to 94: A 88, B 90, C 91 and ours 93. The bar called ours is coloured and is 3.5 times as high as the bar of A.")
def bars(c):
    page(c, WIDE, 2.2)
    x0, y0, up = 1.4, 0.75, 0.48
    for v in range(86, 95, 2):
        y = y0 + up * (v - 86)
        c.segment((x0, y), (x0 + 8.6, y), color=tint(GREY, 0.65) if v > 86 else "ink", width=0.6 if v > 86 else 1.0)
        note(c, x0 - 0.12, y, str(v), "left")
    for k, (name, v) in enumerate(BARS):
        x, colour = x0 + 1.2 + 2.05 * k, FRONT if name == "ours" else GREY
        quad(c, x - 0.6, y0, x + 0.6, y0 + up * (v - 86), color=colour, width=1.0, fill=tint(colour, 0.5))
        note(c, x, y0 + up * (v - 86) + 0.24, str(v), "center", colour)
        note(c, x, y0 - 0.32, name, "center")
    note(c, x0, y0 + up * 8 + 0.5, r"``My teeth feel clean'', in percent of 100 people each")
