"""O3, Chapter 3: opening two forks."""

from _o3_03_draw import FULL, page, BEHIND, EMPTY_INK, fork, words, figure


@figure("o3-03-opening-two-forks", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two pairs of forks from the end, each fork with three teeth. On the left the grey teeth of the back fork stand "
            "in the gaps of the brown front fork. On the right the back fork is turned by 60 degrees and nearly hides behind "
            "the front one.")
def opening_two_forks(c):
    page(c, FULL, 2.3)
    for x, turn, name in ((3.5, 60, "in the gaps"), (10.1, 9, "behind the teeth")):
        fork(c, x, 3.2, turn, BEHIND, reach=2.05, layer=1)
        fork(c, x, 3.2, 0, EMPTY_INK, reach=2.05, layer=3)
        words(c, x, 0.4, name)
    c.arrow((5.9, 3.0), (7.6, 3.0), color="ink", width=1.0)
    words(c, 6.75, 3.35, "turn by 60°")
