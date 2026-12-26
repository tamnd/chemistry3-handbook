"""M1, Chapter 2, fig:gnt-summary. Four ways to the length of a chain."""

from _m1_02 import CHAIN, FULL, SMALL, bold, figure, page, table

ROWS = [[bold("way"), bold("what it asks"), bold("what it needs"), bold("where it ends")],
        [[bold("ends")], ["How many ends has", "a gram?"], ["ends that react,", "and no branches"], ["above some 20,000 g/mol", "with a burette"]],
        [[bold("pressure")], ["How many particles", "push at a wall?"], ["a wall that holds", "all chains back"], ["at a millimetre of water,", "or when short ones leak"]],
        [[bold("viscosity")], ["How far does a", "chain reach?"], ["a line through", "known samples"], ["at another polymer", "or another solvent"]],
        [[bold("spinning")], ["How fast does a", "molecule sink?"], ["a fast wheel", "and light"], ["at small molecules,", "which spread too fast"]]]


@figure("m1-02-summary-four-ways-to-count", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="A table with four rows: ends, pressure, viscosity and spinning. For each way it says what it asks, what it needs and where it ends. The ends stop near 20,000 grams per mole, the pressure at a millimetre of water, the viscosity at another "
            "polymer, the spinning at small molecules.")
def four(c):
    page(c, FULL, 2.75)
    table(c, 0.1, 6.85, [2.0, 3.6, 3.45, 4.2], ROWS, [0.6, 1.45, 1.45, 1.45, 1.45], inks=[CHAIN, "ink", "ink", SMALL])
