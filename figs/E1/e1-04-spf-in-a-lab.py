"""E1, Chapter 4, fig:sun-lab. How a sun protection factor is measured: two fields of skin, rising doses, and the next day."""

from _e1_04 import CREAM, CREAMFILL, SKIN, SKINLINE, UVB, lines, page, quad, say

from chb.figlib import FULL, MAIN, figure

BARE, FILMED = 1.0, 30.0                       # the smallest dose that reddens, in units of the bare skin
STEP = 1.25                                    # the largest step between two fields that the rule allows


@figure("e1-04-spf-in-a-lab", size=(FULL, 2.7), kind="drawing",
        alt="Two strips of skin. The upper one is bare and has six small fields, lit with 0.64 to 1.95 units of light. From the third one on, with 1 unit, the fields are red. The lower one has a "
            "film of cream, and its fields got 19 to 59 units. From the third one on, with 30 units, they are red. 30 divided by 1 is 30.")
def lab(c):
    page(c, FULL, 2.7)
    for y, name, colour, fill, first in ((4.85, "bare", SKINLINE, SKIN, BARE), (2.6, "with cream", CREAM, CREAMFILL, FILMED)):
        quad(c, 2.4, y - 0.75, 10.3, y + 0.75, fill=fill, colour=colour, width=0.9)
        say(c, 0.2, y, name, pos="right")
        for k in range(6):
            x = 3.05 + 1.3 * k
            c.circle((x, y), 0.42, color=SKINLINE, width=0.7, fill="#E58A84" if k >= 2 else "#F2D6BF" if first == 1 else "#FAE4B0", layer=MAIN)
            v = first * STEP ** (k - 2)
            c.text((x, y - 1.05), f"{v:.2f}" if first == 1 else f"{v:.0f}", size="footnotesize", color=UVB if k == 2 else "mutedtext")
    say(c, 6.35, 6.2, "each field gets a quarter more light than the one before")
    lines(c, 10.6, 5.1, ("the first red field:", "1 unit of light"), pos="right")
    lines(c, 10.6, 2.85, ("the first red field:", "30 units"), pos="right")
    say(c, 6.7, 0.5, "SPF for this person: 30 units / 1 unit = 30", "accent")
