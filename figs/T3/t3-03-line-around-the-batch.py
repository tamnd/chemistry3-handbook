"""T3, Chapter 3, fig:cta-line-around. The same box with three lines."""

from _t3 import GONE, GREY, LINE, WATER, arrow, page, says, tint, words

from chb.figlib import figure


@figure("t3-03-line-around-the-batch", size=(5.3, 2.9), kind="drawing",
        alt="Three times the same plant with three arrows that leave it: spent reagents, lost solvent and dirty water. In the first picture the dotted line lets only the reagents count, E is 1.2. In the second the solvent counts too, 2.6. In the third all three count, 27.6. What is not counted is drawn in grey.")
def lines(c):
    page(c, 5.3, 2.9)
    parts = (("reagents", GONE), ("solvent", GONE), ("water", GONE))
    for i, e in enumerate(("E = 1.2", "E = 2.6", "E = 27.6")):
        x0 = 0.3 + 4.4 * i
        c.rounded_rect(x0 + 0.3, 4.6, x0 + 3.8, 5.8, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
        words(c, x0 + 2.05, 6.4, "one batch")
        for k, (name, ink) in enumerate(parts):
            x = x0 + 0.75 + 1.32 * k
            on = k <= i
            arrow(c, [(x, 4.6), (x, 3.25)], "gone", colour=ink if on else "#B8BCC4")
            words(c, x, 2.85, name, colour=ink if on else "#8A9099")
        right = x0 + 1.41 + 1.32 * i
        c.rounded_rect(x0 + 0.05, 2.45, right, 6.05, 0.2, color=LINE, width=1.7, dash="dotted")
        words(c, x0 + 2.05, 1.7, e)
    says(c, 13.2, 0.4, "our round numbers; inside the line: counted")
