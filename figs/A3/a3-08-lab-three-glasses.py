"""A3, Chapter 8, fig:ppr-lab-cups. Three cups with labels, strips over pencils and lids, on a tray."""

from _a3_08 import BROWN, GREY, SECOND, WRONG, cup, lines, oval, page, strip, tint, words

from chb.figlib import FULL, figure

H = 3.4


@figure("a3-08-lab-three-glasses", size=(FULL, H), kind="apparatus",
        alt="Three clear cups on a tray, with the labels plain, salt and sugar, and below that: LAB, do not drink. Two strips hang in each cup from a pencil. Their"
            " ends are in 1 cm of water, and the brown spots stand above it. A piece of card lies on top.")
def cups(c):
    page(c, FULL, H)
    c.polygon([(0.3, 0.75), (13.1, 0.75), (13.3, 1.0), (0.1, 1.0)], fill=tint(GREY, 0.75), color=GREY, width=1.0)
    words(c, 6.7, 0.4, "a tray, far from each lamp, plug and cable", "mutedtext")
    for k, t in enumerate(("plain", "salt", "sugar")):
        x = 2.35 + 4.35 * k
        cup(c, x, 1.02, 3.1, 6.3, 0.7, lid=True, wider=0.18)
        c.segment((x - 1.85, 7.42), (x + 1.85, 7.42), color="#A0522D", width=3.0)
        for s in (-0.75, 0.75):
            at = strip(c, x + s, 2.6, 1.05, 0.07, wet=-13.0, low=-20, high=68)
            oval(c, x + s, at(0), 0.1, 0.1, BROWN, 0.1)
        c.rounded_rect(x - 1.35, 4.15, x + 1.35, 5.55, 0.1, color="ink", width=0.9, fill="white")
        words(c, x, 5.2, t)
        lines(c, x, 4.8, ("LAB,", "do not drink"), WRONG, step=0.4)
    words(c, 0.3, 8.25, "card", SECOND, "right")
    words(c, 2.35, 8.25, "pencil", "#A0522D")
