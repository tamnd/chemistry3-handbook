"""O1, Chapter 8, fig:sub-two-streams. One tank with two pipes: the stream without the base and the stream with it, for 2-bromopropane."""

from _o1_08 import CENTRE, IN, page, table, tint, words

from chb.figlib import FULL, figure

ROW = next(r for r in table("rates-1940", "bromides") if r["bromide"] == "2-bromopropane")
K, K2 = float(ROW["k1_1e-5_per_s"]), float(ROW["k2_1e-5_l_per_mol_s"])
CASES = ((0.01, "0.01", 17), (0.05, "0.05", 50), (0.2, "0.2", 80))
for q, _, part in CASES:
    assert round(100 * K2 * q / (K + K2 * q)) == part


@figure("o1-08-two-streams", size=(FULL, 2.45), kind="drawing",
        alt="Three tanks with the same amount of 2-bromopropane, each with two pipes at the bottom. The left pipe has the same width in all three. The right pipe grows with "
            "the amount of base: at 0.01 mol/L it is narrow and carries 17 percent, at 0.05 it is as wide as the left one, at 0.2 it is four times as wide and carries 80 percent.")
def two_streams(c):
    page(c, FULL, 2.45)
    unit = 0.24 / K                                   # the width of a pipe in centimetres, for each 10^-5 1/s
    for i, (q, say, part) in enumerate(CASES):
        x = 0.7 + 4.45 * i
        a, b = unit * K, unit * K2 * q
        left, right = x + 0.75, x + 2.25
        c.polygon([(x, 3.3), (x + 3.1, 3.3), (x + 3.1, 4.75), (x, 4.75)], fill=tint("ink", 0.88), color=None)
        for m, w, colour in ((left, a, CENTRE), (right, b, IN)):
            c.polygon([(m - w / 2, 1.75), (m + w / 2, 1.75), (m + w / 2, 3.35), (m - w / 2, 3.35)], fill=tint(colour, 0.25), color=None)
            c.path([(m, 1.7), (m, 1.3)], color=colour, width=1.0, arrow="->")
        rim = [(x, 5.2), (x, 3.3), (left - a / 2, 3.3), (left - a / 2, 1.75)], [(left + a / 2, 1.75), (left + a / 2, 3.3), (right - b / 2, 3.3), (right - b / 2, 1.75)], \
            [(right + b / 2, 1.75), (right + b / 2, 3.3), (x + 3.1, 3.3), (x + 3.1, 5.2)]
        for line in rim:
            c.path(line, color="ink", width=1.1)
        words(c, x + 1.55, 4.0, "the bromide")
        words(c, x + 1.55, 5.75, f"base {say} mol/L")
        words(c, left, 0.95, r"%d \%%" % (100 - part), CENTRE)
        words(c, right, 0.95, r"%d \%%" % part, IN)
        words(c, left - 0.05, 0.4, "no base", CENTRE)
        words(c, right, 0.4, "with base", IN)
