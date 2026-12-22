"""E1, Chapter 9, fig:scl-lifts. Rust takes 2.9 times the room of its iron and lifts the paint."""

from _e1 import page
from _e1_09 import IRON, RUST, quad

from chb.figlib import FULL, figure, tint

N = 6.02214076e23
IRON_CELL, GOETHITE_CELL = 2.8664 ** 3 / 2, 4.608 * 9.956 * 3.0215 / 4     # the room of one iron atom in cubic angstroms, by the handbook of mineralogy
TIMES, MASS = GOETHITE_CELL / IRON_CELL, 88.85 / 55.845
assert round(TIMES, 1) == 2.9 and round(MASS, 2) == 1.59
assert (round(IRON_CELL * N / 1e24, 2), round(GOETHITE_CELL * N / 1e24, 1)) == (7.09, 20.9)
PAINT = "#1D4ED8"


@figure("e1-09-rust-lifts-paint", size=(FULL, 1.9), kind="drawing",
        alt="Two sections of painted iron. Left: iron with a flat coat of paint; a small field of iron below the paint is marked. Right: the "
            "field has turned to rust, which is 2.9 times as high, and the paint above it stands up as a hill with a crack.")
def lifts(c):
    page(c, FULL, 1.9)
    h, y = 0.55, 1.9
    for x in (0.1, 7.2):
        c.path([(x, 0.1), (x + 6.0, 0.1), (x + 6.0, y), (x + 4.2, y), (x + 4.2, y - h), (x + 1.8, y - h), (x + 1.8, y), (x, y)], closed=True, color=IRON, width=0.9,
               fill=tint(IRON, 0.6))
        c.text((x + 3.0, 0.7), "iron")
    quad(c, 1.9, y - h, 4.3, y, color=IRON, width=0.9, dash="dashed", fill=tint(IRON, 0.6))
    c.segment((0.1, y + 0.07), (6.1, y + 0.07), color=PAINT, width=4)
    c.text((3.1, y - h / 2), "this iron")
    c.text((1.0, y + 0.45), "paint", color=PAINT)
    x, top = 7.2, y - h + TIMES * h
    quad(c, x + 1.8, y - h, x + 4.2, top, color=RUST, width=0.9, fill=tint(RUST, 0.45))
    c.text((x + 3.0, (y - h + top) / 2 + 0.42), "its rust:")
    c.text((x + 3.0, (y - h + top) / 2), "2.9 times")
    c.text((x + 3.0, (y - h + top) / 2 - 0.42), "the room")
    c.path([(x, y + 0.07), (x + 1.25, y + 0.07), (x + 1.8, top + 0.07), (x + 2.8, top + 0.12)], color=PAINT, width=4)
    c.path([(x + 3.05, top + 0.2), (x + 4.2, top + 0.07), (x + 4.75, y + 0.07), (x + 6.0, y + 0.07)], color=PAINT, width=4)
    c.arrow((6.25, 1.2), (7.05, 1.2), width=1.5)
    c.segment((x + 2.92, top + 0.2), (x + 3.1, top + 0.75), color="muted", width=0.7)
    c.text((x + 3.1, top + 0.95), "a crack: water comes in")
