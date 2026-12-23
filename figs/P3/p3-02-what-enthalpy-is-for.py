"""P3, Chapter 2, fig:acc-enthalpy. Two accounts for one event at fixed pressure: with U and with H."""

from _p3 import GIBBS, HEAT, STOCK, STRUT, WORK, page, tint

from chb.figlib import FULL, figure

W, H = FULL, 2.15


@figure("p3-02-what-enthalpy-is-for", size=(W, H), kind="drawing",
        alt="Two account books for one event at fixed pressure. The book with U has two lines, the heat q and the work of the air, minus p delta V. The book with H has one line: delta H equals q.")
def books(c):
    page(c, W, H)
    for x, head, colour, rows, total in ((0.4, "the account with $U$", STOCK, (("heat", "$q$", HEAT), ("work of the air", r"$-p\,\Delta V$", WORK)), r"$\Delta U = q - p\,\Delta V$"),
                                         (7.2, "the account with $H$", GIBBS, (("heat", "$q$", HEAT),), r"$\Delta H = q$")):
        c.rounded_rect(x, 0.35, x + 5.85, 4.3, 0.12, color=colour, width=1.3, fill=tint(colour, 0.94))
        c.text((x + 2.92, 4.75), STRUT + head, color=colour)
        for k, (a, b, col) in enumerate(rows):
            y = 3.65 - 0.95 * k
            c.text((x + 0.4, y), STRUT + a, pos="right", gap=0, color=col)
            c.text((x + 5.4, y), b, pos="left", gap=0, color=col)
            c.segment((x + 0.3, y - 0.42), (x + 5.55, y - 0.42), color="light", width=0.8)
        c.segment((x + 0.3, 1.55), (x + 5.55, 1.55), color=colour, width=1.4)
        c.text((x + 0.4, 0.95), STRUT + "change", pos="right", gap=0)
        c.text((x + 5.4, 0.95), total, pos="left", gap=0, color=colour)
    c.text((7.6, 2.7), STRUT + "the work of the air is already", pos="right", gap=0, color="mutedtext")
    c.text((7.6, 2.25), STRUT + "in the stock", pos="right", gap=0, color="mutedtext")
