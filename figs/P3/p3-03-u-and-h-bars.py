"""P3, Chapter 3, fig:tab-bars. The two heats of the five reactions, with one scale."""

from _p3_03 import HEAT, RT, STOCK, STRUT, page, tint, words

from chb.figlib import FULL, figure

ZN = -153.89                                             # Zn2+ in water, wagman1968, page 233
ROWS = (("C burns", -393.51, 0), ("methane burns", -393.51 + 2 * -285.83 + 74.81, -2), ("hydrogen burns", -285.83, -1.5),
        ("ammonia forms", 2 * -45.94, -2), ("zinc in acid", ZN, 1))
SCALE, X0 = 8.4 / 900, 3.0


@figure("p3-03-u-and-h-bars", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Five pairs of bars for the heat that goes out in kJ/mol, closed and then open. Carbon 393.5 and 393.5; methane 885.4 and 890.4; hydrogen 282.1 and "
            "285.8; ammonia 86.9 and 91.9; zinc in acid 156.4 and 153.9.")
def bars(c):
    page(c, FULL, 2.75)
    for k, (name, h, dn) in enumerate(ROWS):
        u, y = h - dn * RT, 5.45 - 1.12 * k
        words(c, X0 - 0.2, y, name, pos="left")
        for d, v, col, fill in ((0.21, u, STOCK, tint(STOCK, 0.55)), (-0.21, h, HEAT, tint(HEAT, 0.5))):
            w = -v * SCALE
            c.path([(X0, y + d - 0.17), (X0 + w, y + d - 0.17), (X0 + w, y + d + 0.17), (X0, y + d + 0.17)], closed=True, fill=fill, color=col, width=0.8)
            c.text((X0 + w + 0.12, y + d), STRUT + f"${-v:.1f}$", color=col, pos="right", gap=0, size="footnotesize")
    c.segment((X0, 0.6), (X0, 5.95), color="ink", width=1.0)
    c.text((X0, 6.45), STRUT + r"closed, $-\Delta U$", color=STOCK, pos="right", gap=0)
    c.text((X0 + 2.9, 6.45), STRUT + r"open, $-\Delta H$", color=HEAT, pos="right", gap=0)
    words(c, 13.2, 0.35, "heat that goes out, in kJ/mol", "mutedtext", pos="left")
