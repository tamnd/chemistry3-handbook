"""O2, Chapter 10, fig:dir-chooser, the still picture: the guest OCH3 and the newcomer at para. The moving picture is interactive/guest-chooser."""

from _o2 import page
from _o2_10 import CENTRE, GREY, POOR, arenium, ion, pair, panel, plus, same, say, tint

from chb.figlib import FULL, figure

H = 2.45
B = 0.55
GUESTS = ("CH$_3$", "OCH$_3$", "Cl", "CO$_2$CH$_3$", r"N(CH$_3$)$_3^+$")


def choice(c, x, y, words, on, wide):
    c.rounded_rect(x, y - 0.25, x + wide, y + 0.25, 0.1, color=CENTRE if on else GREY, width=1.4 if on else 0.6, fill=tint(CENTRE, 0.85) if on else "white")
    say(c, x + wide / 2, y, words, "ink" if on else GREY)


@figure("o2-10-guest-chooser", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rows of choices: five guests, with OCH3 chosen, and the three places, with para chosen. Under them the four drawings of the ion of anisole with E opposite the guest. The one with the plus under the guest is framed, and the words say: it helps.")
def chooser(c):
    page(c, FULL, H)
    for k, words in enumerate(GUESTS):
        choice(c, 0.15 + 1.62 * k, 5.8, words, k == 1, 1.5)
    for k, words in enumerate(("ortho", "meta", "para")):
        choice(c, 8.75 + 1.55 * k, 5.8, r"\textit{" + words + "}", k == 2, 1.4)
    order = sorted(range(3), key=lambda k: ion(4)[k][0] == 1) + [3]
    for n, k in enumerate(order):
        x = 1.6 + 3.3 * n
        if k < 3 and ion(4)[k][0] == 1:
            panel(c, x - 1.15, 1.05, x + 1.3, 4.55, CENTRE, tint(CENTRE, 0.92), 1.2)
        r = arenium(c, x, 2.75, 4, k, "OCH3", B)
        pair(c, r.head, 180)
        if k == 3:
            plus(c, r.head + (0.0, 0.3), POOR)
        else:
            pair(c, r.head, 90)
        if n:
            same(c, x - 1.68, 2.75, 0.36)
    say(c, 6.7, 0.45, "the plus stands under the guest, and the guest helps it")
