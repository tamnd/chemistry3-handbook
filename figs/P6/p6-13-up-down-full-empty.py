"""P6, Chapter 13, fig:nei-two-legends. One grid read as a magnet and as a fluid."""

from _p6_13 import DARK, FULL, GREY, MARK, STORE, marks, page, rect, words
from chb.figlib import figure


@figure("p6-13-up-down-full-empty", size=(FULL, 2.5), kind="drawing",
        alt="The same grid of 16 squares twice. Left, dark squares have an arrow up and light ones an arrow down. Right, dark "
            "squares have a ball and light ones are empty.")
def f(c):
    page(c, FULL, 2.5)
    s = marks(("DDLD", "DDDL", "LDDD", "LLDD"))
    a = 1.08
    for x0, name in ((1.1, "a magnet"), (8.0, "a fluid")):
        for i, m in enumerate(s):
            r, k = divmod(i, 4)
            x, y = x0 + a * (k + 0.5), 1.05 + a * (3.5 - r)
            rect(c, x - a / 2, y - a / 2, x + a / 2, y + a / 2, color=GREY, width=0.6, fill=DARK if m > 0 else None, k=0.72)
            if x0 < 5:
                c.segment((x, y - 0.3 * m), (x, y + 0.3 * m), color=DARK if m > 0 else "ink", width=1.8, arrow="->", layer=MARK)
            elif m > 0:
                c.circle((x, y), 0.3, color=DARK, fill=DARK, width=0.6, layer=MARK)
        words(c, x0 + 2 * a, 5.8, name)
        words(c, x0 + 2 * a, 0.5, "dark: up, light: down" if x0 < 5 else "dark: full, light: empty", color=GREY)
    c.segment((5.95, 3.2), (7.45, 3.2), color=STORE, width=1.2, arrow="<->")
