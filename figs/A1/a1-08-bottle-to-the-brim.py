"""A1, Chapter 8, fig:rdx-brim. A bottle that is full, and one with a bubble under its stopper. A square is 0.05 mg of oxygen."""

from _a1_08 import ANALYTE, GLASS, STRUT, WATER, WRONG, bottle, page, tint

from chb.figlib import FULL, figure

H = 2.7
SQUARE = 0.05                                          # mg
IN_WATER = 2.0 * 0.300                                 # mg, in 300 mL of water with 2.0 mg/L
IN_BUBBLE = 101325 * 0.2095 / (8.314463 * 293.15) * 32.00 / 1000       # mg, in 1 mL of dry air at 20 °C
assert round(IN_WATER / SQUARE) == 12 and round(IN_BUBBLE / SQUARE, 1) == 5.6


def squares(c, x, y, n, columns, colour, apart=0.44, a=0.3):
    """n squares, the last one as a part of a square, in rows from the top."""
    for k in range(int(n + 0.999)):
        share = min(1.0, n - k)
        p, q = x + apart * (k % columns), y - apart * (k // columns)
        c.polygon([(p, q), (p + a, q), (p + a, q + a), (p, q + a)], fill="white", color=colour, width=0.8)
        c.polygon([(p, q), (p + share * a, q), (p + share * a, q + a), (p, q + a)], fill=tint(colour, 0.35), color=colour, width=0.8)


@figure("a1-08-bottle-to-the-brim", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a bottle full to the stopper, with 12 squares in the water. Right: the same bottle with a bubble under the stopper. Its water has 12 squares too, "
            "and beside the bubble stand 5.6 squares more.")
def brim(c):
    page(c, FULL, H)
    s, y = 2.75, 1.25
    for x, bubble in ((2.1, False), (7.6, True)):
        bottle(c, x, y, s, WATER)
        squares(c, x - 0.81, y + 2.0, 12, 4, ANALYTE)
        c.text((x, 0.45), STRUT + ("a bubble of 1 mL" if bubble else "to the brim"), color=WRONG if bubble else "ink")
        if bubble:
            c.rounded_rect(x - 0.42, y + 1.5 * s - 0.42, x + 0.42, y + 1.5 * s - 0.02, 0.18, fill="white", color=GLASS, width=1.0)
            c.arrow((x + 0.55, y + 1.5 * s - 0.2), (10.15, y + 1.5 * s - 0.2), color=WRONG, width=1.0)
            squares(c, 10.4, y + 1.5 * s - 0.35, IN_BUBBLE / SQUARE, 6, WRONG)
    c.text((3.95, 2.6), STRUT + "0.60 mg", pos="right", color=ANALYTE)
    c.text((9.45, 2.6), STRUT + "0.60 mg", pos="right", color=ANALYTE)
    c.text((10.35, 4.35), STRUT + "0.28 mg more", pos="right", color=WRONG)
    c.text((3.95, 2.05), STRUT + "2.0 mg/L", pos="right")
    c.text((9.45, 2.05), STRUT + f"looks like {(IN_WATER + IN_BUBBLE) / 0.300:.1f} mg/L", pos="right")
