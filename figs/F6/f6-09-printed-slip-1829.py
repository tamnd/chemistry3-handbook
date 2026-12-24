"""F6, Chapter 9, fig:crd-slip. The sum on the salt formers as printed in 1829, and the sum done again."""

from _f6_09 import GREY, SLIP, figure, page, paper, say

WIDTH = 0.9 * 5.3
W = 2.54 * WIDTH
BROMINE = 78.383


@figure("f6-09-printed-slip-1829", size=(WIDTH, 1.75), aspect="auto", kind="story",
        alt="Left, an old page: 35.470 and 126.470, divided by 2, is 80.470, with the result in orange. Bromine is 78.383, and 2.6 percent are missing. Right, the sum done again: 161.940 "
            "divided by 2 is 80.970, and 3.2 percent are missing.")
def slip(c):
    page(c, WIDTH, 1.75)
    paper(c, 0.05, 0.75, 6.0, 4.4, [], source="Döbereiner, 1829")
    say(c, 3.0, 3.45, r"$\dfrac{35.470 + 126.470}{2} = $", pos="center", size="small")
    say(c, 3.0, 2.3, r"\textbf{80.470}", color=SLIP, size="normalsize")
    say(c, 9.0, 4.05, "the sum done again", color=GREY)
    say(c, 9.0, 3.25, r"$\dfrac{161.940}{2} = $", size="small")
    say(c, 9.0, 2.3, r"\textbf{80.970}", size="normalsize")
    say(c, 3.0, 0.3, f"bromine, {BROMINE}, is {100 * (1 - BROMINE / 80.470):.1f} percent lighter")
    say(c, 9.0, 0.3, f"bromine is {100 * (1 - BROMINE / 80.970):.1f} percent lighter")
    c.arrow((6.2, 2.3), (7.0, 2.3), color=GREY, width=1.2)
