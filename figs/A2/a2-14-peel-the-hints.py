"""A2, Chapter 14, fig:cld-peel. Three hints for the first case, the still picture of interactive/peel-the-hints."""

from _a2 import CARBON, MASS, WRONG, page, tint
from _a2_14 import lines, words

from chb.figlib import FULL, figure

H = 2.3


@figure("a2-14-peel-the-hints", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three slips of paper, one behind the other, for the first case. First, where to look: does the ring have a comb with 8 hertz? Second, what "
            "it means: no two hydrogen atoms of the ring are neighbours. Third, how it joins: the three groups sit in 1, 3 and 5. Below each slip stands "
            "what is left to do.")
def peel_the_hints(c):
    page(c, FULL, H)
    slips = (("1. Where to look", ("Look at the ring.", "Is there a comb", "with 8 Hz?"), "left: three steps", CARBON),
             ("2. What it means", ("No. So no two", "hydrogen atoms of", "it are neighbours."), "left: two steps", MASS),
             ("3. How it joins", ("The three groups", "sit in 1, 3 and 5.", ""), "left: one step", WRONG))
    for k, (title, say, left, ink) in enumerate(slips):
        x0, y1 = 0.15 + 4.48 * k, 5.6 - 0.35 * k
        c.polygon([(x0, y1 - 3.4), (x0 + 4.2, y1 - 3.4), (x0 + 4.2, y1 - 0.5), (x0 + 3.7, y1), (x0, y1)], color=ink, width=1.2, fill=tint(ink, 0.9))
        c.path([(x0 + 3.7, y1), (x0 + 3.7, y1 - 0.5), (x0 + 4.2, y1 - 0.5)], color=ink, width=0.9)
        words(c, x0 + 0.25, y1 - 0.45, title, ink, pos="right")
        lines(c, x0 + 0.25, y1 - 1.35, [t for t in say if t], pos="right", step=0.62)
        words(c, x0 + 2.1, 0.55, left, ink)
