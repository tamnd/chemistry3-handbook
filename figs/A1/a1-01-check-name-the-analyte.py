"""A1, Chapter 1, fig:qst-check-analyte. Three questions that came to a laboratory."""

from _a1_01 import STRUT, page, person, tint

from chb.figlib import FULL, figure

ASKED = (("A", "#1D4ED8", ("Does the well of our village", "have less than 50 mg", "of nitrate in a litre?")),
         ("B", "#B45309", ("Is there any peanut", "in this biscuit?", "My son has an allergy.")),
         ("C", "#0F6868", ("Did somebody", "add water", "to this milk?")))


@figure("a1-01-check-name-the-analyte", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three people with a question each. A: Does the well of our village have less than 50 milligrams of nitrate in a litre? B: Is there any peanut "
            "in this biscuit? My son has an allergy. C: Did somebody add water to this milk?")
def asked(c):
    page(c, FULL, 1.75)
    for k, (letter, colour, lines) in enumerate(ASKED):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.13, 2.05, x + 2.13, 4.2, 0.18, fill=tint(colour, 0.92), color=colour, width=0.9)
        c.path([(x - 0.75, 2.05), (x - 0.35, 1.62), (x - 0.35, 2.05)], color=colour, width=0.9, fill=tint(colour, 0.92))
        for i, t in enumerate(lines):
            c.text((x, 3.62 - 0.5 * i), STRUT + t)
        person(c, x - 0.1, 0.1, 1.4, colour)
        c.text((x + 0.9, 0.6), STRUT + letter)
