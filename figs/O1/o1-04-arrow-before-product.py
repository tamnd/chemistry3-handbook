"""O1, Chapter 4, fig:psh-before-product. First the molecules, then the arrows, and only then the product."""

from _o1_04 import page, state, step, tint, way, words

from chb.figlib import FULL, figure

H = 2.95
SAY = ["1. Cover the product.", "2. Draw the arrows.", "3. Move the card."]


@figure("o1-04-arrow-before-product", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three rows with water and hydrogen chloride on the left. In the first row there is no arrow and a card with a question "
            "mark covers the product. In the second row the two curved arrows are drawn and the card still lies there. In the "
            "third row the card has moved, and the oxonium ion and the chloride ion are there.")
def before_product(c):
    page(c, FULL, H)
    m = step("hydrogen-chloride-and-water")
    for k, y in enumerate((6.3, 3.75, 1.2)):
        words(c, 0.2, y, SAY[k], pos="right")
        d, _ = state(c, m, 1, 4.3, y, bond=0.85, arrows=k > 0)
        x = way(c, d.box[2] + 0.35, y, 0.85) + 0.35
        if k == 2:
            state(c, m, 2, x, y, bond=0.85)
        else:
            c.rounded_rect(x, y - 0.95, x + 3.9, y + 0.95, 0.12, fill=tint("#6B7280", 0.75), color="muted", width=0.8)
            words(c, x + 1.95, y, "?")
        if k:
            c.segment((0.2, y + 1.27), (13.2, y + 1.27), color="light", width=0.8)
