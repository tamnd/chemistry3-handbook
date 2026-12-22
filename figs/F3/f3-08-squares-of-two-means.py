"""F3, Chapter 8, fig:two-squares-of-two-means. Two uncertainties at a right angle, and the gap on the same scale."""

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, GAP, GLOBE_GAP, GLOBE_U, MADE, of_mean

from chb.figlib import WIDE, figure

A, B = 1000 * of_mean(COMPOUNDS), 1000 * of_mean(FROM_AIR)         # mg
assert abs((A * A + B * B) ** 0.5 - 1000 * GLOBE_U) < 1e-9


@figure("f3-08-squares-of-two-means", size=(WIDE, 2.0), kind="drawing",
        alt="A long and flat right triangle. Its long side is 0.49 milligrams, the uncertainty of the mean of the compounds. Its "
            "short side is 0.05 milligrams, that of the mean from air. The slanted side is the uncertainty of the gap, 0.49 "
            "milligrams. Below, a bar of 10.6 milligrams for the gap runs far beyond a small piece of 0.49 milligrams.")
def squares_of_two_means(c):
    k = 14.0 / (1000 * GLOBE_GAP)                                  # units for 1 mg in the lower part
    z = 10.0 / A                                                   # units for 1 mg in the magnified upper part
    x0, y0 = 2.0, 3.2
    c.path([(x0, y0), (x0 + A * z, y0), (x0 + A * z, y0 + B * z)], closed=True, width=0.5, fill="light")
    c.segment((x0, y0), (x0 + A * z, y0), color=MADE, width=1.8)
    c.segment((x0 + A * z, y0), (x0 + A * z, y0 + B * z), color=AIR, width=1.8)
    c.segment((x0, y0), (x0 + A * z, y0 + B * z), color=GAP, width=1.8)
    c.text((x0 + A * z / 2, y0), "compounds: 0.49 mg", pos="below", color=MADE)
    c.text((x0 + A * z, y0 + B * z / 2), "air: 0.05 mg", pos="right", color=AIR)
    c.text((x0 + A * z / 2, y0 + B * z / 2), "gap: 0.49 mg", pos="above", color=GAP, gap=4)
    c.segment((0, 0.6), (1000 * GLOBE_GAP * k, 0.6), color=GAP, width=5.0)
    c.segment((0, 1.3), (1000 * GLOBE_U * k, 1.3), color=GAP, width=1.8)
    c.text((1000 * GLOBE_U * k, 1.3), "its uncertainty, 0.49 mg", pos="right", color=GAP)
    c.text((1000 * GLOBE_GAP * k / 2, 0.6), "the gap, 10.6 mg", pos="below", color=GAP, gap=5)
