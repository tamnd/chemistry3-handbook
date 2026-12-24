"""O2, Chapter 3, fig:imi-check-glasses. Three glasses and three cards, for the check."""

from _o2_03 import FULL, card, figure, page, tag, tint, words

H = 1.5


@figure("o2-03-check-three-glasses", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three glasses in a row with the words pH 4, pH 5 and pH 6. Beside them are three cards with the letters P, Q and R, and with the number 9 "
            "on P, the number 5 on Q and the number 7 on R.")
def glasses(c):
    page(c, FULL, H)
    for k, ph in enumerate((4, 5, 6)):
        x = 0.5 + 2.1 * k
        c.polygon([(x, 0.95), (x + 1.3, 0.95), (x + 1.3, 2.4), (x, 2.4)], fill=tint("#1D4ED8", 0.9), color=None)
        c.path([(x - 0.07, 3.2), (x, 3.1), (x, 0.95), (x + 1.3, 0.95), (x + 1.3, 3.1), (x + 1.37, 3.2)], color="ink", width=1.1)
        c.segment((x, 2.4), (x + 1.3, 2.4), color="muted", width=0.7)
        words(c, x + 0.65, 0.45, f"pH {ph}")
    for k, (t, n) in enumerate((("P", 9), ("Q", 5), ("R", 7))):
        x = 7.2 + 2.1 * k
        card(c, x, 0.75, x + 1.85, 3.2)
        tag(c, x + 0.38, 2.82, t)
        words(c, x + 0.95, 1.95, "amine")
        words(c, x + 0.95, 1.35, f"number {n}")
