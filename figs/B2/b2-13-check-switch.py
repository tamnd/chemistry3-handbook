"""B2, Chapter 13, check switch."""

from _b2_13 import GREY, PHOSPHATE, page, panel, words

from chb.figlib import FULL, figure

H = 2.1


@figure("b2-13-check-switch", size=(FULL, H), kind="drawing",
        alt="A table with four states of a cell. State 1: both enzymes have P. State 2: neither has it. State 3: the phosphorylase has P, the synthase has a dash. State 4: the phosphorylase has a dash, the synthase has P.")
def f(c):
    page(c, FULL, H)
    for k in range(4):
        x = 5.6 + 2.15 * k
        panel(c, x - 0.95, 0.35, x + 0.95, 4.95, GREY)
        words(c, x, 4.45, f"state {k + 1}")
    for y, name, does, marks in ((3.0, "glycogen phosphorylase", "cuts", "PxPx"), (1.3, "glycogen synthase", "builds", "PxxP")):
        words(c, 0.3, y + 0.21, name, pos="right")
        words(c, 0.3, y - 0.23, does, "mutedtext", pos="right")
        for k, s in enumerate(marks):
            x = 5.6 + 2.15 * k
            if s == "P":
                c.circle((x, y), 0.36, fill=PHOSPHATE, color=PHOSPHATE, width=1.0)
                words(c, x, y, "P", "white")
            else:
                c.segment((x - 0.28, y), (x + 0.28, y), color="ink", width=2.0)
