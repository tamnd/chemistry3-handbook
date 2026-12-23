"""E1, Preface, fig:e1-house. A house front with five floors, a door for each chapter and the question behind it."""

from _e1 import page
from _e1_00 import FLOOR, PARTS
from _e1_ideas import STRUT

from chb.figlib import FILL, FULL, figure, tint

ASK = {1: ("grey flakes:", "where from?"), 2: ("what stays", "on the hair?"), 3: ("what does", "fluoride do?"), 4: ("fifty times", "what?"),
       5: ("a coffee at four: where", "is it at eleven?"), 6: ("why does the egg", "hold on?"), 7: ("baking soda, or the", "tin beside it?"),
       8: ("how many jobs has one powder?",), 9: ("which cleaner for which dirt?",), 10: ("first wet, then", "hard: why?"), 11: ("a blue crystal:", "why white light?"),
       12: ("when is half of", "it gone?"), 13: ("what does the list not say?",), 14: ("can you find it out yourself?",)}
HIGH, WIDE = 1.62, 13.1


@figure("e1-00-house", size=(FULL, 3.6), kind="drawing",
        alt="A house front with a roof and five floors. Each floor has a time of the day and doors with numbers, and beside each door stands a question. The bathroom at seven: "
            "doors 1 to 4. The kitchen at noon: 5 to 7. The cupboard under the sink at three: 8 and 9. The living room in the evening: 10 to 12. The label at night: 13 and 14.")
def house(c):
    page(c, FULL, 3.6)
    x0, top = 0.18, 0.1 + 5 * HIGH
    c.path([(0.02, top), (x0 + 1.1, top + 0.85), (x0 + WIDE - 1.1, top + 0.85), (x0 + WIDE + 0.16, top)], closed=True, color="ink", width=1.2, fill="#B4552D", layer=FILL)
    c.text((x0 + WIDE / 2, top + 0.4), STRUT + "one house, one day, fourteen questions", color="white")
    for k, (name, chapters) in enumerate(PARTS):
        y, colour = top - (k + 1) * HIGH, FLOOR[k]
        c.path([(x0, y), (x0 + WIDE, y), (x0 + WIDE, y + HIGH), (x0, y + HIGH)], closed=True, color="ink", width=1.0, fill=tint(colour, 0.93), layer=FILL)
        c.text((x0 + 0.2, y + HIGH - 0.27), STRUT + name, pos="right", gap=0, color=colour)
        step = WIDE / len(chapters)
        for i, n in enumerate(chapters):
            x = x0 + 0.22 + i * step
            c.path([(x, y), (x + 0.75, y), (x + 0.75, y + 1.08), (x, y + 1.08)], closed=True, color="ink", width=0.9, fill=colour, layer=FILL)
            c.circle((x + 0.62, y + 0.36), 0.05, color=None, fill="white")
            c.text((x + 0.375, y + 0.74), STRUT + str(n), color="white")
            for j, words in enumerate(ASK[n]):
                c.text((x + 0.87, y + 0.56 + 0.44 * ((len(ASK[n]) - 1) / 2 - j)), STRUT + words, pos="right", gap=0)
