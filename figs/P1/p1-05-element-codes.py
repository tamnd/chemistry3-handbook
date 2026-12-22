"""P1, Chapter 5, fig:lin-element-codes. The strong visible lines of six elements on one scale. Places from the tables of
single values (sansonetti2005); the brightness of the lines is only roughly right."""

from _p1_05 import CODES, NAMES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


@figure("p1-05-element-codes", size=(FULL, 3.6), kind="spectrum", aspect="auto",
        alt="Six dark strips over one scale from 380 to 780 nanometres. Hydrogen has 4 lines, helium 8, neon 16, most of "
            "them orange and red, sodium 2 yellow lines so close that they look like one, mercury 5 and lithium 3.")
def element_codes(c):
    x0, x1 = 2.2, 13.3
    for i, el in enumerate(("H", "He", "Ne", "Na", "Hg", "Li")):
        y = 5.0 - i
        s = Strip(c, x0, x1, y, y + 0.75, hi=780).ground().lines(CODES[el], width=1.5)
        c.text((x0 - 0.15, y + 0.37), NAMES[el], pos="left", gap=0)
    s.scale(range(400, 751, 50))
