"""O2, Chapter 6, fig:alp-answer-two-sides. The two enolates of (R)-2-methylcyclopentan-1-one, and the ketones that a proton makes of them."""

from _o2 import CENTRE, OUT, page
from _o2_01 import middle, say
from _o2_06 import ENOL_INK, FIVE, FIVE_FLAT, FIVE_MIRROR, FIVE_OPEN, halo

from chb.figlib import FULL, figure, molecules

H = 3.0


@figure("o2-06-answer-two-sides", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rows. Above, the enolate with C=C on the open side: the carbon atom with the methyl group still has its wedge and its H behind. A proton gives the (R) ketone, six of six. "
            "Below, the enolate with C=C at the carbon atom with the methyl group, which is flat. A proton gives the (R) ketone and the (S) ketone, three and three of six.")
def answer(c):
    page(c, FULL, H)
    b = 0.72
    for y, m, words, colour, out in ((5.6, FIVE_OPEN, "never touched", ENOL_INK, ((FIVE, 8.0, "six (R)", ENOL_INK),)),
                                     (1.95, FIVE_FLAT, "flat", CENTRE, ((FIVE, 8.0, "three (R)", ENOL_INK), (FIVE_MIRROR, 11.7, "three (S)", OUT)))):
        d = middle(c, m, 2.2, y, b)
        halo(c, d.atom(2), colour, 0.22)
        say(c, 2.2, y - 1.5, words, colour)
        molecules.reaction_arrow(c, (4.3, y), "->", 1.5)
        say(c, 5.05, y + 0.32, "a proton", "mutedtext")
        for k, x, tale, ink in out:
            d = middle(c, k, x, y, b)
            halo(c, d.atom(2), ink, 0.22)
            say(c, x, y - 1.5, tale.replace("(R)", r"(\textit{R})").replace("(S)", r"(\textit{S})"), ink)
        if len(out) == 2:
            say(c, 9.9, y, "+", "mutedtext")
