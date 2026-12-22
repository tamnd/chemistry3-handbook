"""F2, Chapter 7, fig:cry-rinse-the-sand. The salt that is still in the sand after 0 to 3 rinses, from ex:cry-rinse-the-sand."""

from _f2_07 import GOOD, WATER, tint

from chb.figlib import WIDE, figure

KEPT, RINSE, SHARE = 8.0, 15.0, 10.0 / 60.0                # g of solution held back, g of water, g of salt per g
UP = 2.4                                                   # length of one gram in the drawing
SALT = [KEPT * SHARE * (KEPT / (KEPT + RINSE)) ** n for n in range(4)]
assert [round(s, 2) for s in SALT] == [1.33, 0.46, 0.16, 0.06]


@figure("f2-07-rinse-the-sand", size=(WIDE, 2.2), kind="graph",
        alt="A bar chart. Salt still in the sand: 1.33 grams before a rinse, 0.46 grams after one rinse, 0.16 grams after two and 0.06 grams after three.")
def bars(c):
    c.view(-1.0, 8.2, -0.65, 4.0)
    for y in (0.5, 1.0, 1.5):
        c.segment((-0.3, UP * y), (7.9, UP * y), color="#D5D9DE", width=0.6)
    for y in (0.0, 0.5, 1.0, 1.5):
        c.text((-0.35, UP * y), f"{y:.1f}", pos="left", gap=2, size="small")
    c.text((7.9, UP * 1.5), "salt in the sand, in grams", pos="below left", gap=3, size="small")
    for n, s in enumerate(SALT):
        x = 0.3 + 2.0 * n
        c.path([(x, 0), (x + 1.2, 0), (x + 1.2, UP * s), (x, UP * s)], closed=True, fill=tint(WATER, 0.25), color=WATER, width=0.8)
        c.text((x + 0.6, UP * s), f"{s:.2f}", pos="above", gap=2, color=GOOD)
        c.text((x + 0.6, 0), ("no rinse", "1 rinse", "2 rinses", "3 rinses")[n], pos="below", gap=3, size="small")
    c.segment((-0.3, 0), (7.9, 0), width=1.0)
