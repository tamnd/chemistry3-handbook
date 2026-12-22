"""F3, Chapter 1, fig:val-rectangle. The flat block of the places in one step, with one standard uncertainty on each side."""

from _f3_01 import MEAN, READ, U_STEP, tint

from chb.figlib import WIDE, figure

assert f"{2 * U_STEP:.2f}" == "0.58" and f"{8 - U_STEP:.2f}" == "7.71" and f"{8 + U_STEP:.2f}" == "8.29"


@figure("f3-01-rectangle", size=(WIDE, 1.9), kind="graph",
        alt="A flat block over the masses from 7.5 to 8.5 grams. The part from 7.71 to 8.29 grams is darker and has 58 percent of the "
            "area. The two outer parts have 21 percent each. The coin of 7.52 grams is in the left outer part.")
def rectangle(c):
    def x(m):
        return 9.0 * (m - 7.2)

    for a, b, k, words in ((7.5, 8 - U_STEP, 0.85, r"21 \%"), (8 - U_STEP, 8 + U_STEP, 0.5, r"58 \%"), (8 + U_STEP, 8.5, 0.85, r"21 \%")):
        c.polygon([(x(a), 0), (x(b), 0), (x(b), 2.0), (x(a), 2.0)], color=READ, width=0.9, fill=tint(READ, k))
        c.text((x((a + b) / 2), 1.0), words, pos="center")
    c.segment((x(7.2), 0), (x(8.8), 0), width=0.8)
    for t in (7.5, 8, 8.5):
        c.segment((x(t), 0), (x(t), -0.25), width=0.7)
        c.text((x(t), -0.7), f"{t:g} g", pos="center", size="footnotesize")
    c.arrow((x(8), 2.45), (x(8 + U_STEP), 2.45), color=MEAN, width=1.1)
    c.arrow((x(8), 2.45), (x(8 - U_STEP), 2.45), color=MEAN, width=1.1)
    c.segment((x(8), 2.05), (x(8), 2.85), color=MEAN, width=1.0)
    c.text((x(8) - 1.3, 2.95), "0.29 g", pos="center", color=MEAN)
    c.text((x(8) + 1.3, 2.95), "0.29 g", pos="center", color=MEAN)
