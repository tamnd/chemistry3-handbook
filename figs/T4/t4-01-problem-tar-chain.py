"""T4, Chapter 1, problem. From coal to benzene in four boxes."""

from _t4_01 import FULL, GONE, GREY, TAR, arrow, figure, page, rect, says, tint, words

COLOURS = "real"
H = 1.9
BOX = [("coal", "#5B5F66"), ("tar", TAR), ("light oil", "#C9962C"), ("benzene", "#F6EBC8")]


@figure("t4-01-problem-tar-chain", size=(FULL, H), kind="drawing",
        alt="Four boxes in a row, joined by arrows: coal, tar, light oil, benzene. At the arrows stand 6.2 percent, 3.0 percent and 30 percent. A side arrow at the last step says: a tenth is lost. Under the first three boxes is an empty line for tonnes, and under benzene stands 1 tonne.")
def way(c):
    page(c, FULL, H)
    for k, (name, colour) in enumerate(BOX):
        x = 1.45 + 3.5 * k
        rect(c, x - 0.95, 2.1, x + 0.95, 3.5, width=1.2, fill=colour)
        words(c, x, 2.8, name, colour="white" if k < 2 else "ink")
        words(c, x, 1.55, "1 t" if k == 3 else r"\_\_\_\_\_ t")
        if k < 3:
            arrow(c, [(x + 1.05, 2.8), (x + 2.45, 2.8)], colour=GREY, width=1.6)
            words(c, x + 1.75, 3.2, (r"6.2 \%", r"3.0 \%", r"30 \%")[k])
    arrow(c, [(10.2, 2.7), (10.2, 1.5)], "gone")
    words(c, 9.4, 0.95, "a tenth of the benzene is lost", colour=GONE)
    says(c, 13.2, 0.3, "our round numbers")
