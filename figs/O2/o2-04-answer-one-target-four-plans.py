"""O2, Chapter 4, fig:gri-answer-plans. What comes out of the four plans."""

from _o2 import cross, hook, page
from _o2_04 import field, new, say, sk, tag

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-04-answer-one-target-four-plans", size=(FULL, H), kind="drawing",
        alt="Four products. A gives the target 3-methylhexan-3-ol, with the bond to the propyl group thick, and has a hook. B gives 2-methylpentan-2-ol, C gives 4-methylheptan-4-ol, and D gives "
            "propane. These three have a cross.")
def answer(c):
    page(c, FULL, H)
    for letter, name, bonds, words, x, y in (("A", "3-methylhexan-3-ol", ((3, 4),), "3-methylhexan-3-ol", 0.05, 3.35), ("B", "2-methylpentan-2-ol", (), "2-methylpentan-2-ol", 6.8, 3.35),
                                             ("C", "4-methylheptan-4-ol", (), "4-methylheptan-4-ol", 0.05, 0.05), ("D", "propane", (), "propane, and nothing else new", 6.8, 0.05)):
        field(c, x, y, x + 6.6, y + 3.15)
        tag(c, letter, x + 0.35, y + 2.75)
        d = sk(c, name, x + 3.3, y + 1.75, 0.72)
        for m, n in bonds:
            new(c, d, m, n)
        (hook if letter == "A" else cross)(c, x + 6.15, y + 2.7)
        say(c, x + 3.3, y + 0.35, words, "mutedtext")
