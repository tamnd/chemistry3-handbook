"""O2, Chapter 13, fig:sug-frames. α opens, the piece with carbon 1 turns, and the ring closes to β."""

from _o2_13 import ALPHA, BETA, GREY, Open, bent, both_ways, heading, page, panel, say, tie

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-13-mutarotation-frames", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three frames. 1, open: the α ring with OH down at carbon 1. One arrow goes from the ring bond to the ring oxygen atom, which gets a grey proton. 2, turn: the open chain. The C=O points down, a dotted copy points up, and a curved arrow goes from one to the other. 3, close: the β ring with OH up at carbon 1.")
def frames(c):
    page(c, FULL, H)
    for k, words in enumerate(("1. open", "2. turn", "3. close")):
        x = 0.05 + 4.63 * k
        panel(c, x, 0.75, x + 4.1, 6.5)
        heading(c, x + 2.05, 6.1, words)
    for x in (4.42, 9.05):
        both_ways(c, x, 3.4, 0.44)
    a = Open(c, 1.95, 3.6, 1.05, "down", bond=True, o5="O", o1="OH", double=False, tint_o=ALPHA)
    bent(c, (a["O"] + a[1]) / 2 + (0.07, 0.07), a["O"] + (0.24, 0.06), -0.28)
    say(c, a["O"][0] - 0.1, a["O"][1] + 0.85, "H$^+$", GREY)
    c.path([tuple(a["O"] + (-0.05, 0.6)), tuple(a["O"] + (0, 0.24))], color=GREY, width=0.9, arrow="->")
    b = Open(c, 6.5, 3.6, 1.05, "down")
    up = b[1] + (0, 0.82)
    tie(c, b[1], up, GREY, 0.9, "dotted")
    c.text(tuple(up), "O", color=GREY)
    bent(c, b.o1 + (0.26, 0.05), up + (0.24, -0.02), -0.42)
    d = Open(c, 11.15, 3.6, 1.05, "up", bond=True, o5="O", o1="OH", double=False, tint_o=BETA)
    say(c, d["O"][0] - 0.1, d["O"][1] + 0.85, "H$^+$", GREY)
    c.path([tuple(d["O"] + (0, 0.24)), tuple(d["O"] + (-0.05, 0.6))], color=GREY, width=0.9, arrow="->")
    say(c, 2.1, 1.2, "OH down: α", ALPHA)
    say(c, 6.73, 1.2, "about the bond to carbon 2")
    say(c, 11.36, 1.2, "OH up: β", BETA)
    say(c, 6.73, 0.35, "OH of carbon 2, 3 and 4 left out", GREY)
