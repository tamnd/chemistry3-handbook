"""O2, Chapter 11, fig:dzn-sanger. A coloured mark on the first link of a chain: a story in boxes, without the reagent."""

from _o2 import page
from _o2_11 import CENTRE, GREY, YELLOW, arrow, at_angle, group, line, say, tint

from chb.figlib import FULL, figure

H = 2.75
LINKS = (("1", "#CFE8E6"), ("2", "#E5E7EB"), ("3", "#F6DDC4"), ("4", "#E5E7EB"), ("5", "#D9D3EC"))


def bead(c, x, y, k):
    c.circle((x, y), 0.32, color="ink", width=0.8, fill=LINKS[k][1])
    say(c, x, y, LINKS[k][0])


def mark(c, x, y):
    """The yellow ring that is bound to the first link."""
    c.polygon([(x, y) + 0.3 * at_angle(30 + 60 * k) for k in range(6)], color="ink", width=0.8, fill=YELLOW)


@figure("o2-11-sanger-in-one-line", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four rows. First a chain of five links with a free NH2 group at link 1. Then the same chain with a yellow ring bound to link 1. Then five separate links, and link 1 still has its yellow ring. At the end link 1 with the ring stands in a frame: this one was first.")
def story(c):
    page(c, FULL, H)
    for n, words in enumerate(("the chain has one free NH$_2$ end", "a ring that takes binds to this end", "all the links are opened", "which link has the mark?")):
        y = 6.35 - 1.75 * n
        say(c, 8.0, y, words, pos="right")
        if n:
            arrow(c, (4.6, y + 1.25), (4.6, y + 0.52), colour=GREY)
        gap = 1.0 if n < 2 else 1.3
        x0 = 2.6 if n < 2 else 2.0
        if n == 3:
            c.rounded_rect(1.9, y - 0.5, 4.0, y + 0.5, 0.12, color=CENTRE, width=1.6, fill=tint(CENTRE, 0.9))
            line(c, (2.4, y), (3.4, y))
            mark(c, 2.4, y)
            bead(c, 3.4, y, 0)
            say(c, 4.25, y, "link 1 was first", CENTRE, pos="right")
            continue
        if n < 2:
            line(c, (x0, y), (x0 + 4 * gap, y), width=1.2)
        for k in range(5):
            bead(c, x0 + gap * k, y, k)
        if n == 0:
            line(c, (x0 - 0.65, y), (x0 - 0.32, y))
            group(c, (x0 - 0.8, y), "NH2", "left")
        else:
            line(c, (x0 - 0.7, y), (x0 - 0.32, y))
            mark(c, x0 - 1.0, y)
