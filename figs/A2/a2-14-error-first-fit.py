"""A2, Chapter 14, fig:cld-first-fit. Three rivals for file 11 and four questions. The numbers of lines are those of files 13, 12 and 11."""

from _a2 import GREY, RIGHT, WRONG, cross, hook, page, tint
from _a2_14 import small, words

from chb.figlib import FULL, figure

H = 2.7


@figure("a2-14-error-first-fit", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rivals in columns, the methylbenzaldehydes in 1,2, in 1,3 and in 1,4, and four questions in rows. A CHO, a CH3 and a "
            "ring: all three get a hook each time. Six carbon lines: only the one in 1,4 gets a hook, the other two have eight lines and get a cross.")
def error_first_fit(c):
    page(c, FULL, H)
    rivals = (("2-methylbenzaldehyde", "1,2"), ("3-methylbenzaldehyde", "1,3"), ("4-methylbenzaldehyde", "1,4"))
    for k, (name, say) in enumerate(rivals):
        x = 6.2 + 2.9 * k
        small(c, name, x, 5.65, 2.5, 1.9, most=0.52)
        words(c, x, 4.35, "in " + say)
    rows = (("Has it a CHO?", "yyy"), ("Has it a CH$_3$?", "yyy"), ("Has it a ring?", "yyy"), ("Has it six carbon lines?", "nny"))
    for j, (ask, got) in enumerate(rows):
        y, last = 3.55 - 0.85 * j, j == 3
        c.rounded_rect(0.1, y - 0.36, 13.36, y + 0.36, 0.06, color=WRONG if last else GREY, width=1.6 if last else 0.6, fill=tint(WRONG, 0.93) if last else "white")
        words(c, 0.35, y, ask, pos="right")
        for k, g in enumerate(got):
            x = 6.2 + 2.9 * k
            if g == "y":
                hook(c, x - (0.4 if last else 0), y, 0.2, RIGHT)
            else:
                cross(c, x - 0.4, y, 0.16, WRONG)
            if last:
                words(c, x + 0.35, y, "6" if g == "y" else "8")
