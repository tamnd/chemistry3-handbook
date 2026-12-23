"""S15, Chapter 12, fig:sig-check-digits. Four sums with the displays of a calculator."""

from _s15 import STRUT, page
from _s15_12 import N_A, display

from chb.figlib import figure

assert f"{10.0 / 58.44:.9f}" == "0.171115674" and f"{2.0 * N_A:.3e}" == "1.204e+24" and f"{118.42 - 115.8:.2f}" == "2.62" and abs(90.24 / 12 - 7.52) < 1e-9
SUMS = (("(a)", r"10.0 g $\div$ 58.44 g/mol", "0.171115674"), ("(b)", r"2.0 mol $\times$ 6.02 $\times$ 10$^{23}$ for each mole", "1.204E24"),
        ("(c)", r"118.42 g $-$ 115.8 g", "2.62"), ("(d)", r"90.24 g $\div$ 12 coins", "7.52"))


@figure("s15-12-check-digits", size=(5.0, 1.75), kind="drawing",
        alt=("Four sums with displays. a: 10.0 g divided by 58.44 g/mol, 0.171115674. b: 2.0 mol times 6.02 times ten to the 23, 1.204E24. "
             "c: 118.42 g minus 115.8 g, 2.62. d: 90.24 g divided by 12 coins, 7.52."))
def draw(c):
    page(c, 5.0, 1.75)
    for k, (name, words, shown) in enumerate(SUMS):
        y = 3.85 - 1.05 * k
        c.text((0.3, y), STRUT + name, pos="right")
        c.text((1.1, y), STRUT + words, pos="right")
        display(c, 10.6, y, shown, w=3.2)
