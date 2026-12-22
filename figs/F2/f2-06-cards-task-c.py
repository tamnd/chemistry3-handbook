"""F2, Chapter 6, fig:bat-cards-task-c. Task C of lab:bat-cards, laid out with the cards of the answer table, from the foot of the stand to the top."""

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure

CARDS = {1: "stand", 2: "clamp for the flask", 4: "lifting table", 5: "plate with a stirrer", 6: "stirring bar", 9: "bowl, ice, water", 10: "round flask",
         12: "thermometer", 17: "open top", 18: "hood, glass down", 19: "data sheet", 20: "a person who stays"}
PLACE = {4: (1, 0), 5: (1, 1), 9: (1, 2), 6: (2, 3), 10: (1, 3), 17: (1, 4), 1: (0, 0), 2: (0, 3), 12: (2, 4), 18: (3, 4), 19: (3, 3), 20: (3, 2)}
assert set(PLACE) == set(CARDS) and set(CARDS) == {1, 2, 4, 5, 6, 9, 10, 12, 17, 18, 19, 20} and len(set(PLACE.values())) == len(PLACE)


@figure("f2-06-cards-task-c", size=(FULL, 2.7), kind="drawing",
        alt="Twelve cards on a table. In the middle, from below: lifting table, plate with a stirrer, bowl with ice and water, round flask, open top. On the left the stand and, "
            "beside the flask, its clamp. On the right the stirring bar beside the flask and the thermometer above it. Apart from them the hood with its glass down, the data sheet and a person who stays.")
def cards(c):
    c.view(0, 20.6, 0, 11)
    c.segment((2.4, 1.95), (2.4, 7.0), width=1.0, color="muted")
    for n, (col, row) in PLACE.items():
        x, y = 0.2 + 5.2 * col, 0.2 + 2.2 * row
        colour = COLD if n in (9, 12) else "ink"
        c.rounded_rect(x, y, x + 4.6, y + 1.75, 0.2, fill=tint(COLD, 0.9) if n in (9, 12) else "white", color=colour, width=0.9)
        c.text((x + 0.25, y + 1.3), str(n), pos="right", gap=0, size="footnotesize", color=HOT)
        c.text((x + 2.3, y + 0.62), CARDS[n], gap=0, size="footnotesize")
