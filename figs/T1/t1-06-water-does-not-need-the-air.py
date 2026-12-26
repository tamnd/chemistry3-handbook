"""T1, Chapter 6, Section 3. Ten molecules of vapour above the water, without air and with air."""

from _t1 import page
from _t1_06 import PALE, WATER, crowd, p_star, words

from chb.figlib import BACK, FULL, figure
from chb.figlib import particles as pt

H = 3.4
assert round(p_star(25), 2) == 3.17


@figure("t1-06-water-does-not-need-the-air", size=(FULL, H), kind="particles",
        alt="Two closed bottles at 25 degrees Celsius with the same water at the bottom. Above the water of the left bottle there are ten molecules of water and nothing else. Above the water of the right bottle there are ten molecules of water between fourteen molecules of air. In both the water vapour has 3.17 kilopascals.")
def way(c):
    page(c, FULL, H)
    for x, air, seed, name in ((1.0, {}, 12, "water and its vapour"), (7.4, {"N2": 11, "O2": 3}, 7, "water, vapour and air")):
        w, y0, y1 = 5.0, 1.9, 7.6
        c.rounded_rect(x, y0, x + w, y1, 0.35, width=1.6, fill="white")
        c.path([(x + 0.06, y0 + 0.1), (x + w - 0.06, y0 + 0.1), (x + w - 0.06, y0 + 1.45), (x + 0.06, y0 + 1.45)], closed=True, color=None, fill=PALE,
               layer=BACK)
        c.segment((x + 0.03, y0 + 1.45), (x + w - 0.03, y0 + 1.45), color=WATER, width=1.1)
        crowd(c, x + 0.22, y0 + 0.2, x + w - 0.22, y0 + 1.36, 12, 4, r=0.12, seed=seed)
        pt.fill(c, pt.Vessel(box=(x + 0.2, y0 + 1.75, x + w - 0.2, y1 - 0.2)), {"H2O": 10, **air}, r=0.15, seed=seed, gap=0.2)
        words(c, x + w / 2, 1.45, name)
        words(c, x + w / 2, 0.95, "vapour: 3.17 kPa", colour=WATER)
    pt.not_to_scale(c, (6.73, 0.35))
