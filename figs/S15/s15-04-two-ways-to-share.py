"""S15, Chapter 4, fig:kar-two-ways-to-share. 72 units of water as eight HO with O = 8, and as four H2O with O = 16."""

from _s15 import page
from _s15_04 import litre, words

from chb.figlib import FULL, figure

LEFT, RIGHT = 8 * (1 + 8), 4 * (2 + 16)
assert LEFT == RIGHT == 72 and 8 * 8 == 4 * 16


@figure("s15-04-two-ways-to-share", size=(FULL, 2.6), kind="particles",
        alt="Two boxes of one size. The left one has eight molecules HO, with O = 8. The sum is 8 times 1 plus 8 times 8, or 72. The right one has four molecules H2O, with O = 16. The sum is 8 times 1 plus 4 times 16, or 72.")
def share(c):
    page(c, FULL, 2.6)
    for x, f, n, o in ((1.2, "HO", 8, 8), (8.0, "H2O", 4, 16)):
        litre(c, x, 1.95, 4.2, {f: n}, seed=5, r=0.34)
        words(c, x + 2.1, 1.5, [f"8 atoms H, {n} atoms O, with O = {o}", f"8 × 1 + {n} × {o} = 72"], step=0.55)
    c.text((6.73, 4.0), "or")
