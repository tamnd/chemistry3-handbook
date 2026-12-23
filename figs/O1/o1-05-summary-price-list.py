"""O1, Chapter 5, fig:trn-summary. The price list of shape on one scale."""

from _o1_05r import CENTRE, COST, DEAR, GAUCHE, METHYL, SHAPE, page, ph, tint

from chb.figlib import FULL, figure

H = 3.4
ROWS = ((r"two gauche CH$_3$ groups", GAUCHE), (r"H hides H", 4.2), (r"CH$_3$ hides H", 5.9), (r"upright CH$_3$ group", METHYL),
        (r"CH$_3$ hides CH$_3$", 10.7), (r"ethane, eclipsed", SHAPE["ethane eclipsed"]), (r"upright C(CH$_3$)$_3$ group", COST["C(CH3)3"]),
        ("twist form of the ring", SHAPE["twist"]), ("hill of the flip", SHAPE["half-chair"]))
HILLS = {"H hides H", r"CH$_3$ hides H", r"CH$_3$ hides CH$_3$", "ethane, eclipsed", "hill of the flip"}
assert [v for _, v in ROWS] == sorted(v for _, v in ROWS)


@figure("o1-05-summary-price-list", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Lying bars of nine prices in kilojoules per mole: gauche pair 3.8, H hides H 4.2, CH3 hides H 5.9, upright CH3 7.3, CH3 hides CH3 10.7, "
            "eclipsed ethane 12.5, upright tert-butyl 20.5, twist form 21, hill of the flip 43.")
def price_list(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 45), (0, len(ROWS)), box=(4.9, 1.2, 12.5, 8.4))
    f.axes("", "", xticks=(0, 10, 20, 30, 40), yticks=[], over=0.0)
    c.text((8.7, 0.4), "kJ/mol")
    for k, (name, v) in enumerate(ROWS):
        y = len(ROWS) - k - 0.5
        ink = DEAR if name in HILLS else CENTRE
        c.polygon([f(0, y - 0.27), f(v, y - 0.27), f(v, y + 0.27), f(0, y + 0.27)], fill=tint(ink, 0.7), color=ink, width=0.9)
        c.text(f(v, y) + (0.42, 0), f"{v:.0f}" if v in (21, 43) else f"{v:.1f}")
        c.text((2.4, f(0, y)[1]), name)
