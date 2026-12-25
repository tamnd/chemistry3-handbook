"""P6, Chapter 7, fig:keq-needs. Four questions to a computed constant."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, R, SMALL, WAY, exp, page, rect, words

from chb.figlib import figure

ROWS = (("How well is the floor known?", "Ask for its error in kJ/mol.", "5 kJ/mol: a factor of 7.5 at 298 K", ENERGY),
        ("Do its parts hang loosely?", "Look at the lowest frequencies.", "ethane, 1000 K: 11 \\% for each bond", MANY),
        ("Are the molecules by themselves?", "Ask for the pressure, or if it is a liquid.", "in water: only half of the answer", WAY),
        ("Is the reaction at rest?", "Ask if $K$ stays when you wait longer.", "cold hydrogen: weeks away from its $K$", FACTOR))


@figure("p6-07-what-the-method-needs", size=(FULL, 2.6), kind="drawing",
        alt="Four rows. How well is the floor known: ask for its error; 5 kilojoule per mole are a factor of 7.5 at 298 kelvin. Do its parts hang "
            "loosely: look at the lowest frequencies; 11 percent for each loose bond of ethane at 1000 kelvin. Are the molecules by themselves: ask "
            "for the pressure; in water it is only half of the answer. Is the reaction at rest: ask if K stays; cold hydrogen is weeks away.")
def f(c):
    page(c, FULL, 2.6)
    assert f"{exp(5000 / (R * 298.15)):.1f}" == "7.5"
    words(c, 0.75, 6.25, "the question, and how you ask it", pos="right", size=SMALL, color=GREY)
    words(c, 7.35, 6.25, "what a bad answer costs", pos="right", size=SMALL, color=GREY)
    for i, (question, how, cost, color) in enumerate(ROWS):
        y = 4.65 - 1.45 * i
        rect(c, 0.2, y, 13.25, y + 1.25, color=color, fill=color, k=0.92, width=0.8)
        rect(c, 0.2, y, 0.45, y + 1.25, color=color, fill=color, k=0.1, width=0.8)
        words(c, 0.75, y + 0.85, question, pos="right", color=color)
        words(c, 0.75, y + 0.35, how, pos="right", size=SMALL)
        words(c, 7.35, y + 0.62, cost, pos="right", size=SMALL)
