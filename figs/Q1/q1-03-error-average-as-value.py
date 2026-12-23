"""Q1, Chapter 3, fig:ope-error-average-as-value. Wrong: each electron carries the average energy. Right: each electron gives one level."""

from _q1_03 import E1, E2, GREY, INK, KINETIC, REAL, RIGHT, W95, WRONG, crossed, electron, page, sign, text

from chb.figlib import figure

H = 2.3
Y = lambda e: 0.95 + 2.15 * e
MEAN = (E1 + E2) / 2
assert f"{MEAN:.2f}" == "0.94"
ORDER = (2, 1, 1, 2, 1, 2)


@figure("q1-03-error-average-as-value", size=(W95, H), kind="drawing",
        alt="Two pictures of two levels with a dashed line half way between them. Left, crossed out: six electrons sit on the dashed line. Right: three electrons sit on the upper level and three on the lower one, and the dashed "
            "line between them is empty.")
def average(c):
    page(c, W95, H)
    for x0, good in ((1.35, False), (7.55, True)):
        x1 = x0 + 4.4
        for e, col, words in ((E1, REAL, "0.38"), (E2, KINETIC, "1.50")):
            c.segment((x0, Y(e)), (x1, Y(e)), color=col, width=1.6)
            text(c, x0 - 0.12, Y(e), words, col, "left", gap=0)
        c.segment((x0, Y(MEAN)), (x1, Y(MEAN)), color=GREY, width=1.1, dash="dashed")
        text(c, x0 - 0.12, Y(MEAN), "0.94", GREY, "left", gap=0)
        for i, j in enumerate(ORDER):
            electron(c, x0 + 0.45 + 0.7 * i, Y(MEAN if not good else E1 if j == 1 else E2), 0.19, INK)
        sign(c, x0 + 0.1, 5.35, good)
        text(c, x0 + 0.45, 5.35, "each gives one level" if good else "each carries the average", RIGHT if good else WRONG, "right", gap=0)
    crossed(c, 1.5, 1.2, 5.6, 4.7)
    text(c, 6.4, 0.42, "energy in eV; dashed: the average", INK)
