"""O2, Chapter 4, fig:gri-check-halves. Three alcohols to cut."""

from _o2 import page
from _o2_04 import say, sk, tag

from chb.figlib import FULL, figure

H = 1.15


@figure("o2-04-check-which-halves", size=(FULL, H), kind="drawing",
        alt="Three skeletons. A is butan-2-ol: OH on the second carbon atom of a chain of four. B is 2-methylpropan-2-ol: OH on a carbon atom with three methyl groups. C is hexan-1-ol: OH at the end of a chain of six.")
def check(c):
    page(c, FULL, H)
    for x, name, letter in ((2.0, "butan-2-ol", "A"), (6.2, "2-methylpropan-2-ol", "B"), (10.8, "hexan-1-ol", "C")):
        d = sk(c, name, x, 1.7, 0.72)
        tag(c, letter, min(p[0] for p in d.at) - 0.55, 2.35)
        say(c, x, 0.35, name, "mutedtext")
