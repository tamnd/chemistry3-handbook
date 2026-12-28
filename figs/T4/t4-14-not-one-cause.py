"""T4, Chapter 14, fig:rtk-not-one-cause. The accident of Flixborough as a tree of causes, from the encyclopedia page on the inquiry."""

from _t4_14 import FULL, LINE, WRONG, chain, figure, node, page, says, words


@figure("t4-14-not-one-cause", size=(FULL, 3.3), kind="drawing",
        alt="A tree that is read from the left to the right. The post of the works engineer was empty, so nobody asked for a calculation, so a pipe was fitted that nobody had checked. To start again soon came first, so there was no test, and the same pipe failed. The control room stood inside the plant, so many people were near. All arrows end at the accident of 1 June 1974.")
def views(c):
    page(c, FULL, 3.3)
    end = node(c, 12.15, 4.15, ["the pipe", "breaks,", "1 June 1974"], 2.3, 1.7, WRONG, 0.85)
    a = node(c, 1.75, 7.2, ["the engineer's post", "is empty"], 3.1, 1.1)
    b = node(c, 5.35, 7.2, ["nobody asks for", "a calculation"], 2.9, 1.1)
    d = node(c, 1.75, 5.2, ["to start again soon", "comes first"], 3.1, 1.1)
    e = node(c, 5.35, 5.2, ["no drawing, and no", "full test"], 2.9, 1.1)
    f = node(c, 8.95, 6.2, ["an unchecked", "pipe is in use"], 2.7, 1.1)
    h = node(c, 1.75, 2.9, ["the plant is built", "close together"], 3.1, 1.1)
    k = node(c, 5.35, 2.9, ["the control room is", "inside the plant"], 2.9, 1.1)
    m = node(c, 8.95, 2.9, ["people are near", "when it happens"], 2.7, 1.1)
    for p, q in ((a, b), (d, e), (b, f), (e, f), (f, end), (h, k), (k, m), (m, end)):
        chain(c, p, q)
    c.segment((10.63, 1.5), (10.63, 7.9), color=LINE, width=1.4, dash="dotted")
    words(c, 5.35, 1.15, "true for weeks, months or years", colour="mutedtext")
    words(c, 12.05, 1.15, "true for one day", colour="mutedtext")
    says(c, 13.4, 0.4, "drawn from the account of the inquiry")
