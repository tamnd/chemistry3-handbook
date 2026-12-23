"""F3, Chapter 6, fig:prp-lab-ends-and-ruler. The ends of the two sides are separate errors, and the ruler is one error that comes two times."""

from math import hypot, sqrt

from _f3_06 import READ
from _f3_06_lab import U

from chb.figlib import FULL, figure, tint

END, RULER = 100 * 0.1 / 30 / sqrt(3), 100 * 0.05 / 30 / sqrt(3)     # percent of one side: ±1 mm at its ends, ±0.5 mm for the ruler
assert abs(hypot(END, END) - U["cuts"]) < 1e-12 and abs(2 * RULER - U["ruler"]) < 1e-12
assert (f"{END:.2f}", f"{hypot(END, END):.2f}", f"{RULER:.3f}", f"{2 * RULER:.2f}") == ("0.19", "0.27", "0.096", "0.19")
ENDS, ONCE = "#B3471B", "#5B3E8C"


@figure("f3-06-lab-ends-and-ruler", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A square sheet with a ruler below its lower side and the same ruler beside its left side. The two ends of each side are marked. Beside it a "
            "right angle with two legs of 0.19 percent, one for each side, and the slanted line of 0.27 percent. Below that two arrows of 0.096 "
            "percent in one line, which reach 0.19 percent together.")
def lab_ends_and_ruler(c):
    c.view(0, 381.6, 0, 194.4)
    x0, y0, a, t = 46, 38, 122, 15

    def ruler(x, y, upright):
        n = 12
        far = a + 6
        if upright:
            c.polygon([(x, y - 3), (x + t, y - 3), (x + t, y + far), (x, y + far)], fill="white", color=ONCE, width=0.9)
        else:
            c.polygon([(x - 3, y), (x + far, y), (x + far, y + t), (x - 3, y + t)], fill="white", color=ONCE, width=0.9)
        for i in range(n + 1):
            s, w = i * a / n, 5 if i % 2 == 0 else 3
            if upright:
                c.segment((x + t, y + s), (x + t - w, y + s), color=ONCE, width=0.5)
            else:
                c.segment((x + s, y + t), (x + s, y + t - w), color=ONCE, width=0.5)

    c.polygon([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], fill=tint(READ, 0.78), color=READ, width=1.0)
    ruler(x0 - t - 3, y0, True)
    ruler(x0, y0 - t - 3, False)
    for p in ((x0, y0 + 1.5), (x0 + a, y0 + 1.5), (x0 + 1.5, y0), (x0 + 1.5, y0 + a)):
        c.circle(p, 4.6, color=ENDS, width=1.2)
    c.text((x0 + a / 2, y0 + a / 2 + 14), "foil", gap=0)
    c.text((x0 + a / 2, y0 + 14), "side $a$", gap=0)
    c.text((x0 + 24, y0 + a / 2 - 4), "side $b$", gap=0)
    c.text((x0 + a / 2, 8), "one ruler, laid down two times", gap=0, color=ONCE)
    c.text((x0 - t - 6, 185), "(a) the ends are new for each side", pos="right", gap=0, color=ENDS)
    # Both sums have the same scale.
    k, x1, y1 = 330, 214, 92
    leg = k * END
    c.arrow((x1, y1), (x1 + leg, y1), color=ENDS, width=1.4)
    c.arrow((x1 + leg, y1), (x1 + leg, y1 + leg), color=ENDS, width=1.4)
    c.arrow((x1, y1), (x1 + leg, y1 + leg), width=1.6)
    c.text((x1 + leg / 2, y1 - 9), "side $a$: 0.19", gap=0, color=ENDS)
    c.text((x1 + leg + 6, y1 + leg / 2), "side $b$: 0.19", pos="right", gap=0, color=ENDS)
    c.text((x1 + leg / 2 - 6, y1 + leg / 2 + 5), "0.27", pos="left", gap=0)
    c.text((x1, 185), "(b) ends, in percent", pos="right", gap=0, color=ENDS)
    y2, one = 30, k * RULER
    c.arrow((x1, y2), (x1 + one, y2), color=ONCE, width=1.4)
    c.arrow((x1 + one, y2), (x1 + 2 * one, y2), color=ONCE, width=1.4)
    c.text((x1 + one / 2, y2 + 9), "0.096", gap=0, color=ONCE)
    c.text((x1 + 1.5 * one, y2 + 9), "0.096", gap=0, color=ONCE)
    c.arrow((x1, y2 - 9), (x1 + 2 * one, y2 - 9), width=1.6)
    c.text((x1 + 2 * one + 7, y2 - 9), "0.19", pos="right", gap=0)
    c.text((x1, y2 + 27), "(c) the ruler, in percent", pos="right", gap=0, color=ONCE)
