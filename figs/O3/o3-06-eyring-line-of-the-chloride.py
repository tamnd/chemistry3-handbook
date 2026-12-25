"""O3, Chapter 6: eyring line of the chloride."""

from _o3_06 import CHLORIDE, GREY, IN, OUT, Eyring, axes, lines, measured, page, words

from chb.figlib import FULL, figure


@figure("o3-06-eyring-line-of-the-chloride", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A graph of the logarithm of k over T against 1/T. Five measured points between 8 and 45 degrees Celsius lie on a line that falls to "
            "the right. A small triangle shows the slope, minus the enthalpy over R. An arrow goes on from the upper end of the line to the left and up, "
            "because the line meets the axis 1/T = 0 far outside and high above.")
def eyring_line_of_the_chloride(c):
    page(c, FULL, 2.5)
    e = Eyring(CHLORIDE)
    at = axes(c, (1.6, 9.2, 1.2, 5.35), (3.1, 3.6), (-20.5, -13.5), [3.1, 3.2, 3.3, 3.4, 3.5, 3.6], [-20, -18, -16],
              "$1/T$, in $10^{-3}$ K$^{-1}$", "$\\ln(k/T)$")
    c.segment(at(3.11, e.line(3.11e-3)), at(3.585, e.line(3.585e-3)), color=IN, width=1.2)
    for x, y in zip(e.x, e.y):
        measured(c, *at(1e3 * x, y))
    p, q = at(3.3, e.line(3.3e-3)), at(3.4, e.line(3.4e-3))
    c.path([p, (q[0], p[1]), q], color=GREY, width=0.8)
    words(c, q[0] + 0.15, (p[1] + q[1]) / 2 + 0.1, "slope $= -\\Delta H^\\ddagger/R$", pos="right")
    words(c, 9.55, 4.4, "slope $-11\\,270$ K", IN, "right")
    words(c, 9.55, 3.9, "$\\Delta H^\\ddagger = 93.7$ kJ/mol", IN, "right")
    p, q = at(3.095, e.line(3.095e-3)), at(3.02, e.line(3.02e-3))
    c.arrow(p, q, color=OUT, width=1.2)
    lines(c, 9.55, 2.35, ["at $1/T = 0$, far to the left", "and high above, the height", "is 20.5, and it gives", "$\\Delta S^\\ddagger = -27$ J/(mol K)"], OUT, "right")
    assert round(-e.b, -1) == 11270
