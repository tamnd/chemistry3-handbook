"""I2, Chapter 8, fig:mlo-answer-tetrahedron. Octahedron and tetrahedron in e sigma, on one scale."""

from _i2_08 import AIMS, BETWEEN, flight, page, span
from chb.figlib import FULL, figure


@figure("i2-08-answer-tetrahedron-sigma", size=(FULL, 2.4), aspect="auto", kind="energy-profile",
        alt="Two columns on one scale in units of e sigma. Octahedron: three levels at 0 and two at 3. Tetrahedron: two levels at 0 and three at four thirds. The second gap is four ninths of the first.")
def answer_tetrahedron_sigma(c):
    page(c, FULL, 2.4)
    y, k = 1.45, 1.3
    c.segment((0.8, y), (13.0, y), color="muted", width=0.7, dash="dashed")
    c.text((0.7, y), "0", pos="left", gap=0, color="muted")
    for x, up, low, high, words, gap, one, two in ((3.6, 3, 3, 2, "octahedron", r"3e_\sigma", r"\mathrm{t_{2g}}", r"\mathrm{e_g}"), (9.8, 4 / 3, 2, 3, "tetrahedron", r"\frac{4}{3}e_\sigma", r"\mathrm{e}", r"\mathrm{t_2}")):
        _, b = flight(c, x, y, low, BETWEEN)
        c.label((b + 0.12, y + 0.28), one, pos="right", gap=0, color=BETWEEN)
        _, b = flight(c, x, y + k * up, high, AIMS)
        c.label((b + 0.12, y + k * up), two, pos="right", gap=0, color=AIMS)
        span(c, x - 1.1, y, y + k * up, gap, side="left")
        c.text((x, 0.5), r"\strut " + words, gap=0)
