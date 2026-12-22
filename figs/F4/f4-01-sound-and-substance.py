"""F4, Chapter 1, fig:nam-sound. Two questions about a name that have nothing to do with each other: how it sounds, and
whether the substance is a food or a danger."""

from _f4_names import MARK, MINUS, STRUT, card, page, tint

from chb.figlib import FULL, figure


@figure("f4-01-sound-and-substance", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table with two rows and two columns. Sounds friendly, in food: sugar, cream of tartar. Sounds friendly, dangerous: "
            "sugar of lead, oil of vitriol. Sounds hard, in food: sodium hydrogencarbonate, and "
            "2-hydroxypropane-1,2,3-tricarboxylic acid, which is in lemon juice. Sounds hard, dangerous: lead(II) acetate, sodium hydroxide.")
def sound_and_substance(c):
    page(c, FULL, 2.45)
    left, w, h = 2.2, 5.55, 2.6
    for i, (head, colour) in enumerate((("in your food", MARK), ("poison, or burns the skin", MINUS))):
        c.text((left + w * (i + 0.5) + 0.1 * i, 5.85), STRUT + head, color=colour)
    cells = ((("sugar", 0), ("cream of tartar", 0)), (("sugar of lead", 0), ("oil of vitriol", 0)),
             (("sodium hydrogencarbonate", 0), ("2-hydroxypropane-1,2,3-tricarboxylic acid", 1)), (("lead(II) acetate", 0), ("sodium hydroxide", 0)))
    for j, words in enumerate(("sounds friendly", "sounds hard")):
        y0 = 2.9 - 2.75 * j
        c.text((1.05, y0 + h / 2 + 0.22), STRUT + words.split()[0])
        c.text((1.05, y0 + h / 2 - 0.22), STRUT + words.split()[1])
        for i, colour in enumerate((MARK, MINUS)):
            x0 = left + (w + 0.1) * i
            c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.1, color=colour, width=0.8, fill=tint(colour, 0.94))
            for k, (name, small) in enumerate(cells[2 * j + i]):
                y = y0 + (1.9 if k == 0 else 0.8)
                if small:
                    c.rounded_rect(x0 + 0.2, 0.42, x0 + w - 0.2, 1.38, 0.08, width=0.8, fill="white", color=colour)
                    c.text((x0 + w / 2, 1.12), STRUT + "2-hydroxypropane-", pos="center")
                    c.text((x0 + w / 2, 0.68), STRUT + "1,2,3-tricarboxylic acid", pos="center")
                else:
                    card(c, x0 + w / 2, y, name, w - (1.0 if len(name) > 20 else 2.0), colour=None)
