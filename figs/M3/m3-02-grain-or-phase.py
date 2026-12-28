"""M3, Chapter 2, Section 2.5. One solid, coloured by direction and by kind."""

# names
from _m3 import CERAMIC, page, says, words
from _m3_02 import CEMENT
from _micro import SHADES, cells, grains, rows, starts

from chb.figlib import FULL, figure
# end

H = 2.35


@figure("m3-02-grain-or-phase", size=(FULL, H), kind="drawing",
        alt="The same solid twice. On the left each of its sixteen patches has thin lines in its own direction and a shade of grey. On the right the same patches have only two colours, grey for eleven of them and orange for five.")
def draw(c):
    page(c, FULL, H)
    W, T = 6.1, 3.9
    SECOND = (1, 4, 7, 11, 14)
    polys = cells(starts(16, W, T, seed=21), W, T)
    grains(c, polys, 0.3, 0.95, width=1.2)
    for i, p in enumerate(polys):
        rows(c, p, 0.3, 0.95, (37 * i) % 180, 0.17)
    grains(c, polys, 7.05, 0.95, fill=lambda i: "#F5B971" if i in SECOND else "#D7DBE0", width=1.2)
    words(c, 0.3 + W / 2, 5.25, "each direction its own shade: 16 grains")
    words(c, 7.05 + W / 2, 5.25, "each kind its own colour: 2 phases")
    says(c, 13.35, 0.35, "drawn, the same solid on both sides")
