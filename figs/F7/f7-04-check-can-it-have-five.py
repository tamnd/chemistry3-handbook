"""F7, Chapter 4, fig:mtb-five-check. Twelve moves in rows of five: the last row is not full."""

from _f7 import page
from _f7_04 import DARK, PAPER, SHADE, square

from chb.figlib import WIDE, figure


@figure("f7-04-check-can-it-have-five", size=(WIDE, 1.5), kind="drawing",
        alt="Twelve boxes in rows of five. The first row and the second row have five boxes each. The third row has two boxes, and three places in it are empty, with a broken edge.")
def five(c):
    page(c, WIDE, 1.5)
    for k in range(15):
        x, y = 2.55 + 1.15 * (k % 5), 2.95 - 1.12 * (k // 5)
        full = k < 12
        square(c, (x, y - 0.42), (x + 1.02, y + 0.42), color=DARK if full else "muted", width=1.0 if full else 0.7, dash="solid" if full else "dashed",
               fill=(SHADE if k < 5 else PAPER) if full else None)
    c.text((2.3, 2.95), "five moves", pos="left", size="small", tick=True)
    c.text((2.3, 0.71), "two left", pos="left", size="small", tick=True)
