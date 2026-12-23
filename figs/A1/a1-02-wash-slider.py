"""A1, Chapter 2, fig:sep-wash-row. Three beds of sand, each washed with 60 mL: in one portion, in two, in three. The colour is the salt that is left."""

from _a1_02 import ANALYTE, STRUT, W, bed, box, brine, lines, page

from chb.figlib import FULL, figure

H = 2.3
R, V = 6, 60


def left(n):
    v = V / n
    return R / v * (R / (R + v)) ** (n - 1)


BEDS = [(1, left(1)), (2, left(2)), (3, left(3))]
assert [round(100 * s, 1) for _, s in BEDS] == [10.0, 3.3, 1.6]


@figure("a1-02-wash-slider", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three square beds of sand grains with water between them. The water is clearly blue in the first one, 10.0 percent of the salt after one portion; pale in the second one, 3.3 "
            "percent after two portions; nearly without colour in the third one, 1.6 percent after three portions.")
def beds(c):
    page(c, FULL, H)
    s = W / 3
    for i, (n, share) in enumerate(BEDS):
        x = (i + 0.5) * s
        box(c, x - 1.7, 1.45, x + 1.7, 4.75, fill=brine(share / BEDS[0][1]), color="#4B5563", width=1.2)
        bed(c, lambda u, v, x=x: abs(u - x) < 1.55 and 1.6 < v < 4.6, (x - 1.5, 1.68, x + 1.5, 4.6), 0.235, 11 + i)
        c.text((x, 5.2), STRUT + f"{n} $\\times$ {60 // n} mL")
        lines(c, x, 0.75, (f"\\textbf{{{100 * share:.1f} \\%}} of the salt", "is still in the film"), color=ANALYTE)
