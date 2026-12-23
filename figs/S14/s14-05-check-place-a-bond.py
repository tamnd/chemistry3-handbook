"""S14, Chapter 5, fig:une-check-place-a-bond. Three points on the ruler without their names."""

from _s14_05 import MARK, lean, page, ruler, words
from chb.figlib import WIDE, figure

THREE = sorted(abs(lean(a, b)) for a, b in (("C", "O"), ("K", "Cl"), ("P", "H")))
assert THREE == [0.01, 0.89, 2.34]


@figure("s14-05-check-place-a-bond", size=(WIDE, 1.35), kind="drawing",
        alt="A ruler for the difference from 0 to 3.5. Three points stand over it: A close to 0, B at about 0.9 and C at about 2.3.")
def three(c):
    page(c, WIDE, 1.35)
    at = ruler(c, 0.6, 10.3, 1.2, high=0.5)
    words(c, (5.4, 0.35), "difference of the electronegativities", size="footnotesize")
    for d, t in zip(THREE, "ABC", strict=True):
        c.segment((at(d), 1.7), (at(d), 2.4), color=MARK, width=0.8)
        c.circle((at(d), 2.4), 0.13, fill=MARK, color="white", width=0.6)
        words(c, (at(d), 2.85), t)
