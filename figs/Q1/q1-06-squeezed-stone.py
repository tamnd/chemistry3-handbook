"""Q1, Chapter 6, fig:spi-squeezed-stone. Two rooms with two electrons each, and one room with four. The levels of a flat box of 0.3 nm."""

from _q1_06 import BOX, FULL, INK, KINETIC, SQUARE, WALL, frame, page, spin, text

from chb.figlib import figure

H = 3.0
E1 = BOX / 0.3 ** 2
assert round(E1, 2) == 4.18 and round(4 * E1) == 17 and round(10 * E1) == 42


@figure("q1-06-squeezed-stone", size=(FULL, H), kind="drawing",
        alt="Left two rooms side by side, each with two arrows in the lowest level: 17 electronvolts. An arrow leads to one room with two arrows in the level 1 and two in the level 2: 42 electronvolts.")
def stone(c):
    page(c, FULL, H)
    wide, top = 2.4, 20
    for x, pairs in ((1.2, (1,)), (4.5, (1,)), (10.4, (1, 2))):
        f = frame(c, (0, 1), (0, top), (x, 1.35, x + wide, 6.9))
        for w in (0, 1):
            c.segment(f(w, 0), f(w, top), color=WALL, width=2.0)
        c.segment(f(0, 0), f(1, 0), color=INK, width=0.8)
        for n in (1, 2):
            e = n * n * E1
            on = n in pairs
            c.segment(f(0.06, e), f(0.94, e), color=SQUARE if on else WALL, width=1.8 if on else 0.8, dash="solid" if on else "dotted")
            if on:
                spin(c, f(0.42, 0)[0], f(0, e)[1], True, 0.38, 1.4, INK)
                spin(c, f(0.58, 0)[0], f(0, e)[1], False, 0.38, 1.4, INK)
            if x in (1.2, 10.4):
                text(c, *f(0, e), f"{e:.1f}", INK, "left", gap=4)
    text(c, 0.2, 7.2, "energy, eV", INK, "right", gap=0)
    c.arrow((7.35, 4.0), (9.15, 4.0), color=INK, width=1.8)
    text(c, 8.25, 4.0, "push", INK, "above", gap=4, size="small")
    text(c, 4.05, 0.6, "two rooms: 4 $\\times$ 4.18 = 17 eV", INK, size="small")
    text(c, 11.2, 0.6, "one room: 42 eV", KINETIC, size="small")
