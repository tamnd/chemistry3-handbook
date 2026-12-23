"""A2, Chapter 9, fig:exh-count. The account of 2-phenylethanol: the formula less the pieces of the sheet."""

from _a2_09 import FULL, GREY, PROTON, STRUT, WRONG, figure, page, tint

ROWS = (("the formula, from the mass", (8, 10, 1), "ink"), ("less the ring, at 7.3", (-6, -5, 0), PROTON),
        ("less a CH$_2$, at 3.83", (-1, -2, 0), PROTON), ("less a CH$_2$, at 2.85", (-1, -2, 0), PROTON))
LEFT = tuple(sum(r[1][k] for r in ROWS) for k in range(3))
assert LEFT == (0, 1, 1)


@figure("a2-09-count-against-formula", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="An account with columns for C, H and O. The formula has 8, 10 and 1. The ring takes 6 and 5, and two groups of one C and two H are taken "
            "off. The last line has 0, 1 and 1, and beside it stands: one OH has not answered.")
def account(c):
    page(c, FULL, 2.3)
    xs = (6.1, 7.4, 8.7)
    for x, w in zip(xs, "CHO", strict=True):
        c.text((x, 5.45), STRUT + w)
    c.segment((0.4, 5.12), (9.3, 5.12), color="ink", width=0.6)
    for k, (words, n, ink) in enumerate(ROWS):
        y = 4.72 - 0.72 * k
        c.text((0.5, y), STRUT + words, color=ink, pos="right", gap=0)
        for x, v in zip(xs, n, strict=True):
            c.text((x, y), STRUT + (f"${v}$" if v or not k else "0"), color=ink if v else GREY)
    c.segment((0.4, 2.1), (9.3, 2.1), color="ink", width=1.2)
    c.rounded_rect(5.55, 1.2, 9.25, 1.95, 0.1, color=WRONG, width=1.4, fill=tint(WRONG, 0.9))
    c.text((0.5, 1.57), STRUT + "who has not answered", color=WRONG, pos="right", gap=0)
    for x, v in zip(xs, LEFT, strict=True):
        c.text((x, 1.57), STRUT + str(v), color=WRONG)
    c.arrow((9.4, 1.57), (10.3, 1.57), color=WRONG, width=1.3)
    c.text((11.75, 1.57), STRUT + "one OH", color=WRONG, size="large")
    c.text((0.5, 0.5), STRUT + "Come out even? Then all have answered. Less than zero? Then a number is wrong.", color="mutedtext", pos="right", gap=0)
