"""B2, Chapter 7, fig:cit-two-colours. The two carbon atoms of one acetyl group at the end of turns 1 to 4, as shares of the places."""

import math

from _b2_07 import CARBON, FULL, LABEL, SMALL, after, figure, page, polar, say

H = 2.7
OTHER = "#1D4ED8"


def disc(c, x, y, share, ink, r=0.27):
    """An open disc whose filled part, from the top and clockwise, is the share."""
    c.circle((x, y), r, fill="white", color=CARBON, width=1.1)
    if share > 0.999:
        c.circle((x, y), r, fill=ink, color=CARBON, width=1.1)
    elif share:
        c.polygon([(x, y), *(polar(x, y, r, 90 - 360 * share * k / 24) for k in range(25))], fill=ink, color=ink, width=0.4)


@figure("b2-07-two-coloured-carbons", size=(FULL, H), kind="particles",
        alt="Two rows of four molecules, each a chain of four discs, for the end of turns 1, 2, 3 and 4. Upper row, the methyl carbon: after turn 1 one half in each of the two inner discs, after turn 2 one quarter in every disc, after turn 3 one eighth in every disc, after turn 4 one sixteenth. Lower row, the carboxyl carbon: after turn 1 one half in each of the two outer discs, and after that nothing.")
def draw(c):
    page(c, FULL, H)
    for n in range(1, 5):
        x0 = 2.5 + 2.85 * (n - 1)
        say(c, x0 + 0.96, 6.45, f"after turn {n}", color="mutedtext")
        for atom, ink, y in (("M", LABEL, 4.75), ("C", OTHER, 1.85)):
            row = after(n, atom)
            c.segment((x0, y), (x0 + 1.92, y), width=1.2)
            for k, s in enumerate(row):
                disc(c, x0 + 0.64 * k, y, s, ink)
            left = sum(row)
            say(c, x0 + 0.96, y - 0.8, "all of it" if left == 1 else "gone" if not left else f"{100 * left:g} of 100", color=ink)
    for atom, ink, y in (("methyl", LABEL, 4.75), ("carboxyl", OTHER, 1.85)):
        say(c, 0.15, y + 0.2, atom, "right", ink)
        say(c, 0.15, y - 0.2, "carbon", "right", ink)
    say(c, 6.95, 0.35, "computed: 1/2, 1/4, 1/8 and 1/16 of a disc; the outer discs are the carboxylates", color="mutedtext", size=SMALL)
    assert math.isclose(after(4)[0], 1 / 16)
