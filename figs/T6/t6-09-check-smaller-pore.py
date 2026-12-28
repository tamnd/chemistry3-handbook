"""T6, Chapter 9, section 2, check question. The same volume of pores in wide and in narrow pores."""

# names
from _t6 import BACK, FILL, page, rect, says, tint, words
from _t6_09 import CLAY, narrow, same

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-09-check-smaller-pore", size=(FULL, H), kind="drawing",
        alt="Two pieces of bead with the same volume of pores. On the left few wide pores of 10 nanometres, on the right many narrow ones of 2 nanometres. Below them a table for a gas. Walls in one gram: 200 and 1000 square metres. Coefficient in the bead: 3.4 and 0.77 times 10 to the minus 7 square metres for each second.")
def way(c):
    page(c, FULL, H)
    for x0, n in ((4.7, 2), (9.2, 10)):
        rect(c, x0, 3.75, x0 + 3.0, 6.6, colour=CLAY, width=1.0, fill=tint(CLAY, 0.55), layer=BACK)
        w = 1.42 / n
        for i in range(n):
            y = 3.75 + 2.85 * (i + 0.5) / n
            rect(c, x0 - 0.03, y - w / 2, x0 + 3.03, y + w / 2, colour=CLAY, width=0.7, fill="#ffffff", layer=FILL)
    rows = (("", "pores of 10 nm", "pores of 2 nm"), ("walls in one gram", "200 m²", "1000 m²"), ("way inside, for a gas", r"$3.4 \times 10^{-7}\ \mathrm{m^2/s}$", r"$0.77 \times 10^{-7}\ \mathrm{m^2/s}$"))
    same(narrow(2) / 4 * 1e7, 0.77, 2)
    for k, (t, a, b) in enumerate(rows):
        y = 3.3 - 0.66 * k
        words(c, 6.2, y, a)
        words(c, 10.7, y, b)
        if k:
            c.segment((0.3, y + 0.33), (13.1, y + 0.33), color="light", width=0.7)
            words(c, 0.3, y, t, pos="right", gap=0)
    says(c, 13.35, 0.45, "computed, for the same volume of pores")
