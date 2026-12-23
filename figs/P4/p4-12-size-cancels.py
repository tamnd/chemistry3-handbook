"""P4, Chapter 12, fig:cro-size. Two small partners and two large ones: half the speed, twice the target."""

from _p4_12 import FULL, FORWARD, UNDER, card, lines, page, partner

from chb.figlib import figure


@figure("p4-12-size-cancels", size=(FULL, 2.35), kind="drawing",
        alt="Two rows. Above, a small A and a small B with long arrows for their speed and a small target. Below, an A and a B of twice the size with "
            "arrows half as long and a target twice as wide. On the right of both rows the same words stand: the same limit.")
def size(c):
    page(c, FULL, 2.35)
    for x, words in ((2.6, "how fast they walk"), (7.4, "how wide the target is"), (11.7, "the product")):
        c.text((x, 5.6), words, color="muted")
    for y, r, step, speed, width in ((4.15, 0.24, 1.7, "1", "1"), (1.55, 0.48, 0.85, r"\tfrac{1}{2}", "2")):
        card(c, 0.1, y - 1.2, 13.3, y + 1.05)
        for x, who in ((0.85, "A"), (0.85, "B")):
            at = y + (0.48 if who == "A" else -0.55)
            partner(c, x, at, who, r)
            c.arrow((x + r + 0.08, at), (x + r + 0.08 + step, at), color=FORWARD, width=2.2)
        c.label((4.3, y), speed, pos="center", size="large")
        partner(c, 6.6, y, "A", r)
        c.circle((6.6, y), 2 * r, color="muted", width=0.9, dash="dashed", layer=UNDER)
        partner(c, 6.6 + 2 * r, y, "B", r)
        c.label((9.1, y), width, pos="center", size="large")
        c.label((5.15, y), r"\times", pos="center")
        c.label((9.75, y), "=", pos="center")
        c.label((10.55, y), "1", pos="center", size="large")
        lines(c, 11.1, y + 0.2, "the same", "limit", pos="right")
    assert 1 * 1 == 0.5 * 2
