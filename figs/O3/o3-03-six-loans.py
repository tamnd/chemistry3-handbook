"""O3, Chapter 3: six loans."""

from _o3_03_draw import FULL, page, EMPTY_INK, end, FULL_INK, GREY, words, figure


@figure("o3-03-six-loans", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Six small drawings of ethane from the end in the gap form. In the upper row the full bond, blue, is a front bond "
            "at 12, 4 and 8 o'clock, and the empty partner, orange, is the back bond opposite to it. In the lower row the "
            "roles are exchanged.")
def six_loans(c):
    page(c, FULL, 2.9)
    for row, (y, side, other, name) in enumerate(((5.2, "f", "b", "front lends"), (1.75, "b", "f", "back lends"))):
        words(c, 0.2, y, name, pos="right")
        for k in range(3):
            x = 4.1 + 3.65 * k
            a = (side, k) if side == "f" else (side, (k + 1) % 3)
            b = (other, (k + 1) % 3) if side == "f" else (other, k)
            ink = {(s, i): "#B8BDC6" for s in "fb" for i in range(3)}
            ink[a], ink[b] = FULL_INK, EMPTY_INK
            end(c, x, y, 60, inks=ink, thick={a: 2.6, b: 2.6}, r=0.45, reach=1.12)
    c.segment((0.2, 3.47), (13.3, 3.47), color=GREY, width=0.5)
    words(c, 0.2, 4.7, "full", FULL_INK, pos="right")
    words(c, 0.2, 4.25, "empty partner", EMPTY_INK, pos="right")
