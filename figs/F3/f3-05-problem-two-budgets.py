"""F3, Chapter 5, fig:bud-problem-two-budgets. Two budgets for one pipette. The numbers are made up."""

from _f3_05 import MEAN, READ

from chb.figlib import WIDE, figure

CARDS = (("Mai", READ, (("volume, from the maker,", ""), ("flat", "0.017"))),
         ("Jonas", MEAN, (("volume, from the maker,", ""), ("triangle", "0.012"), ("my hand, ten fills", "0.02"), ("temperature", "0.01"))))


@figure("f3-05-problem-two-budgets", size=(WIDE, 1.9), kind="drawing",
        alt="Two cards. Mai: volume from the maker, flat, 0.017 millilitres, and nothing else. Jonas: volume from the maker, triangle, 0.012; my hand, "
            "ten fills, 0.02; temperature 0.01.")
def problem_two_budgets(c):
    for x, (name, colour, lines) in zip((0, 11.6), CARDS, strict=True):
        c.polygon([(x, 0), (x + 10.8, 0), (x + 10.8, 6.6), (x, 6.6)], color=colour, width=1.0, fill="white")
        c.text((x + 0.5, 5.9), name, pos="right", gap=0, color=colour)
        c.text((x + 10.3, 5.9), r"$u$, in mL", pos="left", gap=0)
        c.segment((x + 0.5, 5.35), (x + 10.3, 5.35), color=colour, width=0.8)
        for i, (words, u) in enumerate(lines):
            c.text((x + 0.5, 4.6 - 1.05 * i), words, pos="right", gap=0)
            c.text((x + 10.3, 4.6 - 1.05 * i), u, pos="left", gap=0)
