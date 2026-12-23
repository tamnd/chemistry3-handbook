"""E1, Chapter 5, fig:tea-early-late. Portions of drip coffee and what people tasted in them (Batali and co-authors 2020). No numbers: only the order."""

from _e1_05 import AMBER, COFFEE, MILD, TEAL, lines, mug, page, say, tint

from chb.figlib import FULL, figure


@figure("e1-05-early-and-late", size=(FULL, 1.95), kind="drawing",
        alt="Six small cups in a row, from dark at the left to pale at the right. Over the first ones stands: more sour and also more bitter. Over the last ones stands: "
            "sweeter and more like flowers. An arrow below goes from early to late.")
def portions(c):
    page(c, FULL, 1.95)
    for k in range(6):
        mug(c, 1.35 + 2.1 * k, 1.35, 1.25, 1.05, 0.75, tint(COFFEE if k < 1 else MILD, (0, 0.05, 0.3, 0.52, 0.7, 0.83)[k]))
    c.arrow((0.8, 0.95), (12.8, 0.95), width=1.1)
    say(c, 0.8, 0.45, "caught early", pos="right")
    say(c, 12.8, 0.45, "caught late", pos="left")
    lines(c, 0.8, 4.4, ("more sour, and also more bitter:", "there is much of everything"), pos="right", colour=AMBER)
    lines(c, 12.8, 4.4, ("sweeter, more like flowers:", "there is little of everything"), pos="left", colour=TEAL)
    c.path([(0.8, 3.35), (0.8, 3.5), (5.9, 3.5), (5.9, 3.35)], color=AMBER, width=0.9)
    c.path([(7.2, 3.35), (7.2, 3.5), (12.8, 3.5), (12.8, 3.35)], color=TEAL, width=0.9)
