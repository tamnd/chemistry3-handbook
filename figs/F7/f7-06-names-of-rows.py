"""F7, Chapter 6, fig:chr-names. The name of a row, taken apart."""

from _f7 import INVERSION, MIRROR, TURN, page
from _f7_06 import DARK, box, tint

from chb.figlib import FULL, figure

PARTS = (("B", TURN, ("the letter", "one direction,", "$-1$ for a step")), ("2", MIRROR, ("the small number", "turns round for", "a second move")),
         ("g", INVERSION, ("the centre", "g for $+$,", "u for $-$")), ("''", DARK, ("or primes", "one for $+$, two for $-$", "at the mirror $\\sigma_\\mathrm{h}$")))


@figure("f7-06-names-of-rows", size=(FULL, 1.8), kind="drawing",
        alt="Four cards in a row. The letter B says one direction and minus 1 for a step about the main axis. The small number 2 says that the row turns round for a second move. The letter g says plus for the centre, and u would say minus. Or there are primes, one for plus and two for minus at the mirror sigma h.")
def names(c):
    page(c, FULL, 1.8)
    for k, (sign, color, words) in enumerate(PARTS):
        x = 1.75 + 3.3 * k + (0.1 if k == 3 else 0)
        box(c, (x - 0.55, 3.05), (x + 0.55, 4.3), "", color=color, fill=tint(color, 0.85), width=1.4)
        c.label((x, 3.68), rf"\mathrm{{{sign}}}" if k < 3 else "{}''", pos="center", size="large", color=color)
        c.text((x, 2.5), words[0], color=color)
        c.text((x, 1.85), words[1], size="small")
        c.text((x, 1.35), words[2], size="small")
    c.label((6.7, 0.5), r"\text{together:}\quad \mathrm{B_{2g}}", pos="center")
