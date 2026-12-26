"""F6, Chapter 3, fig:scp-error. What is often told of page 354, and what stands on it."""

from _f6_03 import FULL, SLIP, SOURCE, W, canvas, card, figure, say

TOLD = (["He said what an element is."], ["He gave the list of the elements."], ["With him modern chemistry began."])
STANDS = (["He repeats what others mean by the word."], ["There is no list, not even one example."], ["He asks if there is any such body at all."])


@figure("f6-03-error-first-modern-chemist", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Two columns. Often told: he said what an element is; he gave the list of the elements; with him modern chemistry began. On the page: he repeats what others mean by the word; there is no list, not even one example; he asks if there is any such body at all.")
def two(c):
    canvas(c, FULL, 1.85)
    m = 6.3
    for x0, x1, title, lines, colour in ((0.1, m - 0.1, "often told", TOLD, SLIP), (m + 0.1, W - 0.1, "on page 354", STANDS, SOURCE)):
        say(c, x0 + 0.1, 4.35, r"\textbf{" + title + "}", pos="right", color=colour)
        for k, words in enumerate(lines):
            y = 3.45 - 1.3 * k
            card(c, x0, y - 0.55, x1, y + 0.55, colour, 0.92)
            say(c, x0 + 0.25, y, words, pos="right")
