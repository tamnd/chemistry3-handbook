"""F2, Chapter 7, fig:cry-mass-balance. Sand, salt and clips: in, out, and what is missing."""

from _f2_07 import PUSH, SAND, STEEL, WATER, tint

from chb.figlib import WIDE, figure

PARTS = [("sand", 20.0, 19.8, SAND), ("salt", 10.0, 9.6, WATER), ("clips", 2.0, 2.0, STEEL)]
assert abs(sum(p[1] for p in PARTS) - 32) < 1e-9 and abs(sum(p[2] for p in PARTS) - 31.4) < 1e-9


@figure("f2-07-mass-balance-bars", size=(WIDE, 2.1), kind="graph",
        alt="Three horizontal bars. Sand 19.8 of 20.0 grams, salt 9.6 of 10.0 grams, clips 2.0 of 2.0 grams. The missing 0.2 and 0.4 grams are light ends. Below: 31.4 of 32.0 grams, 98.1 percent.")
def bars(c):
    c.view(-2.6, 18.2, -1.7, 7.4)
    k = 0.58
    for i, (name, put, got, colour) in enumerate(PARTS):
        y = 5.4 - 2.1 * i
        c.text((-0.3, y + 0.6), name, pos="left", gap=0)
        c.path([(0, y), (k * got, y), (k * got, y + 1.2), (0, y + 1.2)], closed=True, fill=tint(colour, 0.35), color=colour, width=0.8)
        if put > got:
            c.path([(k * got, y), (k * put, y), (k * put, y + 1.2), (k * got, y + 1.2)], closed=True, fill="white", color=PUSH, width=1.0)
        c.text((k * put + 0.3, y + 0.6), f"{got:.1f} of {put:.1f} g", pos="right", gap=0, size="small")
    c.segment((-0.1, 0.6), (17.0, 0.6), color="muted", width=0.8)
    c.text((0, -0.45), "together 31.4 of 32.0 g, or 98.1 \\%", pos="right", gap=0)
