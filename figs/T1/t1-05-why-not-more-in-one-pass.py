"""T1, Chapter 5, Section 2. What a balance is told, what it gives, and where the reasons are."""

from _t1 import MASS, page
from _t1_05 import NH3
from _t1_ideas import box, link

from chb.figlib import FULL, figure

H = 2.1


@figure("t1-05-why-not-more-in-one-pass", size=(FULL, H), kind="drawing",
        alt="A box in the middle: this chapter, the balance of the loop. A number goes into it from the left: 20 percent in each pass, given to us. Results come out on the right: ammonia, purge and recycle. Above the number stand its reasons, in Volume P2, Chapter 5: why a reaction stops on its way. Below the results stands Volume T4: how the real plant is built.")
def way(c):
    page(c, FULL, H)
    why = box(c, 2.4, 4.45, 4.2, 1.2, ["Volume P2, Chapter 5:", "why the reaction stops"], MASS)
    given = box(c, 2.4, 1.7, 3.6, 1.2, ["20 percent in one pass", "a number that we are told"], "#D9480F")
    here = box(c, 7.1, 1.7, 2.9, 1.2, ["this chapter:", "the balance"], strong=True)
    out = box(c, 11.4, 1.7, 3.2, 1.2, ["ammonia, purge,", "recycle"], NH3)
    real = box(c, 11.4, 4.45, 3.9, 1.2, ["Volume T4:", "how it is really built"], MASS)
    link(c, why, given, "the reason", side=1)
    link(c, given, here)
    link(c, here, out)
    link(c, out, real, "the pipes", side=1)
