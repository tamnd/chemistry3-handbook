"""O2, Chapter 8, fig:mic-cut. The two cuts of a 1,5-dicarbonyl, and the givers that they lead to."""

from _o2_08 import FULL, RIGHT, backward, chain, cutline, figure, five, general, hook, page, panel, say

H = 3.0
GREY = "#6B7280"


@figure("o2-08-cut-in-the-middle", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left a molecule with the numbers 1 to 5 from one C=O to another, and two dashed lines: cut a through the bond between 3 and 4, cut b through the bond between 2 and 3. Right of an open double arrow, two rows. Row a: pentane-2,4-dione in orange, giver with the acid number 9, and but-3-en-2-one in blue; a green hook. "
            "Row b: acetone in orange, giver with the acid number 19.3, and an enone in blue with the letter R.")
def cut(c):
    page(c, FULL, H)
    at = five(c, "dione", 2.75, 4.0, 0.88, shade=False, thick=False)
    cutline(c, at, 3, 4, 0.5)
    cutline(c, at, 2, 3, 0.5, GREY)
    say(c, (at(3)[0] + at(4)[0]) / 2 - 0.38, at(3)[1] + 0.52, r"\textbf{a}", "#BE123C")
    say(c, (at(3)[0] + at(2)[0]) / 2 + 0.45, at(3)[1] + 0.52, r"\textbf{b}", GREY)
    for y, name in ((5.7, "a"), (1.85, "b")):
        panel(c, 6.4, y - 1.8, 13.41, y + 1.85)
        backward(c, (5.45, y - 0.0), 0.75)
        say(c, 6.72, y + 1.5, r"\textbf{" + name + "}", "#BE123C" if name == "a" else GREY)
        say(c, 10.05, y + 0.1, "+")
    chain(c, "C C(=O) C C(=O) C", 8.3, 5.75, 0.68, "giver")
    chain(c, "C = C C(=O) C", 11.75, 5.75, 0.72, "taker")
    say(c, 8.3, 4.25, "giver, number about 9")
    say(c, 11.75, 4.25, "taker")
    hook(c, 12.95, 7.15, 0.2, RIGHT)
    chain(c, "C C(=O) C", 8.3, 1.9, 0.72, "giver")
    say(c, 8.3, 0.4, "giver, number 19.3")
    chain(c, "C = C(R) C(=O) R", 11.75, 1.9, 0.68, "taker")
    say(c, 11.75, 0.4, "taker")
