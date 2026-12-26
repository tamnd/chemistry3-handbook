"""O3, Chapter 11, fig:ipr-summary-card. The four kinds of steps, and the three stops with their clues."""

from _o3_11 import LEFT_OVER, MODELS, OUT, STRUT, page, pair_of_ions
from _o3_ideas import card
from chb.figlib import FULL, figure


@figure("o3-11-summary-solvent-card", size=(FULL, 3.35), kind="map",
        alt="Two cards, one over the other. The upper one has four kinds of steps with an arrow each: a bond opens, up; two neutral ones meet, up; an ion meets a neutral one, a little down; plus and minus meet, down. The lower one has the contact pair, the separated pair and the free ions, and the clue that sees each of them.")
def views(c):
    page(c, FULL, 3.35)
    card(c, 0.2, 8.3, 13.06, 3.25, "more ionising power: how fast is the step?", (), MODELS["A"])
    for k, (a, b, long, t) in enumerate((("a bond", "opens", 1.0, "much faster"), ("two neutral", "ones meet", 1.0, "much faster"), ("an ion meets", "a neutral one", -0.45, "a little slower"), ("plus and", "minus meet", -1.0, "much slower"))):
        x = 1.75 + 3.25 * k
        ink = LEFT_OVER if long > 0 else OUT
        c.text((x - 0.3, 7.15), STRUT + a)
        c.text((x - 0.3, 6.72), STRUT + b)
        c.arrow((x + 1.05, 6.93 - 0.48 * long), (x + 1.05, 6.93 + 0.48 * long), color=ink, width=2.0)
        c.text((x, 5.65), STRUT + t, color=ink)
    card(c, 0.2, 4.7, 13.06, 4.4, "where are the two ions, and how do you see it?", (), MODELS["C"])
    for x, kind, t, clue in ((2.1, "contact", "contact pair", ("more product", "from the back")), (6.0, "solvent", "separated pair", ("a salt that", "catches pairs")), (10.3, "free", "free ions", ("a common ion", "slows"))):
        pair_of_ions(c, x, 2.75, kind, 0.42)
        c.text((x, 3.8), STRUT + rf"\textbf{{{t}}}")
        c.text((x, 1.45), STRUT + clue[0])
        c.text((x, 1.02), STRUT + clue[1])
    c.text((6.73, 0.58), STRUT + "The hand is lost, or a marked atom has moved: a pair came home.", color="mutedtext")
