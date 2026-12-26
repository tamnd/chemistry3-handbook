"""B1, Chapter 12, fig:dna-shares. The shares of A, T, G and C in six kinds of DNA, from the table of 1952."""

from _b1 import DNA, page, tint
from _b1_12 import GREY, HOT, heading, say
from chb.figlib import FULL, figure

H = 3.0
ROWS = (("human", 29.3, 30.0, 20.7, 20.0), ("maize", 26.8, 27.2, 22.8, 23.2), ("wheat", 27.3, 27.1, 22.7, 22.8), ("yeast", 31.3, 32.9, 18.7, 17.1),
        ("gut bacterium", 24.7, 23.6, 26.0, 25.7), ("small virus", 24.0, 31.2, 23.3, 21.5))        # A, T, G, C in percent
PAIRS = (("A", tint(DNA, 0.15)), ("T", tint(DNA, 0.55)), ("G", tint(HOT, 0.2)), ("C", tint(HOT, 0.6)))


@figure("b1-12-shares-of-four-bases", size=(FULL, H), kind="graph",
        alt="Six groups of four bars for the shares of A, T, G and C in percent. Human, 29.3, 30.0, 20.7, 20.0. Maize, 26.8, 27.2, 22.8, 23.2. Wheat, 27.3, 27.1, 22.7, 22.8. Yeast, 31.3, 32.9, 18.7, 17.1. Gut bacterium, 24.7, 23.6, 26.0, 25.7. In these five the bars of A and T have nearly one height, and so have those of G and C. A small virus, apart at the right, has 24.0, 31.2, 23.3 and 21.5, and its bars of A and T differ.")
def f(c):
    page(c, FULL, H)
    k, low, wide = 0.145, 1.35, 0.4
    for t in (0, 10, 20, 30):
        c.segment((1.1, low + k * t), (13.2, low + k * t), color="light", width=0.5)
        c.text((0.98, low + k * t), str(t), pos="left", gap=0)
    say(c, 0.4, 7.2, "percent of all bases", "ink", "right")
    for i, (name, *shares) in enumerate(ROWS):
        x = 1.35 + 1.95 * i + (0.35 if i == 5 else 0)
        for j, v in enumerate(shares):
            u = x + wide * j + (0.06 if j > 1 else 0)
            letter, ink = PAIRS[j]
            c.polygon([(u, low), (u + wide - 0.03, low), (u + wide - 0.03, low + k * v), (u, low + k * v)], color=None, fill=ink)
            heading(c, u + wide / 2, low + k * v + 0.22, letter, DNA if j < 2 else HOT)
        say(c, x + 2 * wide, 0.95, name)
        if i == 5:
            say(c, x + 2 * wide, 0.42, "one strand", GREY)
    c.segment((11.25, 0.5), (11.25, 6.6), color=GREY, width=0.8, dash="dashed")
    say(c, 5.6, 0.42, "two strands", GREY)
    c.segment((1.1, low), (13.2, low), color="ink", width=0.9)
