"""F6, Chapter 9, fig:crd-check-which-fact. Three cards of 1869 in trouble, and what was known about each."""

from _f6_09 import FULL, GREY, SOFT, card, box, figure, page, say

THREE = (("U", "116", ("weight: from a formula", "formula: a guess", "like: a heavy metal", "sits with: B and Al")), ("Au", "197?", ("weight: well known", "formula: well known", "like: Cu and Ag", "sits with: B and Al")),
         ("Te", "128?", ("weight: done with care", "formula: as for S, Se", "like: S and Se", "sits before: I, 127")))


@figure("f6-09-check-which-fact", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="Three cards with four facts each. Uranium 116: the weight comes from a formula, the formula is a guess, it is a heavy metal, it sits with boron and aluminium. Gold 197: weight and formula are well known, it is like "
            "copper and silver, it sits with boron and aluminium. Tellurium 128: weighed with care, like sulfur and selenium, it sits before iodine, 127.")
def which(c):
    page(c, FULL, 1.75)
    for k, (symbol, weight, facts) in enumerate(THREE):
        x = 0.05 + 4.5 * k
        box(c, x, 0.1, x + 4.3, 4.35, SOFT, "#FAFAF7")
        card(c, x + 2.15, 3.6, symbol, weight)
        for n, words in enumerate(facts):
            head, rest = words.split(": ")
            say(c, x + 0.2, 2.55 - 0.6 * n, rf"\textcolor[HTML]{{{GREY[1:]}}}{{{head}:}} {rest}", pos="right")
