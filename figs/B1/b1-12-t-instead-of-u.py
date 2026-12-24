"""B1, Chapter 12, fig:dna-t-instead. Cytosine loses its NH2 group and becomes uracil, and thymine carries a CH3 group."""

from _b1 import DNA, RNA, page, tint
from _b1_12 import GREY, HOT, arrow, base, frame, heading, say
from chb.figlib import FULL, figure

H, S = 2.4, 0.56
PLACES = ((3.6, "C", "cytosine, C", {"N4": HOT}, DNA), (8.35, "U", "uracil, U", {"O4": HOT}, RNA), (13.0, "T", "thymine, T", {"C7": HOT}, DNA))


@figure("b1-12-t-instead-of-u", size=(FULL, H), kind="structure",
        alt="Three rings side by side. Left, cytosine with an NH2 group in orange at the top. An arrow with the words water, slowly leads to uracil, which has an oxygen atom in orange at this place. Right, after a dashed line, thymine: it is uracil with one more group, CH3, in orange.")
def f(c):
    page(c, FULL, H)
    for x, letter, words, hot, ink in PLACES:
        base(c, letter, frame((x, 3.2), S), fill=tint(ink, 0.84), colours=hot, sugar=True)
        heading(c, x - 1.95, 1.0, words, ink)
    arrow(c, (4.0, 3.1), (5.1, 3.1))
    say(c, 4.55, 3.5, "water,", GREY)
    say(c, 4.55, 2.7, "slowly", GREY)
    c.segment((8.9, 0.6), (8.9, 5.6), color=GREY, width=0.8, dash="dashed")
    say(c, 1.65, 0.45, "right letter", GREY)
    say(c, 6.4, 0.45, "damage", HOT)
    say(c, 11.05, 0.45, "with the stamp", GREY)
