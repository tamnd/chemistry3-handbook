"""O3, Chapter 6: data lab ellipse."""

from _o3_06 import CENTRE, GREY, NITRO, PLAIN, RULED_OUT, Eyring, axes, ellipse, lines, math, page, tint

from chb.figlib import FULL, figure


@figure("o3-06-data-lab-ellipse", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A plane with the difference of the enthalpies to the right and the difference of the entropies upward. A large thin ellipse and a small one "
            "have the same middle at minus 8.9 kilojoule per mole and plus 7.2 joule per mole and kelvin. A dashed line marks the entropy "
            "zero, below both.")
def data_lab_ellipse(c):
    page(c, FULL, 2.6)
    at = axes(c, (1.5, 8.8, 1.2, 5.55), (-11.2, -6.6), (-1.5, 14), [-11, -10, -9, -8, -7], [0, 5, 10], "$\\Delta\\Delta H^\\ddagger$, kJ/mol", "$\\Delta\\Delta S^\\ddagger$, J/(mol K)")
    a, b = Eyring(PLAIN), Eyring(NITRO)
    middle = (b.dh - a.dh, b.ds - a.ds)
    unit = a.cov(1.0)
    c.segment(at(-11.2, 0), at(-6.6, 0), color=RULED_OUT, width=0.9, dash="dashed")
    for s, colour, k in ((0.68, GREY, 0.75), (0.20, CENTRE, 0.45)):
        cov = unit * s * s / unit[0, 0]
        assert abs(math.sqrt(cov[1, 1]) - 3.5 * s) < 0.06
        pts, _ = ellipse(middle, cov)
        c.path([at(*p) for p in pts], closed=True, fill=tint(colour, k), color=colour, width=1.0)
    c.circle(at(*middle), 0.05, fill="ink", color="ink")
    assert (round(middle[0], 1), round(middle[1], 1)) == (-8.9, 7.2), middle
    lines(c, 9.15, 4.6, ["two lines as strangers:", "$\\pm 0.7$ and $\\pm 2.4$"], "mutedtext", "right")
    lines(c, 9.15, 3.3, ["by the ratio:", "$\\pm 0.2$ and $\\pm 0.7$"], CENTRE, "right")
    lines(c, 9.15, at(0, 0)[1] + 0.05, ["here the entropies", "would be equal"], RULED_OUT, "right")
