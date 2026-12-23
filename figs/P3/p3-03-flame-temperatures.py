"""P3, Chapter 3, fig:tab-three-temps. Four flames, with whole products and with products that may break."""

from _p3_03 import HEAT, STOCK, STRUT, WORK, page, tint, words

from chb.figlib import FULL, figure

FLAMES = (("methane, oxygen", 5166, 3050), ("hydrogen, oxygen", 4931, 3075), ("hydrogen, air", 2520, 2379), ("methane, air", 2326, 2224))
PLATE = (1790, 2100)                                     # methane in air on a cooled plate, dlrflames2026
X0, K = 3.3, 8.6 / 5200


@figure("p3-03-flame-temperatures", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Four pairs of bars in kelvin. Methane in oxygen 5166 and 3050, hydrogen in oxygen 4931 and 3075, hydrogen in air 2520 and 2379, methane in air 2326 and 2224. "
            "A mark on the last pair goes from 1790 to 2100, measured.")
def four(c):
    page(c, FULL, 2.65)
    for k, (name, whole, real) in enumerate(FLAMES):
        y = 5.55 - 1.18 * k
        words(c, X0 - 0.2, y, name, pos="left")
        c.path([(X0, y - 0.36), (X0 + K * whole, y - 0.36), (X0 + K * whole, y + 0.36), (X0, y + 0.36)], closed=True, fill=tint(HEAT, 0.85), color=HEAT, width=0.7)
        c.path([(X0, y - 0.2), (X0 + K * real, y - 0.2), (X0 + K * real, y + 0.2), (X0, y + 0.2)], closed=True, fill=tint(HEAT, 0.25), color=None)
        c.text((X0 + K * real - 0.12, y), STRUT + f"${real}$", color="white", pos="left", gap=0, size="footnotesize")
        c.text((X0 + K * whole + 0.12, y), STRUT + f"${whole}$ K", color=HEAT, pos="right", gap=0, size="footnotesize")
    y = 5.55 - 1.18 * 3
    a, b = X0 + K * PLATE[0], X0 + K * PLATE[1]
    c.segment((a, y - 0.52), (b, y - 0.52), color=WORK, width=3.0)
    words(c, b + 0.2, y - 0.62, "measured on a cooled plate, 1790 to 2100 K", WORK, pos="right", size="footnotesize")
    c.segment((X0, 1.4), (X0, 6.05), color="ink", width=1.0)
    c.text((X0, 0.65), STRUT + "pale: whole products", color=STOCK, pos="right", gap=0, size="footnotesize")
    c.text((X0 + 4.3, 0.65), STRUT + "full: products may break", color=STOCK, pos="right", gap=0, size="footnotesize")
