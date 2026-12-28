"""M3, Chapter 11, The opening. Four parcels with one label, and the line on it that nobody filled in."""

# names
from _m3 import page, rect, says, words
from _m3_11 import goods

from chb.figlib import FULL, figure
# end

H = 1.95


@figure("m3-11-opening-four-parcels", size=(FULL, H), kind="drawing",
        alt="Four boxes in a row with the same label, Al2O3 and 99.9 percent. On them stand a white cup, a clear plate, a heap of white powder and a dark chip. Below each label is an empty line after the words made by.")
def draw(c):
    page(c, FULL, H)
    for k in range(4):
        x = 1.75 + 3.32 * k
        rect(c, x - 1.45, 0.75, x + 1.45, 2.75, colour="#8A5A2B", width=1.3, fill="#EAD3B4")
        c.segment((x, 2.75), (x, 2.5), color="#8A5A2B", width=2.6)
        rect(c, x - 1.12, 0.95, x + 1.12, 2.4, width=0.9, fill="#FFFFFF")
        words(c, x, 1.98, [r"$\mathrm{Al_2O_3}$", r"99.9 \%"], line=0.45)
        words(c, x - 1.0, 1.2, "made by", pos="right", gap=0)
        c.segment((x + 0.32, 1.1), (x + 1.0, 1.1), width=0.8)
        goods(c, k, x, 2.95 if k != 3 else 3.05)
    says(c, 13.35, 0.32, "drawn")
