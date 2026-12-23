"""S15, Chapter 4, fig:kar-who-is-right. The two cards, and two empty places for the facts that choose between them."""

from _s15 import GREY, MARK, link, page
from _s15_04 import card, words

from chb.figlib import FULL, figure


@figure("s15-04-who-is-right", size=(0.95 * FULL, 2.1), kind="drawing",
        alt="On the left two small cards, HO with O = 8 and H2O with O = 16. In the middle two dashed empty places: a fact about hydrogen, and a fact about steam. An arrow leads from them to a box on the right: one card is left.")
def places(c):
    page(c, 0.95 * FULL, 2.1)
    for y, f, o in ((3.9, r"\mathrm{HO}", 8), (1.5, r"\mathrm{H_2O}", 16)):
        card(c, 1.6, y, 2.6, 1.7, colour=GREY)
        c.label((1.6, y + 0.3), f, pos="center", size="large")
        c.text((1.6, y - 0.4), f"O = {o}")
    for y, t in ((3.9, "a fact about hydrogen"), (1.5, "a fact about steam")):
        card(c, 6.1, y, 4.4, 1.7, open_=True)
        words(c, 6.1, y + 0.45, t, color=MARK)
        c.segment((4.4, y - 0.4), (7.8, y - 0.4), color="muted", width=0.7, dash="dotted")
        link(c, (6.1, y, 4.4, 1.7), (11.1, 2.7, 2.4, 1.7))
    card(c, 11.1, 2.7, 2.4, 1.7)
    words(c, 11.1, 2.9, ["one card", "is left"])
