"""T6, Chapter 13, section 2. Small balls become a large one."""

from _t6 import LINE, MADE, STEEL, page, says, scatter, tint, words
from _t6_13 import LIVE

from chb.figlib import BACK, FULL, MAIN, MARK, figure

H = 2.4


@figure("t6-13-sintering", size=(FULL, H), kind="particles",
        alt="On the left 27 small balls of metal lie apart on a carrier, each 2 nanometres wide. An arrow with the word heat leads to one ball of 6 nanometres. It has the same metal and one third of the surface.")
def draw(c):
    page(c, FULL, H)
    for x0, x1 in ((0.3, 6.3), (8.6, 13.1)):
        c.path([(x0, 1.45), (x1, 1.45), (x1 + 0.2, 1.75), (x1 + 0.2, 5.2), (x0 + 0.2, 5.2), (x0, 4.9)], closed=True, color=None, width=0, fill=tint(STEEL, 0.75), layer=BACK)
    for x, y in scatter(27, 0.45, 1.65, 6.25, 5.05, r=0.27, seed=5):
        c.circle((x, y), 0.25, fill=tint(LIVE, 0.2), color=LINE, width=0.9, layer=MAIN)
        c.circle((x - 0.08, y + 0.08), 0.06, fill="#ffffff", color=None, width=0, layer=MARK)
    c.circle((10.95, 3.35), 0.75, fill=tint(LIVE, 0.2), color=LINE, width=1.1, layer=MAIN)
    c.circle((10.7, 3.6), 0.17, fill="#ffffff", color=None, width=0, layer=MARK)
    c.arrow((6.75, 3.35), (8.35, 3.35), color=MADE, width=2.2)
    words(c, 7.55, 3.85, "heat, time")
    words(c, 3.35, 0.85, ["27 balls of 2 nm", r"surface $27\times2^2 = 108$ parts"])
    words(c, 10.95, 0.85, ["one ball of 6 nm", r"surface $6^2 = 36$ parts"])
    says(c, 13.35, 0.2, "drawn as a model")
