"""P3, Chapter 6, fig:gib-from-two-accounts-to-one. The account of the room goes into the system."""

from _p3_06 import ENTROPY, FREE, HEAT, box, link, page, say

from chb.figlib import FULL, figure

H = 2.3


@figure("p3-06-from-two-accounts-to-one", size=(FULL, H), kind="drawing",
        alt="Three boxes with arrows. First: two accounts, the entropy of the system plus that of the room is not below zero. The room gets the heat minus delta H at T. Second: all is written with the "
            "system. Multiply by minus T, and the sign turns. Third: one account, delta H minus T delta S is not above zero.")
def one_account(c):
    page(c, FULL, H)
    a = box(c, 1.95, 3.0, 3.6, 2.0, ["two accounts", r"$\Delta S + \Delta S_\mathrm{room} \ge 0$"], ENTROPY, line=0.75)
    b = box(c, 6.75, 3.0, 3.1, 2.0, ["only the system", r"$\Delta S - \dfrac{\Delta H}{T} \ge 0$"], HEAT, line=0.95)
    d = box(c, 11.55, 3.0, 3.6, 2.0, ["one account", r"$\Delta H - T\,\Delta S \le 0$"], FREE, True, line=0.75)
    link(c, a, b)
    link(c, b, d)
    say(c, 4.45, 4.95, "the room gets", HEAT)
    say(c, 4.45, 4.5, r"$-\Delta H$, at $T$", HEAT)
    say(c, 9.05, 4.95, "times $-T$:", FREE)
    say(c, 9.05, 4.5, "the sign turns", FREE)
    say(c, 11.55, 1.45, r"$\Delta G \le 0$", FREE, size="large")
    say(c, 1.95, 1.45, "the second law", "mutedtext")
