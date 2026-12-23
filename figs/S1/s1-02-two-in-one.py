"""S1, Chapter 2, fig:mat-two-in-one. A pan, a window and a boot: each is made of two materials."""

from _s1 import INK, Art, card, page
from _s1_02 import two_boot, two_pan, two_window

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-two-in-one", size=(FULL, 2.2), kind="drawing",
        alt="Three cards. A pan: its round part shines and is marked metal, and its handle has brown lines and is marked wood. A window: the clear middle with a frame that has brown lines. A green "
            "boot: at the top a violet edge of cloth looks out.")
def two_in_one(c):
    page(c, FULL, 2.2)
    x = [0.05 + 4.5 * k for k in range(3)]
    for q in x:
        card(c, q, 0.05, q + 4.36, 5.5, fill="#FFF6E3")
    a = Art(c)
    two_pan(Art(c, (x[0] + 1.6, 2.0), 1.2))
    a.word((x[0] + 1.3, 0.75), "metal")
    a.word((x[0] + 3.3, 4.6), "wood")
    a.stroke([(x[0] + 1.35, 1.15), (x[0] + 1.45, 1.95)], INK, 1.4, soft=False)
    a.stroke([(x[0] + 3.35, 4.2), (x[0] + 3.45, 3.3)], INK, 1.4, soft=False)
    two_window(Art(c, (x[1] + 2.18, 0.4), 1.85))
    two_boot(Art(c, (x[2] + 1.9, 0.5), 1.8))
