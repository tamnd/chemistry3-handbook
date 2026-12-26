"""B3, Chapter 7, fig:rnp-opening. The copy of the gene of insulin and what is read of it, as strips of paper to one scale: 1431 and 465 letters."""

from _b3 import page
from _b3_01 import scissors, words
from _b3_07 import BRANCH, INKS, INTRON, strip
from chb.figlib import FULL, figure


@figure("b3-07-opening-scissors-and-letter", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A long strip of paper of 143.1 centimetres in five pieces, with scissors at the four borders. Below it a strip of 46.5 centimetres, made of three coloured pieces that touch. The two pieces that fell out lie at the bottom.")
def opening(c):
    page(c, FULL, 2.75)
    x, w = 0.3, 12.8
    p = strip(c, x, 5.2, w, 0.7, text=False)
    words(c, x, 6.5, "the copy: 1431 letters, 143.1 cm of paper", "right")
    for name in ("intron 1", "intron 2"):
        for u in p[name]:
            scissors(c, u, 4.85, 0.42, 90, BRANCH)
    q = strip(c, x, 2.9, w, 0.7, scale=w / 1431, text=False, drop=("intron 1", "intron 2"))
    end = q["exon 3"][1]
    words(c, end + 0.25, 3.12, "what is read:", "right")
    words(c, end + 0.25, 2.68, "465 letters, 46.5 cm", "right")
    u = strip(c, 0.9, 0.95, w, 0.7, scale=w / 1431, text=False, drop=("exon 1", "exon 2", "exon 3", "intron 2"))["intron 1"][1]
    v = strip(c, u + 0.35, 0.75, w, 0.7, scale=w / 1431, text=False, drop=("exon 1", "exon 2", "exon 3", "intron 1"))["intron 2"][1]
    words(c, v + 0.25, 1.0, "what is thrown away:", "right")
    words(c, v + 0.25, 0.56, "966 letters", "right")
    for name, ink in INKS.items():
        a, b = p[name]
        if b - a > 1:
            words(c, (a + b) / 2, 5.2, name, colour=ink)
    for name in ("intron 1", "intron 2"):
        a, b = p[name]
        words(c, (a + b) / 2, 5.2, name, colour=INTRON)
