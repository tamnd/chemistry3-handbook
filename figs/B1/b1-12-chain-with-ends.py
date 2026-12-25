"""B1, Chapter 12, fig:dna-chain. Four units of a chain of DNA from the 5' end to the 3' end."""

from _b1 import DNA, page, tint
from _b1_12 import BAD, GREY, SECOND, WET, arrow, heading, pentagon, say, tile
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H, STEP, R = 3.55, 2.05, 0.46
X = 5.6


@figure("b1-12-chain-with-ends", size=(FULL, H), kind="structure",
        alt="A chain that runs down the page. Four rings of five atoms stand under each other, each with a flat strip at its right: a long one with A, a short one with C, a long one with G and a short one with T. Between each two rings a disc with P and a minus sign joins carbon 3 of the upper ring to carbon 5 of the lower one. The top is marked 5 prime end with an OH group, and the foot 3 prime end with an OH group.")
def f(c):
    page(c, FULL, H)
    c.rounded_rect(X - 1.55, 0.3, X + 0.62, 8.75, 0.15, color=None, fill=tint(SECOND, 0.9), layer=FILL)
    last = None
    for k, letter in enumerate("ACGT"):
        y = 7.35 - STEP * k
        s = pentagon((X, y), R)
        five = s["C4"] + (-0.12, 0.45)
        c.polygon([s[n] for n in ("C1", "O4", "C4", "C3", "C2")], color="ink", width=1.0, fill="white")
        c.circle(s["O4"], 0.09, color="white", width=0.5, fill="#C0392B")
        c.segment(s["C4"], five, color="ink", width=1.0)
        c.segment(s["C1"], s["C1"] + (0.45, 0), color=DNA, width=1.6)
        tile(c, s["C1"] + (0.45, 0), letter, high=0.7)
        if last is None:
            c.segment(five, five + (-0.35, 0.3), color="ink", width=1.0)
            say(c, five[0] - 0.55, five[1] + 0.45, "HO", "ink")
        else:
            p = (last + five) / 2 + (-0.42, 0)
            a, b = (last + p) / 2 + (-0.12, 0.08), (five + p) / 2 + (-0.12, -0.08)
            c.path([last, a, p, b, five], color="ink", width=1.0)
            for q in (a, b):
                c.circle(q, 0.09, color="white", width=0.5, fill="#C0392B")
            c.circle(p, 0.2, color=None, fill=WET)
            heading(c, p[0], p[1], "P", "white")
            c.text((p[0] - 0.38, p[1] + 0.12), "$-$", color=BAD)
        last = s["C3"]
        if k == 1:
            say(c, last[0] - 0.32, last[1] + 0.05, r"3$'$", GREY)
        if k == 2:
            say(c, five[0] + 0.3, five[1] + 0.1, r"5$'$", GREY)
    c.segment(last, last + (0, -0.35), color="ink", width=1.0)
    say(c, last[0], last[1] - 0.55, "OH", "ink")
    heading(c, 1.0, 8.1, r"5$'$ end", DNA, "right")
    heading(c, 1.0, 0.95, r"3$'$ end", DNA, "right")
    arrow(c, (1.55, 7.6), (1.55, 1.45), DNA, 1.4)
    say(c, 1.8, 4.5, "read this way", GREY, "right")
    u = 7.35 - STEP / 2 + 0.22
    c.segment((X - 0.65, u), (8.1, u), color="light", width=0.8, layer=FILL)
    say(c, 8.2, u, "a link: one phosphate,", GREY, "right")
    say(c, 8.2, u - 0.5, "one negative charge", GREY, "right")
    for u, words in ((7.35, "long strips: two rings"), (7.35 - 3 * STEP, "short strips: one ring")):
        say(c, 8.2, u, words, GREY, "right")
    c.circle((8.35, 3.6), 0.09, color="white", width=0.5, fill="#C0392B")
    say(c, 8.6, 3.6, "oxygen atom of the chain", GREY, "right")
    say(c, 8.2, 2.7, r"5$'$-ACGT-3$'$", DNA, "right")
