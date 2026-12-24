"""O2, Chapter 5, fig:acy-lab-pull. The rate of an ester against the pKa of its acid: three points and a line by least squares."""

from _o2_05 import np, page, words

from chb.figlib import FULL, figure

H = 2.8
POINTS = ((4.76, 11e-9, "ethyl acetate", "right"), (2.87, 14000e-9, "methyl chloroacetate", "right"), (1.35, 300000e-9, "methyl dichloroacetate", "right"))


@figure("o2-05-lab-pull-of-chlorine", size=(FULL, H), aspect="auto", kind="graph",
        alt="The logarithm of the constant of hydrolysis at pH 7 against the pKa of the acid. Three points: methyl dichloroacetate at 1.35 and minus 3.5, methyl chloroacetate "
            "at 2.87 and minus 4.9, ethyl acetate at 4.76 and minus 8.0. A dashed line through them falls by 1.3 for each unit.")
def pull(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.6, 11.2, 1.2, 6.3

    def at(p, v):
        return x0 + (x1 - x0) * p / 6, y0 + (y1 - y0) * (v + 9) / 6
    for v in range(-9, -2):
        c.segment(at(0, v), at(6, v), color="light", width=0.5)
        words(c, x0 - 0.15, at(0, v)[1], f"${v}$", pos="left")
    for p in range(7):
        c.segment((at(p, 0)[0], y0), (at(p, 0)[0], y0 - 0.1), width=0.6)
        words(c, at(p, 0)[0], y0 - 0.36, str(p))
    c.path([(x0, y0), (x1 + 0.3, y0)], width=0.6, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.3)], width=0.6, arrow="->")
    words(c, x1, 0.3, r"p$K_\mathrm{a}$ of the acid", pos="left")
    words(c, x0 + 0.2, y1 + 0.42, r"$\log_{10}(k_\mathrm{h} \cdot \mathrm{s})$", pos="right")
    slope, start = np.polyfit([p for p, *_ in POINTS], np.log10([k for _, k, *_ in POINTS]), 1)
    assert round(slope, 1) == -1.3, slope
    c.path([at(1.15, start + 1.15 * slope), at(5.35, start + 5.35 * slope)], color="#B45309", dash="dashed", width=1.2)
    for p, k, name, side in POINTS:
        q = at(p, np.log10(k))
        c.point(q, color="accent", r=3)
        words(c, q[0] + 0.25, q[1] + 0.25, name, "accent", side)
    words(c, at(1.5, 0)[0], at(0, -6.7)[1], "1.3 powers of ten", "#B45309")
    words(c, at(1.5, 0)[0], at(0, -7.2)[1], "for each unit", "#B45309")
