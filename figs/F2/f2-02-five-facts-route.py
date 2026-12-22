"""F2, Chapter 2, fig:lbl-five-facts-route. From five questions to the sections of a data sheet."""

from _f2_label import MARK, card, left, tint

from chb.figlib import FULL, figure

ROWS = [("It is in an eye. What now?", [4]), ("It is on the floor. What now?", [6]), ("What must not stand beside it?", [7, 10]), ("What do I wear?", [8]),
        ("Does it burn, and when?", [9])]
WORDS = {4: "first aid", 6: "spill", 7: "storage", 8: "gloves, eyes", 9: "physical values", 10: "what it reacts with"}


@figure("f2-02-five-facts-route", size=(FULL, 2.4), kind="map",
        alt="Five questions with arrows to sections. An eye: 4, first aid. A spill: 6. What must not stand beside it: 7, storage, and 10, what it reacts "
            "with. What to wear: 8, gloves and eyes. Does it burn: 9, physical values.")
def route(c):
    c.view(0, 13.4, 0, 6.05)
    for i, (q, sections) in enumerate(ROWS):
        y = 5.45 - 1.2 * i
        card(c, 0.05, y - 0.45, 5.5, y + 0.45)
        left(c, 0.3, y, q)
        for k, n in enumerate(sections):
            x = 6.6 + 2.75 * k
            c.arrow((5.55 if k == 0 else x - 0.35, y), (x - 0.05, y), width=1.2)
            w = 2.35 if k == 0 else 3.95
            card(c, x, y - 0.45, x + w + (0.7 if len(sections) == 1 else 0), y + 0.45, fill=tint(MARK, 0.82), color=MARK)
            left(c, x + 0.15, y, str(n), size="large", color=MARK)
            left(c, x + 0.75, y, WORDS[n])
