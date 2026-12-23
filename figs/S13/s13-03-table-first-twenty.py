"""S13, Chapter 3, fig:zed-table-first-twenty. The first twenty elements with Z over the symbol and the name under it."""

from _s13 import page, tile
from _s13_03 import NAMES, SYMBOLS

from chb.figlib import FULL, figure


@figure("s13-03-table-first-twenty", size=(FULL, 2.85), kind="periodic-table",
        alt=("The first twenty elements in the places of the table, each with its atomic number and its name. Row 1: 1 hydrogen and "
             "2 helium. Row 2: from 3 lithium to 10 neon. Row 3: from 11 sodium to 18 argon. Row 4: 19 potassium and 20 calcium."))
def table(c):
    page(c, FULL, 2.85)
    w, h = 1.63, 1.7
    for z, (s, name) in enumerate(zip(SYMBOLS, NAMES, strict=True), 1):
        line, col = (0, 0) if z == 1 else (0, 7) if z == 2 else ((z - 3) // 8 + 1, (z - 3) % 8)
        x, y = 0.22 + col * w, 5.4 - line * (h + 0.05)
        tile(c, x, y, s, top=str(z), w=w - 0.07, h=h)
        c.text((x + (w - 0.07) / 2, y + 0.22), rf"\scalebox{{0.86}}{{{name}}}", pos="center", size="scriptsize")
