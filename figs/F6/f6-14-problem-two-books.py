"""F6, Chapter 14, fig:wim-two-books. Two invented schoolbooks: one square for each person with a name in the book."""

from _f6_14 import FULL, GREY, SOFT, SOURCE, WOMAN, bold, figure, page, rect, say

BOOKS = (("book A", 40, 1, 2), ("book B, 40 years later", 60, 6, 5))


@figure("f6-14-problem-two-books", size=(FULL, 1.8), aspect="auto", kind="graph",
        alt="Two groups of squares. Book A has 40 people, 1 of them a woman, and 2 worked outside Europe and North America. Book B, 40 years later, has 60 people, 6 women, and 5 worked outside Europe and North America.")
def books(c):
    page(c, FULL, 1.8)
    s = 0.42
    for (name, n, women, far), x0 in zip(BOOKS, (0.4, 6.4), strict=True):
        say(c, x0, 4.2, bold(name), pos="right")
        for k in range(n):
            x, y = x0 + s * (k // 4), 3.45 - s * (k % 4)
            w = k < women
            rect(c, x, y, x + s - 0.08, y + s - 0.08, WOMAN if w else GREY, WOMAN if w else SOFT, 0.6)
            if k >= n - far:
                c.circle((x + (s - 0.08) / 2, y + (s - 0.08) / 2), 0.09, color=SOURCE, fill=SOURCE, width=0.5)
        say(c, x0, 1.65, f"{n} people with a name", pos="right")
        rect(c, x0, 1.0, x0 + 0.3, 1.3, WOMAN, WOMAN, 0.6)
        say(c, x0 + 0.45, 1.15, f"{women} " + ("woman" if women == 1 else "women"), pos="right")
        c.circle((x0 + 0.15, 0.62), 0.09, color=SOURCE, fill=SOURCE, width=0.5)
        say(c, x0 + 0.45, 0.62, f"{far} worked elsewhere", pos="right")
