"""A1, Chapter 3, fig:std-check-order. Six cards of one chain in a wrong order. The numbers are invented."""

from _a1_03 import STRUT, page, paper

from chb.figlib import FULL, figure

CARDS = (("A", "a certificate", "99.99 \\%, $\\pm$ 0.01 \\%"), ("B", "a tablet", "502 mg, $\\pm$ 2 mg"), ("C", "the units", "ampere, second, kilogram"),
         ("D", "a base", "0.1012 mol/L"), ("E", "a current and a clock", "2.5035 mmol, $\\pm$ 0.0001"), ("F", "a jar of phthalate", "0.5113 g, $\\pm$ 0.0002 g"))


@figure("a1-03-check-order-the-chain", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six cards. A, a certificate, 99.99 percent. B, a tablet, 502 mg with 2 mg of doubt. C, the units ampere, second and kilogram. D, a base, 0.1012 mol/L, without a "
            "doubt. E, a current and a clock, 2.5035 mmol. F, a jar of phthalate, 0.5113 g with 0.0002 g of doubt.")
def cards(c):
    page(c, FULL, 1.75)
    for k, (letter, name, number) in enumerate(CARDS):
        x, y = 0.1 + 4.5 * (k % 3), 2.35 - 2.2 * (k // 3)
        paper(c, x, y, 4.25, 1.95)
        c.text((x + 0.3, y + 1.5), STRUT + f"\\textbf{{{letter}}}", color="#1D4ED8")
        c.text((x + 2.12, y + 1.05), STRUT + name)
        c.text((x + 2.12, y + 0.45), STRUT + number, color="mutedtext")
