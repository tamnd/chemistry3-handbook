"""T6, Chapter 11, section 3. Check: what is won and what is lost."""

# names
from _t6 import page, panel, says, words
from _t6_11 import FIRE

from chb.figlib import FULL, figure
# end

H = 2.4


@figure("t6-11-check-lose-by-flying", size=(FULL, H), kind="drawing",
        alt="Six cards with one word group each, called a to f: one temperature in the whole bed; dust in the outlet; grains that can leave and come back; gas that goes past; tiny grains without a high loss of pressure; walls that are rubbed thin.")
def way(c):
    page(c, FULL, H)
    texts = (["a: one temperature", "in the whole bed"], ["b: dust in", "the outlet"], ["c: grains can leave", "and come back"], ["d: gas goes past", "in bubbles"], ["e: tiny grains,", "little pressure lost"], ["f: walls are", "rubbed thin"])
    for k, t in enumerate(texts):
        x, y = 0.4 + 4.3 * (k % 3), 3.3 - 2.3 * (k // 3)
        panel(c, x, y, x + 4.0, y + 1.9, colour=FIRE)
        words(c, x + 2.0, y + 0.95, t)
    says(c, 13.35, 0.4, "drawn")
