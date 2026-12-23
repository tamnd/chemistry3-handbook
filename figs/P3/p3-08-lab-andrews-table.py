"""P3, Chapter 8, fig:fug-andrews-table. Table I of Andrews, 1869: fourteen readings at 13.1 degrees."""

from _p3_08 import andrews, page, words

from chb.figlib import FULL, figure


@figure("p3-08-lab-andrews-table", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Fourteen pairs of pressure in atm and volume in parts: 47.50 and 234.1, 48.76 and 221.7, 48.89 and 220.3, 49.00 and 168.2, 49.08 and 125.5, 49.15 and 92.7, 49.28 and 66.3, 49.45 "
            "and 52.0, 49.63 and 46.3, 50.15 and 38.5, 50.38 and 37.8, 54.56 and 37.1, 75.61 and 35.6, 90.43 and 34.9.")
def table(c):
    page(c, FULL, 1.9)
    rows = [(r[0], r[1]) for r in andrews(1)]
    assert len(rows) == 14 and rows[0] == (47.5, 234.1) and rows[-1] == (90.43, 34.9), rows
    for half, y in ((rows[:7], 4.3), (rows[7:], 1.75)):
        words(c, 0.2, y, "pressure in atm", pos="right")
        words(c, 0.2, y - 0.75, "volume in parts", pos="right")
        for k, (p, v) in enumerate(half):
            words(c, 4.0 + 1.5 * k, y, f"{p:.2f}")
            words(c, 4.0 + 1.5 * k, y - 0.75, f"{v:.1f}")
        for h in (0.45, -1.2):
            c.segment((0.2, y + h), (13.4, y + h), color="ink", width=0.9)
        c.segment((0.2, y - 0.375), (13.4, y - 0.375), color="light", width=0.7)
