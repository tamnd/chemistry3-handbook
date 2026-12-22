"""P1, Chapter 3, fig:lim-gram-to-gram. The way from the grams of one substance to the grams of another."""

from _p1_03 import ACID, BEND, SODA, SODA_G, molar

from chb.figlib import FULL, figure, tint

N = SODA_G / molar("NaHCO3")
assert (round(N, 5), round(N / 3, 6), round(BEND, 3)) == (0.02381, 0.007936, 1.525)
assert (round(molar("NaHCO3"), 3), round(molar("C6H8O7"), 3)) == (84.006, 192.123)

ALT = ("A path in four boxes: 2.00 g of soda, divide by 84.006 g/mol, 0.02381 mol of soda, divide by 3 and multiply "
       "by 1, 0.007936 mol of acid, multiply by 192.123 g/mol, 1.525 g of acid. The middle step has the coefficients.")


@figure("p1-03-gram-to-gram", size=(FULL, 1.25), alt=ALT, kind="map")
def gram_to_gram(c):
    w, step = 2.2, 3.75
    for k, (amount, what, colour) in enumerate((("2.00 g", "soda", SODA), ("0.02381 mol", "soda", SODA),
                                                ("0.007936 mol", "acid", ACID), ("1.525 g", "acid", ACID))):
        x = step * k
        c.rounded_rect(x, 0, x + w, 1.15, 0.12, width=0.9, color=colour, fill=tint(colour, 0.9))
        c.text((x + w / 2, 0.8), amount)
        c.text((x + w / 2, 0.33), what, color=colour)
        if k:
            c.arrow((x - step + w + 0.12, 0.575), (x - 0.12, 0.575))
    for k, (up, down) in enumerate(((r"\div\,84.006", "g/mol"), (r"\div\,3 \times 1", "recipe"),
                                    (r"\times\,192.123", "g/mol"))):
        x = step * k + (w + step) / 2
        c.label((x, 1.0), up, pos="center", size="footnotesize")
        c.text((x, 0.2), down, color="mutedtext", size="footnotesize")
