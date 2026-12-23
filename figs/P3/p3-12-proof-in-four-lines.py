"""P3, Chapter 12, fig:ext-proof-in-four-lines. The four lines from the slope to the constant."""

from _p3_12 import GIBBS, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
LINES = (("$\\Delta G = \\sum\\nu_\\mathrm{B}\\,\\mu_\\mathrm{B}$", "the slope of the road", "closed, constant $T$ and $p$"),
         ("$\\Delta G = \\sum\\nu_\\mathrm{B}\\,(\\mu^\\circ_\\mathrm{B} + RT\\ln a_\\mathrm{B})$", "the price in a mixture", "from Chapter 7"),
         ("$\\Delta G = \\Delta G^\\circ + RT\\ln Q_\\mathrm{r}$", "starts here, logarithms there", "a sum of logarithms is one of a product"),
         ("$0 = \\Delta G^\\circ + RT\\ln K$", "at the lowest point", "the slope is zero, and $Q_\\mathrm{r} = K$"))


@figure("p3-12-proof-in-four-lines", size=(FULL, 3.0), kind="drawing",
        alt="Four boxes under each other, joined by arrows. The slope is the sum of the prices times their numbers. Each price is a start plus RT "
            "times a logarithm. The starts make the standard Gibbs energy and the logarithms the quotient. At the lowest point the slope "
            "is zero and the quotient is K. Beside each box stands its reason.")
def proof(c):
    page(c, FULL, 3.0)
    h, step = 1.15, 1.78
    for k, (eq, what, why) in enumerate(LINES):
        y = 6.75 - step * k
        c.rounded_rect(0.5, y - h / 2, 6.6, y + h / 2, 0.12, color=GIBBS, width=1.5 if k == 3 else 0.9, fill=tint(GIBBS, 0.8 if k == 3 else 0.93))
        c.text((3.55, y), eq)
        words(c, (7.0, y + 0.24), what, pos="right", gap=0)
        words(c, (7.0, y - 0.24), why, pos="right", color="mutedtext", gap=0)
        if k < 3:
            c.arrow((3.55, y - h / 2 - 0.04), (3.55, y - step + h / 2 + 0.04), color=GIBBS, width=1.2)
