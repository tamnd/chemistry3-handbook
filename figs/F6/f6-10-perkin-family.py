"""F6, Chapter 10, fig:dye-family. Seven people and one colour; a line stands for help that a source tells of."""

from _f6_10 import FULL, GREY, INK, SOURCE, VIOLET, WOOD, bold, figure, page, person, say

PEOPLE = {"William": (6.7, 3.3, VIOLET, "student"), "Hofmann": (1.6, 6.0, GREY, "teacher"), "Church": (1.6, 3.3, SOURCE, "friend, painter"), "Thomas": (4.6, 0.75, WOOD, "brother, builder"),
          "George": (8.8, 0.75, WOOD, "father, builder"), "Pullar": (11.8, 3.3, SOURCE, "dyer in Perth"), "Keith": (11.8, 6.0, SOURCE, "silk dyer")}
HELP = (("Hofmann", "William", "the idea of quinine", (5.0, 5.9)), ("Church", "William", "``go on''", (3.95, 4.03)), ("Thomas", "William", "the first ounces", (4.2, 2.6)), ("George", "William", "his savings", (8.9, 2.6)),
        ("Pullar", "William", "``if'', and tests", (9.45, 4.03)), ("Keith", "William", "the first vats", (8.5, 5.9)), ("Pullar", "Keith", "", (0, 0)), ("Thomas", "George", "one works", (6.7, 1.48)))
LINES = (((2.55, 5.85), (5.85, 4.35)), ((2.4, 3.75), (5.75, 3.75)), ((5.1, 1.95), (5.85, 2.55)), ((8.3, 1.95), (7.55, 2.55)), ((11.0, 3.75), (7.65, 3.75)), ((10.85, 5.85), (7.55, 4.35)), ((11.8, 4.5), (11.8, 5.05)), ((5.4, 1.2), (8.0, 1.2)))


@figure("f6-10-perkin-family", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Seven busts without faces joined by lines. In the middle William, a student, in violet. Around him Hofmann, his teacher, with the idea of quinine; Church, his friend, who says go on; Thomas, his brother, with the first ounces; "
            "George, his father, with his savings; Pullar, a dyer in Perth, with an if and tests; Keith, a silk dyer, with the first vats. Lines also join Pullar with Keith and Thomas with George.")
def family(c):
    page(c, FULL, 3.0)
    for a, b in LINES:
        c.segment(a, b, color="#9AA5B4", width=1.6)
    for a, b, words, at in HELP:
        if words:
            c.text(at, words, pos="center", size="footnotesize", color=INK)
    for name, (x, y, colour, what) in PEOPLE.items():
        s = 1.35 if name == "William" else 1.0
        person(c, x, y, colour, s)
        say(c, x, y - 0.22, bold(name), size="small")
        say(c, x, y - 0.6, what, color=GREY)
