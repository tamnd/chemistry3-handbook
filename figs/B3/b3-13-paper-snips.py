"""B3, Chapter 13, fig:sqc-heap-lab. Two of the six paper strips of the lab with text 1 and their cuts, and two snips that share seven letters."""

from _b3 import note
from _b3_01 import lines, scissors, words
from _b3_12 import page
from chb.figlib import FULL, figure

TEXT = "ATACCGATTCGCCTAATGCGTGTAGAACTCACAGTTGACGGAGCATCT"
ONE, TWO = (3, 6, 1, 4, 2), (3, 5, 2, 6)       # the throws; a snip has 5 letters more
OFF, S, GAP = 4, 0.25, 0.14


def cuts(first, throws):
    out = [first]
    for t in throws:
        out.append(out[-1] + 5 + t)
    return [*out, len(TEXT)]


def snip(c, x, y, a, b, marked=()):
    c.polygon([(x, y - 0.4), (x + (b - a) * S, y - 0.4), (x + (b - a) * S, y + 0.4), (x, y + 0.4)], fill="#FFFEF7", color="#64748B", width=0.8)
    for p in range(a, b):
        u = x + (p - a) * S
        if p in marked:
            c.polygon([(u, y - 0.14), (u + S, y - 0.14), (u + S, y + 0.36), (u, y + 0.36)], fill="#FDE68A", color=None)
        words(c, u + S / 2, y + 0.1, TEXT[p])
    c.segment((x + 0.04, y - 0.22), (x + (b - a) * S - 0.04, y - 0.22), color="#2563EB", width=0.8)


@figure("b3-13-paper-snips", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two paper strips with the same 48 letters and a thin blue line below the letters. The first one is cut into snips of 8, 11, 6, 9, 7 and 7 letters. The second one lacks its first four letters and is cut into 8, 10, 7, 11 and 8. Below, a snip of the first strip and one of the second lie over each other, and the seven letters that they share are marked in yellow.")
def paper_snips(c):
    page(c, FULL, 2.7)
    for name, y, first, throws in (("1", 5.9, 0, ONE), ("2", 4.4, OFF, TWO)):
        row = cuts(first, throws)
        words(c, 0.2, y, name, colour="mutedtext")
        for k, (a, b) in enumerate(zip(row, row[1:], strict=False)):
            snip(c, 0.55 + a * S + GAP * k, y, a, b)
            words(c, 0.55 + (a + b) / 2 * S + GAP * k, y - 0.64, str(b - a), colour="mutedtext")
    scissors(c, 0.55 + 8 * S + GAP / 2, 6.4, 0.45, -90)
    a, b = cuts(0, ONE)[1:3]
    u, v = cuts(OFF, TWO)[1:3]
    both = range(max(a, u), min(b, v))
    if len(both) != 7:
        raise ValueError("the two snips do not share seven letters")
    x = 4.2
    snip(c, x, 2.4, a, b, both)
    snip(c, x + (u - a) * S, 1.45, u, v, both)
    lines(c, 8.7, 2.1, ["The snips share seven letters.", "So they go together."], "right")
    note(c, 13.4, 0.35)
