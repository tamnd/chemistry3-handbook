"""F4, Chapter 3, fig:sal-permanganate-account. The oxidation numbers in KMnO4 as bars in two rows of the same length."""

from _f4_tags import MINUS, PLUS, page, tint

from chb.figlib import WIDE, figure

U = 1.05
assert 1 + 7 == 4 * 2


@figure("f4-03-permanganate-account", size=(WIDE, 1.15), aspect="auto", kind="story",
        alt="Two rows of bars of the same length. The upper row has a bar of plus one for potassium and a bar of plus "
            "seven for manganese. The lower row has four bars of minus two, one for each oxygen.")
def permanganate_account(c):
    page(c, WIDE, 1.15)
    x0 = 1.95
    for y, row, colour, words in ((1.55, (("K", 1), ("Mn", 7)), PLUS, "plus"), (0.55, (("O", 2),) * 4, MINUS, "minus")):
        x = x0
        c.text((x0 - 0.25, y + 0.36), r"\strut " + words, pos="left", gap=0, color=colour)
        for sym, n in row:
            c.rounded_rect(x + 0.03, y, x + n * U - 0.03, y + 0.74, 0.06, color=colour, width=0.9, fill=tint(colour, 0.86))
            c.label((x + n * U / 2, y + 0.38), rf"\mathrm{{{sym}}}" if n == 1 else rf"\mathrm{{{sym}}}\;\;{{{'+' if colour == PLUS else '-'}}}{n}",
                    pos="center")
            if n == 1:
                c.label((x + n * U / 2, y + 1.02), "+1", pos="center", color=colour)
            x += n * U
        assert abs(x - x0 - 8 * U) < 1e-9
