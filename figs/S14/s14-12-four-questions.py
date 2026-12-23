"""S14, Chapter 12, fig:des-four-questions. What each structure answers to the four questions, as a rule of thumb."""

from _s14_12 import KINDS, badge, page, table

from chb.figlib import FULL, figure

NAMES = {"molecular": "small molecules", "ionic": "ions", "metallic": "metal", "giant": "giant covalent"}
ANSWERS = {"molecular": ("yes", "no", "some do", "no"), "ionic": ("no", "no", "many do", "yes"), "metallic": ("few do", "yes", "no", "yes"),
           "giant": ("no", "seldom", "no", "seldom")}


def name(kind):
    def draw(c, x, y):
        badge(c, x - 1.35, y, kind)
        c.text((x - 0.95, y), r"\strut " + NAMES[kind], pos="right", gap=1)
    return draw


@figure("s14-12-four-questions", size=(FULL, 1.8), kind="drawing",
        alt="A table with four structures and four questions. Below 300 degrees melted or gone: molecules yes, ions no, metal few do, giant no. The dry solid conducts: "
            "metal yes, giant seldom, the others no. Dissolves in water: some molecules, many ionic solids, no metal, no giant. Conducts melted or dissolved: ions and metal yes, giant seldom.")
def questions(c):
    page(c, FULL, 1.8)
    rows = [[name(k), *ANSWERS[k]] for k in KINDS]
    lines = (("melted or gone", "below 300 °C?"), ("the dry solid", "conducts?"), ("dissolves", "in water?"), ("conducts, melted", "or dissolved?"))

    def head(two):
        def draw(c, x, y):
            for s, t in zip((0.2, -0.2), two, strict=True):
                c.text((x, y + s), r"\strut " + t, pos="center", size="footnotesize")
        return draw
    table(c, 0.1, 4.45, [3.66, 2.4, 2.4, 2.2, 2.6], rows, [None, *map(head, lines)], 0.8, 0.95)
