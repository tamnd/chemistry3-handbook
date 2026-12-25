"""F6, Chapter 8, fig:smo-couper-page. Nine lines from page 106 of Couper's paper of August 1858, typed again."""

from _f6_08 import WIDE, canvas, figure, page

LINES = ("Were he to begin by saying that he had discovered", r"a \emph{certain word which would serve as a type, and from}", r"\emph{which by substitution and double decomposition all}",
         r"\emph{the others are to be derived,} [\,.\,.\,.]", "he would state certainly an empirical truth.", "At the same time, however, his method would,", "judged by the light of common sense,", "be an absurdity.")
WORDS = " ".join(LINES).replace(r"\emph{", "").replace("}", "").replace(r"[\,.\,.\,.]", "").split()
assert len(WORDS) <= 60


@figure("f6-08-couper-on-types", size=(WIDE, 2.15), aspect="auto", kind="drawing",
        alt="A typed page: Were he to begin by saying that he had discovered a certain word which would serve as a type, and from which by substitution and double decomposition all the others are to be derived, and here words are left out, "
            "he would state certainly an empirical truth. At the same time, however, his method would, judged by the light of common sense, be an absurdity. At the foot: A. S. Couper, August 1858, page 106.")
def old(c):
    canvas(c, WIDE, 2.15)
    page(c, 0.9, 0.08, 9.9, 5.38, LINES, "A. S. Couper, August 1858, page 106", lead=0.53)
