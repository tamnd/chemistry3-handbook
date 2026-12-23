"""A2, Chapter 13, fig:wrg-opening. A closed file with its stamp, and a slip with a question mark that looks out of it."""

from _a2_13 import FULL, GREY, STRUT, WRONG, figure, file, hook, page, sign, stamp


@figure("a2-13-opening-closed-file", size=(FULL, 2.3), aspect="auto", kind="story",
        alt="A brown file lies closed. On its cover stand the signs of the four witnesses, each with a hook, and a red stamp "
            "with the word closed. A small slip of paper with a question mark looks out at the right side.")
def opening_closed_file(c):
    page(c, FULL, 2.3)
    c.polygon([(9.6, 1.1), (11.6, 1.35), (11.45, 2.75), (9.6, 2.5)], color=GREY, width=0.8, fill="white")
    c.text((10.95, 1.98), STRUT + r"\Large ?", color=WRONG)
    file(c, 2.7, 0.35, 7.4, 4.55, "2002", tab=1.7)
    for k, who in enumerate(("mass", "infrared", "carbon", "proton")):
        y = 4.2 - 0.95 * k
        sign(c, who, 3.5, y, 0.24)
        c.segment((4.1, y - 0.12), (5.7, y - 0.12), color=GREY, width=0.7, dash="dotted")
        hook(c, 6.15, y, 0.2)
    stamp(c, 8.35, 1.15, "closed", w=2.3)
