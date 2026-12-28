"""B3, Chapter 4, fig:rpl-summary. The chapter on one page: half and half, two ions at the bond, two lanes at the fork, three tests."""

from _b3 import GREY, PHOSPHORUS, page, tint
from _b3_01 import lines, panel, words
from _b3_04 import HOLD, NEW, OLD, bond, fork, ion, twist
from chb.figlib import FULL, figure


@figure("b3-04-summary-copying", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Four panels. Two helices, each with one dark and one pale strand. An oxygen, a phosphorus and an oxygen in one line with two magnesium ions above. A fork with one long new strand and two pieces. Three gates with the shares ten to the minus five, minus two and minus three.")
def summary(c):
    page(c, FULL, 3.1)
    for k, t in enumerate(("half old, half new", "one bond, two ions", "one fork, two lanes", "three tests in a row")):
        x, y = 0.1 + 6.75 * (k % 2), 4.05 - 3.95 * (k // 2)
        panel(c, x, y, x + 6.55, y + 3.75, GREY, 0.965)
        words(c, x + 3.27, y + 3.35, t)
    for x in (1.2, 2.7):
        twist(c, x, 4.4, 2.55, 0.38, OLD, NEW, 1.25, 2.6)
    lines(c, 3.7, 6.2, ("each daughter keeps", "one old strand"), "right")
    y = 5.1
    pts = ((8.0, "O", "#B91C1C"), (9.9, "P", PHOSPHORUS), (11.5, "O", "#B91C1C"))
    bond(c, (8.25, y), (9.65, y), dash="dashed")
    bond(c, (10.15, y), (11.25, y))
    for u, t, ink in pts:
        words(c, u, y, t, colour=ink)
    for u in (8.9, 10.7):
        ion(c, u, y + 1.1, 0.42)
    words(c, 8.0, y - 0.6, "end 3′".replace("′", r"\textquotesingle{}"))
    words(c, 11.5, y - 0.6, "leaves with two more")
    fork(c, 0.6, 6.2, 1.6, 0.95, 0.95, 4.6, 0.3, 0.4, pieces=((3.75, 2.35), (2.1, 0.75)), marks=False, slope=0.7)
    for k, (share, t) in enumerate((("$10^{-5}$", "pocket"), ("$10^{-2}$", "second look"), ("$10^{-3}$", "repair"))):
        u = 8.0 + 2.1 * k
        c.rounded_rect(u - 0.75, 1.55, u + 0.75, 2.45, 0.1, fill=tint(HOLD, 0.8), color=HOLD, width=1.0)
        words(c, u, 2.0, share)
        words(c, u, 1.2, t)
        if k:
            words(c, u - 1.05, 2.0, r"$\times$")
    words(c, 10.1, 0.55, "one wrong letter in ten billion")
