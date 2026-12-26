"""T3, Chapter 3, fig:cta-summary-tree. Which question, which number."""

from _t3 import GREY, page, tint, words

from chb.figlib import figure

LEAVES = (("How good was the work", "against the promise?", "yield", "measured"), ("Which atoms have a place", "in the product?", "atom economy", "computed"),
          ("What became of all", "the reagents?", "RME", "both together"), ("What goes into the bin", "for one kilogram?", "E factor", "say what counts"),
          ("What comes through the", "gate for one kilogram?", "PMI = E + 1", "say what counts"))


@figure("t3-03-summary-tree-of-metrics", size=(5.3, 3.5), kind="drawing",
        alt="Five questions with an arrow to five numbers. How good was the work against the promise: yield, measured. Which atoms have a place in the product: atom economy, computed. What became of all the reagents: reaction mass efficiency. What goes into the bin for one kilogram: E factor. What comes through the gate: PMI, which is E plus 1. Below: what it is, and whom it harms, none of the five says.")
def tree(c):
    page(c, 5.3, 3.5)
    for i, (q1, q2, name, how) in enumerate(LEAVES):
        y = 8.15 - 1.42 * i
        c.rounded_rect(0.3, y - 0.55, 5.6, y + 0.55, 0.1, color=GREY, width=0.8)
        words(c, 2.95, y, [q1, q2], line=0.44)
        c.segment((5.6, y), (6.9, y), width=1.1, arrow="->")
        c.rounded_rect(6.9, y - 0.42, 9.8, y + 0.42, 0.1, color="ink", width=1.1, fill=tint(GREY, 0.9))
        words(c, 8.35, y, name)
        words(c, 10.0, y, how, pos="right", colour="mutedtext")
    words(c, 0.3, 0.95, "What is it, and whom does it harm? None of the five knows.", pos="right")
