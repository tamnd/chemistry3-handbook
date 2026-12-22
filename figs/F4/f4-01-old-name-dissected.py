"""F4, Chapter 1, fig:nam-dissected. Three old names cut into parts, and the part of the substance that each one hides."""

from _f4_old_names import COUNT, MARK, MINUS, PLUS, STRUT, page, tint
from _f4_tags import tag

from chb.figlib import FULL, figure

NAMES = (("cristaux", "de lune", "how it looks", "silver", "nitrate", "silver nitrate", COUNT),
         ("vitriol", "de Chypre", "how it looks", "from Cyprus", "copper, sulfate", "copper(II) sulfate", MARK),
         ("sucre", "de saturne", "how it tastes", "lead", "acetate, a poison", "lead(II) acetate", COUNT))


@figure("f4-01-old-name-dissected", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Three old names in two parts each. Cristaux de lune: how it looks, and silver; the name hides nitrate. Vitriol de "
            "Chypre: how it looks, and from Cyprus; the name hides copper and sulfate. Sucre de saturne: how it tastes, and lead; "
            "the name hides acetate and that it is a poison.")
def old_name_dissected(c):
    page(c, FULL, 2.6)
    for x, words in ((2.6, "the old name"), (7.55, "what it hides"), (11.65, "today")):
        c.text((x, 6.2), STRUT + words, color="mutedtext")
    for k, (a, b, na, nb, hidden, today, colour) in enumerate(NAMES):
        y = 4.75 - 1.95 * k
        x = tag(c, 0.2, y, r"\textit{" + a + "}", 2.1, PLUS, note=na, h=0.75)
        tag(c, x, y, r"\textit{" + b + "}", 2.6, colour, note=nb, h=0.75)
        c.rounded_rect(5.85, y, 9.25, y + 0.75, 0.08, color=MINUS, width=0.9, fill=tint(MINUS, 0.9))
        c.text((7.55, y + 0.375), STRUT + hidden, color=MINUS)
        c.arrow((9.4, y + 0.375), (9.95, y + 0.375), color="muted")
        c.text((11.65, y + 0.375), STRUT + today)
