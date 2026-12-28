"""Q2, Chapter 1, fig:pln-flow. Eight steps from a question to a number, with the most common mistake at each."""
from _q2_01 import BAD, FULL, HYBRID, STRUT, card, figure, page, tint

STEPS = (("Ask", "a question about the substance", "an order to a program and no question"), ("Find the difference", "same atoms on both sides", "two different heaps"),
         ("Choose the model", "phase, shapes, temperature", "only the first shape that appears"), ("Choose the method", "with a source for its error", "what the last paper used"),
         ("Allow an error", "where does the answer change?", "“as good as possible”"), ("Test", "a case with a measured answer", "the test comes after the result"),
         ("Compute", "and look at every end", "a run that did not come to rest"), ("Report", "difference, error, all tries", "only the try that fits"))


@figure("q2-01-flow-of-a-calculation", size=(FULL, 3.5), kind="drawing",
        alt="Eight blue boxes under each other with arrows: ask, find the difference, choose the model, choose the method, set the allowed error, test a known case, compute, report. Beside each box stands in red the most common mistake: an order and no question, two different heaps, "
            "only the first shape, what the last paper used, as good as possible, the test after the result, a run that did not come to rest, only the try that fits.")
def flow(c):
    page(c, FULL, 3.5)
    c.text((3.9, 8.6), STRUT + "what you do", color=HYBRID)
    c.text((7.95, 8.6), STRUT + "what goes wrong most often", color=BAD, pos="right", gap=0)
    d = 1.04
    for i, (a, b, wrong) in enumerate(STEPS):
        y = 7.85 - d * i
        card(c, 0.2, y - 0.37, 7.5, y + 0.37, color=HYBRID, fill=tint(HYBRID, 0.92), width=1.0)
        c.text((0.4, y), STRUT + f"{i + 1}  {a}", pos="right", gap=0, color=HYBRID)
        c.text((7.3, y), STRUT + b, pos="left", gap=0)
        c.text((7.95, y), STRUT + wrong, pos="right", gap=0, color=BAD)
        if i < 7:
            c.arrow((3.85, y - 0.39), (3.85, y - d + 0.39), color=HYBRID, width=1.4)
