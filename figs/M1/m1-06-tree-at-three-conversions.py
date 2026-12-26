"""M1, Chapter 6, fig:gel-tree-at-three-conversions. One tree, three conversions."""

from _m1_06 import DEEP, numbers, page, tree, words

from chb.figlib import FULL, figure


@figure("m1-06-tree-at-three-conversions", size=(FULL, 2.3), kind="particles",
        alt="The same round tree of 94 units three times. At p = 0.4 six dots around the middle are filled. At 0.5 nine dots are filled. At 0.6 thirty-six dots are filled, and eleven of them are at the edge.")
def tree_at_three_conversions(c):
    page(c, FULL, 2.3)
    num = numbers()
    for k, (p, count, edge) in enumerate([(0.4, 6, 0), (0.5, 9, 0), (0.6, 36, 11)]):
        x = 2.35 + 4.38 * k
        got = tree(c, x, 3.4, num, p, 0.41)
        assert (len(got), sum(g == DEEP for g, _ in got)) == (count, edge)
        c.label((x, 0.75), rf"p = {p}", pos="center")
        words(c, x, 0.28, f"{count} units together")
