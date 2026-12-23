"""S14, Chapter 4, fig:shr-summary-share. The four steps with the check, and the cases that need more than the rule of eight."""

from _s14_04 import BAD, MARK, page, words
from chb.figlib import FULL, figure, tint

STEPS = [("1. Count", "all outer electrons"), ("2. Join", "one line to each neighbour"), ("3. Fill the outside", "eight, but two for H"),
         ("4. Fill the middle", "too few? move a lone pair in"), ("Check", "count the drawing again")]
CASES = [("an odd count", "NO: one atom has seven"), ("boron in the middle", r"$\mathrm{BF_3}$: six are enough"),
         ("a large atom in the middle", r"$\mathrm{SF_6}$: six neighbours"), ("two places for the double bond", r"$\mathrm{O_3}$: one drawing is not enough")]


def card(c, x, y, w, h, head, text, colour):
    c.rounded_rect(x, y, x + w, y + h, 0.1, color=colour, width=1.0, fill=tint(colour, 0.9))
    words(c, (x + 0.1, y + 0.7 * h), head, colour=colour, size="footnotesize", pos="right")
    words(c, (x + 0.1, y + 0.29 * h), text, size="footnotesize", pos="right")


@figure("s14-04-summary-share", size=(FULL, 2.9), kind="map",
        alt="Left, five cards under each other with arrows between them: count, join, fill the outside, fill the middle, check. Right, four "
            "cards: an odd count, boron in the middle, a large atom in the middle, two places for the double bond.")
def share(c):
    page(c, FULL, 2.9)
    h, gap = 0.98, 0.3
    for i, (a, b) in enumerate(STEPS):
        y = 5.4 - i * (h + gap)
        card(c, 0.2, y, 5.7, h, a, b, MARK)
        if i:
            c.arrow((3.05, y + h + gap - 0.02), (3.05, y + h + 0.03), color=MARK, width=1.2)
    words(c, (7.3, 6.0), "Stop and think:", colour=BAD, pos="right")
    for i, (a, b) in enumerate(CASES):
        card(c, 7.3, 4.12 - i * (h + gap), 5.95, h, a, b, BAD)
    c.segment((6.6, 0.3), (6.6, 6.3), color="muted", width=0.5, dash="dashed")
