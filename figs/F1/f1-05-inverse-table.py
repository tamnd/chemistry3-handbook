"""F1, Chapter 5, fig:are-inverse-table. The card of the slopes read backwards."""

import math

from chb.figlib import FULL, figure, table

ROWS = (("$a$, a fixed number", "$a\\,x$", "heat, at a fixed heat capacity"),
        ("$x^n$, not $n = -1$", r"$x^{n+1}/(n+1)$", "$1/r^2$ between two charges"),
        ("$1/x$", r"$\ln x$", "work of a gas"),
        (r"$\mathrm{e}^{kx}$", r"$\mathrm{e}^{kx}/k$", "a current that decays"),
        (r"$a\,f$", r"$a$ times that of $f$", "another unit"),
        (r"$f + g$", "that of $f$ plus that of $g$", "two peaks in one curve"))

_H = 1e-6
for _f, _d in ((lambda x: x ** 3.5 / 3.5, lambda x: x ** 2.5), (lambda x: -1 / x, lambda x: x ** -2), (math.log, lambda x: 1 / x),
               (lambda x: math.exp(-0.3 * x) / -0.3, lambda x: math.exp(-0.3 * x))):
    assert abs((_f(1.7 + _H) - _f(1.7 - _H)) / (2 * _H) - _d(1.7)) < 1e-8


@figure("f1-05-inverse-table", size=(FULL, 2.1), kind="drawing",
        alt="A table with a formula, a formula that has it as its slope, and a place in chemistry. A fixed number a has a x. x to "
            "the n has x to the n plus 1 over n plus 1, but not for n equal to minus 1. 1 over x has ln x. e to the kx has e to "
            "the kx over k. Then the lines for a fixed factor and a sum.")
def inverse_table(c):
    t = table.Table(c, ROWS, head=("height", "what has this slope", "where you meet it"), align="left", height=0.64, least=3.5)
    t.tint(col=1)
