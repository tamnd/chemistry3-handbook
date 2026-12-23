"""P4, Chapter 15, fig:clo-three-cases. Three reactions of the volume: what we know, how, and what is open."""

from _p4_15 import FORMED, FULL, HIDDEN, HOI, NEW, card, page, tint

from chb.figlib import figure


@figure("p4-15-three-cases-again",
        size=(FULL, 2.6),
        aspect="auto",
        kind="drawing",
        alt="A table with three columns. N2O5: the hidden NO3 was seen by its colour; constants from other experiments; strongest "
        "case. Hydrogen and bromine: five steps in a chain; a strange law, and a lamp that fits; how many turns there are is "
        "computed, not seen. The clock: a hidden molecule at a fork; two laws, borrowed constants; the order two of 2019 is "
        "open.")
def three_cases_again(c):
    page(c, FULL, 2.6)
    for y, w in ((5.0, "we know"), (3.2, "from"), (1.35, "open")):
        c.text((0.1, y - 0.25), w, pos="right", gap=0, color="muted")
    for x, name, col, cells in (
        (
            1.75,
            "$\\mathrm{N_2O_5}$",
            NEW,
            (
                ("a balance, and", "a hidden $\\mathrm{NO_3}$"),
                ("its colour, and", "borrowed constants"),
                ("little: three kinds", "of evidence meet"),
            ),
        ),
        (
            5.7,
            "hydrogen and bromine",
            FORMED,
            (("a chain with", "five steps"), ("a strange law,", "and a lamp"), ("no other law here", "proves the list")),
        ),
        (
            9.65,
            "the clock",
            HIDDEN,
            (("a fork with", "a hidden $" + HOI + "$"), ("two laws, and", "borrowed constants"), ("the order two", "of 2019")),
        ),
    ):
        c.text((x + 1.85, 6.15), name, pos="center", color=col)
        for y, words in zip((4.15, 2.35, 0.45), cells, strict=True):
            card(c, x, y - 0.15, x + 3.7, y + 1.4, col, tint(col, 0.93))
            for i, w in enumerate(words):
                c.text((x + 1.85, y + 0.88 - 0.52 * i), w, pos="center")
