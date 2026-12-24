"""O2, Chapter 13, fig:sug-chain-to-ring. The OH of carbon 5 adds to the C=O of carbon 1. Two arrows, and then the traffic of protons."""

from _o2_13 import GREY, OUT, Open, arrow, bent, charge, dots, page, say

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-13-chain-to-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings. In the first a bent chain has an OH at carbon 5 and a C=O at carbon 1. One arrow goes from the pair of this oxygen atom to carbon 1, and one from the C=O to its oxygen atom. In the second the ring is closed, with a plus at the ring oxygen atom and a minus at the other. In the third a proton has moved, and carbon 1 has an OH.")
def close(c):
    page(c, FULL, H)
    a = Open(c, 1.95, 3.0, 1.12)
    dots(c, a["O"], -20)
    bent(c, a["O"] + (0.3, -0.1), a[1] + (-0.1, 0.16), 0.22)
    bent(c, a[1] + (0.1, 0.42), a.o1 + (0.22, 0.02), -0.3)
    arrow(c, (4.05, 2.9), (4.85, 2.9))
    b = Open(c, 6.5, 3.0, 1.12, bond=True, double=False)
    charge(c, b["O"] + (-0.3, 0.2), "+")
    charge(c, b.o1 + (0.26, 0.2), "-")
    arrow(c, (8.6, 2.9), (9.4, 2.9), colour=GREY)
    say(c, 9.0, 3.25, "H$^+$", GREY)
    d = Open(c, 11.05, 3.0, 1.12, bond=True, double=False, o5="O", o1="OH")
    for x, words in ((1.95, "the chain bends"), (6.5, "a new bond closes it"), (11.05, "a ring of six")):
        say(c, x, 1.15, words)
    c.segment((5.55, 0.42), (6.05, 0.42), color=OUT, width=1.6)
    say(c, 6.2, 0.42, "new bond", OUT, "right")
    say(c, 0.2, 0.42, "OH of carbon 2, 3 and 4 left out", GREY, "right")
    say(c, 13.2, 0.42, "grey: water carries H$^+$", GREY, "left")
