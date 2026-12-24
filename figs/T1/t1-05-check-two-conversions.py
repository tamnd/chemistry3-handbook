"""T1, Chapter 5, Section 2, check question. Four sentences: which line does each of them mean?"""

from _t1 import dotted_box, page, words
from _t1_02 import card
from _t1_05 import X, loop

from chb.figlib import FULL, figure

H = 3.5
SAY = {"A": ["Of the gas that enters the reactor,", r"15 percent turn into ammonia."], "B": ["From 100 t of gas that we buy", "we make 97 t of product."],
       "C": ["A better catalyst has raised our share", "from 15 to 18 percent, and we buy", "as much gas as before."], "D": ["Only 3 percent of the feed", "leave with the purge."]}


@figure("t1-05-check-two-conversions", size=(FULL, H), kind="drawing",
        alt="A small loop with a line round the reactor and a line round the plant. Below it four sentences. A: of the gas that enters the reactor, 15 percent turn into ammonia. B: from 100 t of gas that we buy we make 97 t of product. C: a better catalyst has raised our share from 15 to 18 percent, and we buy as much gas as before. D: only 3 percent of the feed leave with the purge.")
def way(c):
    page(c, FULL, H)
    y = 6.5
    loop(c, y, up=1.3, down=0.75, numbers=(), names=False, thin=True, boxes=("reactor", "part"), h=0.8, x={"in": 1.2, "out": 12.3})
    dotted_box(c, X["react"] - 1.05, y - 0.6, X["react"] + 1.05, y + 0.6)
    dotted_box(c, 2.2, 5.45, 11.6, 8.25)
    words(c, X["react"], y + 0.88, "small")
    words(c, 12.2, 8.0, "large")
    for k, (name, lines) in enumerate(SAY.items()):
        x, v = 0.2 + 6.65 * (k % 2), 2.6 - 2.35 * (k // 2)
        card(c, x, v, x + 6.4, v + 2.05)
        words(c, x + 0.4, v + 1.72, name, size="large")
        words(c, x + 3.4, v + 1.0, lines)
