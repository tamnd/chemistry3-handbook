"""F4, Chapter 13, fig:wor-no-promise. What the triangle answers and what it does not."""

from _f4_tags import cross, hook
from _f4_world import MARK, MINUS, STRUT, page, tint, triangle

from chb.figlib import WIDE, figure

ASKED = (("Which plastic is it?", "polypropylene", True), ("Does my town collect it?", "ask the town", False),
         ("Was it made from old plastic?", "read the label", False), ("Will somebody make it into something new?", "nobody can say", False))


@figure("f4-13-triangle-is-no-promise", size=(WIDE, 1.95), aspect="auto", kind="drawing",
        alt="A triangle with a 5 and the letters PP beside four questions. Which plastic is it? The triangle answers: polypropylene. Does my "
            "town collect it? No answer, ask the town. Was it made from old plastic? No answer, read the label. Will somebody make it into "
            "something new? No answer, nobody can say.")
def triangle_is_no_promise(c):
    page(c, WIDE, 1.95)
    triangle(c, 1.25, 2.55, 1.1, "5", "PP", MARK)
    for i, (question, answer, good) in enumerate(ASKED):
        y = 3.78 - 1.2 * i
        colour = MARK if good else MINUS
        c.rounded_rect(2.75, y, 10.75, y + 1.05, 0.1, width=0.8, fill=tint(colour, 0.92), color=colour)
        c.text((3.7, y + 0.75), STRUT + question, pos="right", gap=0)
        c.text((3.7, y + 0.3), STRUT + answer, pos="right", gap=0, color=colour)
        (hook if good else cross)(c, 3.22, y + 0.52)
