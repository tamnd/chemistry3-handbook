"""T3, Chapter 4, fig:svt-summary. Four questions to a solvent, in the order in which they help."""

from _t3 import GREY, ROUND, STRUT, page, tint, words

from chb.figlib import figure


@figure("t3-04-summary-ask-the-solvent", size=(5.3, 2.6), kind="story",
     alt="Four boxes in a row, joined by arrows. 1 need: do I need it? 2 neighbour: what dissolves near by? 3 return: what share comes back? 4 heat: what does each turn cost? Under each box stands what helps to answer: the four jobs, the map, 1 over 1 minus r, the heat to boil.")
def ask(c):
    page(c, 5.3, 2.6)
    cards = (("need", ["Do I need", "it at all?"], "four jobs"), ("neighbour", ["What lies", "near on the map?"], "three numbers"), ("return", ["How much", "comes back?"], "$1/(1-r)$ turns"), ("heat", ["What does", "each turn cost?"], "MJ for each kg"))
    for k, (name, ask_, tool) in enumerate(cards):
        x = 1.75 + 3.32 * k
        c.rounded_rect(x - 1.47, 2.15, x + 1.47, 5.4, 0.12, color=ROUND if k == 2 else GREY, width=1.4 if k == 2 else 0.8, fill=tint(ROUND if k == 2 else GREY, 0.93))
        words(c, x, 4.9, f"{k + 1}  {name}", colour=ROUND if k == 2 else "ink")
        words(c, x, 3.55, ask_)
        c.text((x, 1.5), STRUT + tool, size="small", color="mutedtext")
        if k < 3:
            c.arrow((x + 1.5, 3.75), (x + 1.83, 3.75), color="ink", width=1.2)
    words(c, 0.28, 0.65, "And who made the guide, when, and for which use?", pos="right", colour="mutedtext")
