"""B3, Chapter 3, fig:pkg-mark-is-copied. The place CG with a methyl group on both strands, its two daughters after the copying, and after the enzyme."""

from _b3 import page
from _b3_01 import panel, words
from _b3_03 import pair_marks
from chb.figlib import FULL, figure


@figure("b3-03-mark-is-copied", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three states. First one double strand with CG above and GC below, each C with a red dot. Then two daughters: each has one dark old strand with a dot and one pale new strand without. Then both daughters have dots on both strands again.")
def copied(c):
    page(c, FULL, 2.3)
    for x0, x1, title in ((0.1, 3.5, "both marked"), (4.95, 8.45, "after the copying"), (9.95, 13.35, "marked again")):
        panel(c, x0, 0.1, x1, 5.7)
        words(c, (x0 + x1) / 2, 0.5, title)
    pair_marks(c, 1.8, 3.35, "CG", (0,), (1,), "tb")
    for y, old in ((4.45, "t"), (2.2, "b")):
        pair_marks(c, 6.7, y, "CG", (0,) if old == "t" else (), (1,) if old == "b" else (), old)
        pair_marks(c, 11.65, y, "CG", (0,), (1,), old)
    for x, text in ((4.22, "copying"), (9.2, "enzyme")):
        c.arrow((x - 0.62, 3.35), (x + 0.62, 3.35), color="ink", width=1.4)
        words(c, x, 3.75, text)
