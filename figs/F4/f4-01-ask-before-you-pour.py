"""F4, Chapter 1, fig:nam-ask. Three questions to a bottle, in this order, and what to do when nobody can answer."""

from _f4_names import COUNT, MARK, MINUS, STRUT, card, page

from chb.figlib import FULL, figure

STEPS = (("Is there a formula?", "Read it. It says what is inside."), ("Is there a number?", "Look it up. One number, one substance."),
         ("Who filled the bottle?", "Ask that person, or the shop."))


@figure("f4-01-ask-before-you-pour", size=(FULL, 2.4), aspect="auto", kind="map",
        alt="Three questions, one under the other. Is there a formula? Yes: read it. If not: is there a number? Yes: look it up. If "
            "not: who filled the bottle? If there is an answer, ask that person or the shop. If there is none: nobody uses it, and "
            "the closed bottle goes to the collection point for dangerous waste.")
def ask_before_you_pour(c):
    page(c, FULL, 2.4)
    for k, (q, yes) in enumerate(STEPS):
        y = 5.4 - 1.5 * k
        card(c, 2.3, y, q, 4.2, colour=COUNT, h=0.7)
        c.arrow((4.5, y), (6.3, y), color=MARK)
        c.text((5.35, y + 0.3), STRUT + "yes", color=MARK)
        c.text((6.5, y), STRUT + yes, pos="right", gap=0)
        c.arrow((2.3, y - 0.4), (2.3, y - 1.08 if k < 2 else y - 1.05), color=MINUS)
        c.text((2.5, y - 0.75), STRUT + ("no" if k < 2 else "nobody knows"), pos="right", gap=0, color=MINUS)
    card(c, 6.7, 0.95, "Nobody uses it. The closed bottle goes to the collection point for dangerous waste.", 13.0, colour=MINUS, h=0.7)
