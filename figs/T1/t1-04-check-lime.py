"""T1, Chapter 4, Section 6. fig:rxb-check-lime. One hundred tonnes of pure limestone and three proposals."""

from _t1 import GREY, page, words
from _t1_04 import MOLAR, block, mass, same

from chb.figlib import FULL, figure

H = 2.2
same({"CaCO3": 1}, {"CaO": 1, "CO2": 1})
LIME = 100 * mass({"CaO": 1}) / MOLAR["CaCO3"]
assert round(LIME) == 56


@figure("t1-04-check-lime", size=(FULL, H), kind="drawing",
        alt="On the left a block of limestone, 100 tonnes, and an arrow. Then three pictures of a block of lime, one beside the other: 100 tonnes, 56 tonnes and 44 tonnes, with question marks.")
def way(c):
    page(c, FULL, H)
    k, w, y = 0.034, 1.8, 0.95
    block(c, 0.5, y, 0.5 + w, y + 100 * k, GREY, 0.45)
    words(c, 0.5 + w / 2, y + 50 * k, "100 t")
    words(c, 0.5 + w / 2, 0.45, "limestone")
    c.arrow((2.7, 2.6), (4.2, 2.6), width=1.6)
    for x, v in ((4.9, 100), (7.7, round(LIME)), (10.5, 44)):
        c.rounded_rect(x - 0.3, 0.75, x + w + 0.3, 4.95, 0.12, color="muted", width=0.8)
        block(c, x, y, x + w, y + v * k, GREY, 0.8)
        words(c, x + w / 2, y + v * k / 2, f"{v} t")
        words(c, x + w / 2, 0.4, "lime?")
