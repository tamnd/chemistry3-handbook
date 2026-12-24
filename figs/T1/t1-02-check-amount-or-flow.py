"""T1, Chapter 2, Section 1, the check question. Six sentences from a newspaper that does not exist."""

from _t1 import GREY, page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 2.5
LINES = (("a", ["The mill sends out", "1100 t of sugar each day."]), ("b", ["A ship brought", "60,000 t of wheat."]),
         ("c", ["The town uses", "9 million litres of water."]), ("d", ["The pumps lift", "300 litres per second."]),
         ("e", ["The lake holds", "4 million m³ of water."]), ("f", ["The factory saves", "40 tonnes of water."]))


@figure("t1-02-check-amount-or-flow", size=(FULL, H), kind="drawing",
        alt="Six slips with sentences. a: The mill sends out 1100 tonnes of sugar each day. b: A ship brought 60,000 tonnes of wheat. c: The town uses 9 million litres of water. d: The pumps lift 300 litres per second. e: The lake holds 4 million cubic metres of water. f: The factory saves 40 tonnes of water.")
def way(c):
    page(c, FULL, H)
    for k, (n, t) in enumerate(LINES):
        x, y = 0.15 + 6.7 * (k % 2), 4.35 - 2.05 * (k // 2)
        card(c, x, y, x + 6.45, y + 1.8, None, GREY, 0.95)
        words(c, x + 0.45, y + 0.9, n, colour="mutedtext", size="large")
        words(c, x + 3.5, y + 0.9, t)
