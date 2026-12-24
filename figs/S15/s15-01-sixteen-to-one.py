"""S15, Chapter 1, fig:gra-sixteen-to-one. Equal numbers of O atoms and H atoms, and two heaps on a scale."""

from _s15 import MARK, page, pocket_scale

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

assert round(15.999 / 1.008, 1) == 15.9 and 8 * 16 == 128


@figure("s15-01-sixteen-to-one", size=(WIDE, 2.55), kind="particles",
        alt="A box with eight oxygen atoms and a box with eight hydrogen atoms. Below: 128 u and 8 u, 16 to 1. Under that two scales with 16 g of oxygen and 1 g of hydrogen, and the words: the same number of atoms.")
def boxes(c):
    page(c, WIDE, 2.55)
    for x, symbol, word in ((2.9, "O", r"8 \times 16\ \text{u} = 128\ \text{u}"), (7.9, "H", r"8 \times 1\ \text{u} = 8\ \text{u}")):
        ch.fill(c, ch.box(c, x - 1.9, 3.9, x + 1.9, 6.2), {symbol: 8}, r=0.27 if symbol == "O" else 0.2, state="gas", seed=3 if symbol == "O" else 11, gap=0.25, show="symbol")
        c.label((x, 3.4), word, pos="center")
    for x, words in ((2.9, "16 g"), (7.9, "1 g")):
        top = pocket_scale(c, x, 0.85, words, 2.6)
        h = 0.95 if words == "16 g" else 0.35
        c.path([(x - h, top), (x - 0.45 * h, top + 0.7 * h), (x + 0.2 * h, top + 0.85 * h), (x + h, top)], closed=True, width=0.7, fill="#E5E7EB")
    c.text((5.4, 0.35), "the same number of atoms in both", color=MARK)
    c.text((5.4, 3.4), "16 to 1", color=MARK)
