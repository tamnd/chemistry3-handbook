"""T1, Chapter 3, the opening. A loaf that dries, in three views."""

from _t1 import WATER, page, words
from _t1_02 import card
from _t1_03 import DRY, bread, scale

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.5


@figure("t1-03-three-views-drying", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a loaf on a scale that shows 660 g. What the molecules do: some water molecules are still in the bread, others have left it and are above its crust. What the account says: 700 g in the evening are 660 g in the morning and 40 g that went out.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.35, "What you see"), (4.6, 8.8, "What the molecules do"), (9.05, 13.3, "What the account says")):
        card(c, x0, 0.15, x1, 5.5)
        words(c, (x0 + x1) / 2, 5.95, t)
    top = scale(c, 0.6, 0.75, "660 g", w=3.3)
    bread(c, 0.9, top, 2.7, 1.7)
    c.path([(4.8, 0.95), (8.6, 0.95), (8.6, 2.5), (4.8, 2.5)], closed=True, color=DRY, width=1.2, fill="#EADFC8", layer=0)
    words(c, 6.7, 2.2, "bread")
    for x, y, a in ((5.4, 1.45, 20), (6.6, 1.35, 200), (7.9, 1.5, 100), (5.6, 3.1, 60), (6.6, 3.9, 160), (7.8, 3.4, 300), (5.5, 4.7, 10), (7.7, 4.8, 240)):
        pt.molecule(c, (x, y), "H2O", r=0.17, turn=a)
    for x in (6.1, 7.2):
        c.arrow((x, 2.6), (x, 3.25), color=WATER, width=1.3)
    pt.not_to_scale(c, (6.7, 0.52))
    for y, name, t in ((4.75, "evening", "700 g"), (3.6, "morning", "660 g"), (2.45, "went out", "40 g")):
        words(c, 9.35, y, name, pos="right")
        words(c, 13.0, y, t, pos="left")
    c.segment((9.35, 4.17), (13.0, 4.17), color="muted", width=0.6)
    words(c, 11.17, 1.3, "700 g = 660 g + 40 g")
    assert 660 + 40 == 700
