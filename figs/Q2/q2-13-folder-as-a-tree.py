"""Q2, Chapter 13, fig:aga-tree. The folder of the small study as a tree, white for a person and grey for a program."""
from _q2_13 import FORCE, FULL, GREY, INK, card, figure, lines, page, tint, tt

FILES = (("first-page.txt", "question, answer, command", 0, 0), ("input.txt", "push 400 K, step 10 fs, seeds 1 2 3", 0, 0), ("versions.txt", "go1.27.5, program of this day", 0, 1), ("raw/", "", 0, 2),
         ("seed-1.txt", "eleven lines of numbers", 1, 1), ("seed-2.txt", "eleven lines of numbers", 1, 1), ("seed-3.txt", "eleven lines of numbers", 1, 1), ("table.txt", "208.2, 208.8, 202.8, mean 206.6 K", 0, 1), ("sums.txt", "seven names, seven sums", 0, 1))


@figure("q2-13-folder-as-a-tree", size=(FULL, 3.1), kind="drawing",
        alt="A tree of files. At the top the folder argon-207. Under it first-page.txt and input.txt on white, versions.txt on grey, the folder raw with the three grey files seed-1.txt, seed-2.txt and seed-3.txt, then table.txt and sums.txt on grey. Beside each file stands what it holds.")
def chart(c):
    page(c, FULL, 3.1)
    card(c, 0.3, 7.0, 3.3, 7.6, color=FORCE, fill=tint(FORCE, 0.85))
    lines(c, 1.8, 7.3, tt("argon-207/"))
    low = {0: 7.0, 1: 0.0}
    for k, (name, words, depth, kind) in enumerate(FILES):
        y, x = 6.45 - 0.75 * k, 1.5 + 1.3 * depth
        c.path([(x - 0.7, low[depth]), (x - 0.7, y), (x, y)], color="muted", width=0.9)
        card(c, x, y - 0.29, x + 3.0, y + 0.29, color=FORCE if kind == 2 else INK, fill=(("white"), GREY, tint(FORCE, 0.85))[kind], r=0.08)
        lines(c, x + 1.5, y, tt(name), size="footnotesize")
        if words:
            lines(c, 6.4, y, words, pos="right")
        low[depth] = y if depth else low[0]
        if kind == 2:
            low[1] = y - 0.29
    card(c, 8.2, 7.0, 8.7, 7.4, color=INK, fill="white", r=0.06)
    lines(c, 8.85, 7.2, "by a person", pos="right", size="footnotesize")
    card(c, 10.8, 7.0, 11.3, 7.4, color=INK, fill=GREY, r=0.06)
    lines(c, 11.45, 7.2, "by a program", pos="right", size="footnotesize")
