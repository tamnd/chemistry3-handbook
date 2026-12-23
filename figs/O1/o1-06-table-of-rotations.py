"""O1, Chapter 6, fig:mir-rotations. Ten specific rotations as bars from zero, with the solvent. The values are those of the records of
PubChem and, for the sugars, of the tables of the Bureau of Standards of 1918 (5 g in 100 g of solution, for fructose and glucose)."""

from _o1_06 import IN, LIGHT, page, tint, words

from chb.figlib import FULL, figure

TEN = (("maltose", "water", 138.4), ("(+)-limonene", "none", 123.8), ("sucrose", "water", 66.5), ("glucose", "water", 52.6),
       ("L-alanine", "strong HCl", 13.7), ("escitalopram", "methanol", 12.3), ("L-alanine", "water", 2.4), ("fructose", "water", -89.4),
       ("quinine", "chloroform", -117.0), ("quinine", r"alcohol 97 \%", -169.0))


@figure("o1-06-table-of-rotations", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Bars for ten specific rotations: maltose in water +138.4, (+)-limonene without a solvent +123.8, sucrose in water +66.5, glucose in water "
            "+52.6, L-alanine in strong HCl +13.7, escitalopram in methanol +12.3, L-alanine in water +2.4, fructose in water -89.4, quinine in "
            "chloroform -117, quinine in alcohol of 97 percent -169.")
def ten(c):
    page(c, FULL, 2.75)
    x0, k = 9.2, 0.0195
    words(c, 0.15, 6.65, "substance", "mutedtext", pos="right")
    words(c, 2.65, 6.65, "solvent", "mutedtext", pos="right")
    words(c, x0, 6.65, "0", "mutedtext")
    c.segment((x0, 0.1), (x0, 6.4), color="ink", width=1.0)
    assert [v for *_, v in TEN] == sorted((v for *_, v in TEN), reverse=True)
    twice = {"quinine", "L-alanine"}
    for i, (name, solvent, v) in enumerate(TEN):
        y = 6.05 - 0.63 * i
        if name in twice:
            c.path([(0, y - 0.3), (13.4, y - 0.3), (13.4, y + 0.3), (0, y + 0.3)], closed=True, fill=tint("#64748B", 0.9), color=None, layer=0)
        words(c, 0.15, y, name, pos="right")
        words(c, 2.65, y, solvent, pos="right")
        col = LIGHT if v > 0 else IN
        c.path([(x0, y - 0.17), (x0 + k * v, y - 0.17), (x0 + k * v, y + 0.17), (x0, y + 0.17)], closed=True, fill=tint(col, 0.35), color=col, width=0.8)
        shown = f"+{v:.1f}" if v > 0 else (f"$-{-v:.0f}$" if v == int(v) else f"$-{-v:.1f}$")
        right = v > 0
        words(c, x0 + k * v + (0.12 if right else -0.12), y, shown, col, pos="right" if right else "left")
