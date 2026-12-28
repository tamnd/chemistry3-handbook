"""P5, Chapter 14, fig:unk-order. Six questions, one below the other, and the names at the end."""

from _p5_14 import BLUE, FULL, GREY, RED, RIGHT, box, figure, link, page, say

H = 3.55


@figure("p5-14-order-of-questions", size=(FULL, H), kind="map",
        alt="Six boxes in a column with arrows down. Is it a good spectrum, which jobs, teeth and how far apart, a needle, what is missing, and at the end the names. Beside each box stands what it tells you. From the first box an arrow goes to the words measure again.")
def draw(c):
    page(c, FULL, H)
    steps = (("1  Is it a good spectrum?", "flat floor, thin noise, bottom above zero", GREY), ("2  Which jobs?", "turning, shaking, or an electron that leaves", BLUE),
             ("3  Teeth? How far apart?", "the distance is a size: no name yet", BLUE), ("4  Is there a needle?", "no needle: two atoms, or a straight stretch", BLUE),
             ("5  What is not there?", "a strong band that is missing strikes a name out", BLUE), ("6  Now the names", "a list, then two witnesses for one of them", RIGHT))
    last = None
    for k, (words, tells, colour) in enumerate(steps):
        b = box(c, 3.0, 8.3 - 1.5 * k, 5.4, 0.85, words, colour, strong=k in (0, 5))
        say(c, 6.2, 8.3 - 1.5 * k, tells, color="mutedtext")
        if last:
            link(c, last, b)
        last = b
    say(c, 6.2, 7.72, "if not: measure again, and give no name", color=RED)
