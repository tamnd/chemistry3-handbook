"""Q1, Chapter 2, fig:box-equation-as-a-sentence. The three terms of the wave equation with their words."""

from _q1_02 import BACK, FULL, INK, KINETIC, POTENTIAL, TOTAL, page, text, tint

from chb.figlib import figure

H = 1.5


@figure("q1-02-equation-as-a-sentence", size=(FULL, H), kind="drawing",
        alt="The wave equation in three coloured cards: minus h bar squared over two m times the second derivative of psi, plus V of x times psi, equals E times psi. Under the cards: the bend pays "
            "for the motion, the potential energy at this place, the total, the same at every place.")
def sentence(c):
    page(c, FULL, H)
    for x0, x1, col, math_, a, b in ((0.2, 5.2, KINETIC, r"-\frac{\hbar^2}{2m_\mathrm{e}}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2}", "the bend pays", "for the motion"),
                                     (6.0, 9.0, POTENTIAL, r"V(x)\,\psi", "the potential energy", "at this place"),
                                     (9.8, 13.2, TOTAL, r"E\,\psi", "the total energy,", "the same everywhere")):
        c.rounded_rect(x0, 1.6, x1, 3.6, 0.15, color=col, fill=tint(col, 0.9), width=0.9, layer=BACK)
        c.label(((x0 + x1) / 2, 2.6), math_, pos="center", color=col, size="large")
        text(c, (x0 + x1) / 2, 1.05, a, INK)
        text(c, (x0 + x1) / 2, 0.6, b, INK)
    c.label((5.6, 2.6), "+", pos="center", size="large")
    c.label((9.4, 2.6), "=", pos="center", size="large")
