"""P4, Chapter 8, fig:pas-check-assumptions. Four sentences about the pass: three are assumptions and one is a result."""

from _p4_08 import FULL, INK, card, page, tint

from chb.figlib import figure

H = 1.95
CARDS = (("A", "The molecules at the top are in", "balance with those in the valley."), ("B", "Who has gone over the top to", "the right does not come back."),
         ("C", "The mass that moves over", "the top does not matter."), ("D", "The nuclei go over the top as", "Newton's mechanics says."))


@figure("p4-08-check-assumptions", size=(FULL, H), kind="drawing",
        alt="Four cards. A: the molecules at the top are in balance with those in the valley. B: who has gone over the top to the right does not come back. C: the mass that moves over the "
            "top does not matter. D: the nuclei go over the top as Newton's mechanics says.")
def cards(c):
    page(c, FULL, H)
    for i, (name, *words) in enumerate(CARDS):
        x, y = 0.1 + 6.72 * (i % 2), 2.6 - 2.45 * (i // 2)
        card(c, x, y, x + 6.55, y + 2.2, color=INK, fill=tint(INK, 0.95))
        c.circle((x + 0.55, y + 1.1), 0.33, n=40, color=INK, fill="white", width=1.0)
        c.text((x + 0.55, y + 1.1), name, pos="center")
        for j, line in enumerate(words):
            c.text((x + 1.1, y + 1.33 - 0.46 * j), line, pos="right", gap=0)
