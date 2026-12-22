"""P2, Chapter 8, fig:pro-which-formula. The questions that lead to a formula for the pH of an acid in water."""

from _p2_08 import KA

from chb.figlib import FULL, figure, tint

assert round(100 * KA, 4) == 0.0017                    # the short formula is good to 5 percent from c = 100 Ka on (Section 5)


@figure("p2-08-which-formula", size=(FULL, 2.6), kind="drawing",
        alt="A tree of questions. Is all of the acid split? If yes, and it has more than ten to the minus 6 moles in a litre, the oxonium equals "
            "the concentration. If it has less, the water counts and a quadratic equation is needed. If not all is split and c is more than 100 "
            "times Ka, the short formula, the root of Ka times c, is enough. If c is less, a quadratic equation is needed.")
def which_formula(c):
    def box(x, y, w, h, colour):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.2, color=colour, fill=tint(colour, 0.75) if colour != "ink" else None, width=1.0)
    box(10.4, 9.0, 7.4, 1.3, "ink")
    c.text((10.4, 9.0), "is the acid strong, all split?", pos="center")
    for x, word, q in ((5.0, "yes", r"c > 10^{-6}\,\mathrm{mol/L}\ ?"), (15.8, "no", r"c > 100\,K_\mathrm{a}\ ?")):
        c.arrow((10.4 + (x - 10.4) * 0.35, 8.35), (x, 6.55), width=1.0)
        c.text((10.4 + (x - 10.4) * 0.76, 7.75), word, pos="left" if x < 10 else "right", gap=5)
        box(x, 5.9, 5.6, 1.3, "ink")
        c.label((x, 5.9), q, pos="center")
    ends = ((2.4, 5.0, "yes", r"h = c", "#2F5D9B"), (7.6, 5.0, "no", r"h = c + K_\mathrm{w}/h", "#B3472F"),
            (13.2, 15.8, "yes", r"h = \sqrt{K_\mathrm{a}c}", "#2F5D9B"), (18.4, 15.8, "no", r"h^2 + K_\mathrm{a}h = K_\mathrm{a}c", "#B3472F"))
    for x, start, word, formula, colour in ends:
        c.arrow((start + (x - start) * 0.35, 5.25), (x, 3.0), width=1.0)
        c.text((start + (x - start) * 0.75, 4.25), word, pos="left" if x < start else "right", gap=5)
        box(x, 2.2, 4.6, 1.6, colour)
        c.label((x, 2.2), formula, pos="center")
    for x, word in ((2.4, "read it off"), (7.6, "the water counts"), (13.2, "the short formula"), (18.4, "the quadratic")):
        c.text((x, 0.8), word, pos="center")
