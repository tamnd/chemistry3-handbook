"""T3, Chapter 9, fig:dlt-zero-of-twenty. Zero signs in n tests do not mean zero harm. The curve is the largest share of harm that
still fits zero signs, at about 95 percent confidence: 1 - 0.05 ** (1 / n). The quick rule 3 / n runs just above it. At 20 tests the
share could still be about 14 percent, at 100 tests about 3. All computed, no real substance."""

from _t3 import GREY, RIGHT, WATER, page, says, words
from _t3_09 import ASK, Paper, rule_of_three
from chb.figlib import figure


@figure("t3-09-zero-of-twenty", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="A falling curve. Across: the number of tests that found no sign, from ten to a hundred. Up: the largest share of harm "
            "that still fits zero signs, from none to about a third. The more tests with nothing found, the smaller the share that "
            "could be hiding, but it never reaches zero. Points are marked at twenty tests, about 14 percent, and a hundred tests, "
            "about 3 percent. A lighter dashed line is the quick rule, three over the number of tests. All computed.")
def zero(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (2.4, 12.6), (1.7, 6.7), (10, 100), (0.0, 0.30))
    p.bottom([20, 50, 100], names=["20", "50", "100"], says="tests that found nothing")
    p.left([0.0, 0.1, 0.2, 0.3], names=["0", "0.1", "0.2", "0.3"], says="share of harm that still fits")
    p.line(lambda n: rule_of_three(n)[0], colour=GREY, width=1.1, dash="dashed")
    p.line(lambda n: rule_of_three(n)[1], colour=ASK, width=1.6)
    for n, col, lab in ((20, WATER, "up to 14 percent"), (50, GREY, "6 percent"), (100, RIGHT, "3 percent")):
        px, py = p.at(n, rule_of_three(n)[1])
        c.circle((px, py), 0.12, fill=col, color=col, width=1.0)
        words(c, px + (0.2 if n == 20 else 0.0), py + 0.45, lab, colour=col, size="small",
              pos="right" if n == 20 else "center")
    words(c, *p.at(52, rule_of_three(52)[0] + 0.045), "quick: 3 over n", colour=GREY, size="small")
    says(c, 13.2, 0.4, "computed at about 95 percent confidence, no real substance")
