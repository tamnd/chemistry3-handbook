"""P6, Chapter 6, fig:oph-error. Pure hydrogen at 25 K: the wrong picture and the count."""

from _p6_06 import EVEN, FULL, GREY, ODD, SMALL, STORE, h2, page, random, rect, spin_arrow, words

from chb.figlib import figure


@figure("p6-06-error-one-substance-one-molecule", size=(FULL, 3.0), kind="drawing",
        alt="Two boxes with sixteen molecules of hydrogen. Left, crossed out: all are alike and at rest. Right: four are open and at rest, "
            "twelve are filled and turn, shown by an arrow round each of them.")
def f(c):
    page(c, FULL, 3.0)
    rnd = random.Random(5)
    kinds = [False] * 4 + [True] * 12
    rnd.shuffle(kinds)
    for x0, right in ((0.3, False), (7.0, True)):
        rect(c, x0, 1.1, x0 + 6.1, 6.5, width=1.1)
        for i in range(16):
            x, y, turn = x0 + 0.8 + 1.5 * (i % 4), 1.8 + 1.33 * (i // 4), rnd.uniform(0, 180)
            ortho = right and kinds[i]
            h2(c, x, y, ortho, turn=turn, r=0.17, arrows=False)
            if ortho:
                spin_arrow(c, x, y, 0.47, turn + 60, turn + 150, color=ODD, width=1.0)
    c.segment((0.3, 1.1), (6.4, 6.5), color=ODD, width=1.3)
    words(c, 3.35, 6.95, "wrong: all are alike", color=ODD)
    words(c, 10.05, 6.95, "right: two kinds", color=STORE)
    words(c, 3.35, 0.6, "all sixteen at rest", size=SMALL, color=GREY)
    words(c, 8.4, 0.6, "4 at rest, $J=0$", size=SMALL, color=EVEN)
    words(c, 11.6, 0.6, "12 turn, $J=1$", size=SMALL, color=ODD)
    assert sum(kinds) == 12
