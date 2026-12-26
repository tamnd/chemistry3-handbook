"""O2, Chapter 4, fig:gri-four-plans. One target and four plans on paper."""

from _o2 import page
from _o2_04 import field, go, plus, reagent, say, sk, tag

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-04-problem-one-target-four-plans", size=(FULL, H), kind="drawing",
        alt="At the top the target 3-methylhexan-3-ol. Below four plans. A: butan-2-one and the propyl reagent. B: pentan-2-one and the methyl reagent. C: ethyl acetate and two parts of the propyl "
            "reagent. D: butan-2-one and the propyl reagent, with ethanol as the liquid.")
def plans(c):
    page(c, FULL, H)
    say(c, 3.1, 7.45, "the target", "mutedtext")
    sk(c, "3-methylhexan-3-ol", 6.73, 7.5, 0.72)
    for letter, partner, name, n, words, x, y in (("A", "butan-2-one", "propylmagnesium-bromide", "", "", 0.05, 3.3), ("B", "pentan-2-one", "methylmagnesium-bromide", "", "", 6.8, 3.3),
                                                 ("C", "ethyl-acetate", "propylmagnesium-bromide", "2", "", 0.05, 0.1),
                                                 ("D", "butan-2-one", "propylmagnesium-bromide", "", "the liquid is ethanol", 6.8, 0.1)):
        field(c, x, y, x + 6.6, y + 3.05)
        tag(c, letter, x + 0.35, y + 2.65)
        sk(c, partner, x + 1.6, y + 1.5, 0.6)
        plus(c, x + 2.95, y + 1.5)
        if n:
            c.text((x + 3.3, y + 1.5), n)
        reagent(c, name, x + 4.75, y + 1.5, 0.6)
        say(c, x + 3.3, y + 0.35, words or "then water", "ink" if words else "mutedtext")
