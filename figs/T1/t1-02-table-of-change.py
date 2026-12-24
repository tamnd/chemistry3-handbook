"""T1, Chapter 2, Section 3. The form for a change between moles and mass."""

from _t1 import MASS, SUGAR, page, tint, words

from chb.figlib import BACK, FULL, figure

H = 2.35
COLS = ((0.3, 2.6, "substance"), (2.8, 5.9, "amount, mol"), (7.3, 9.5, "M, g/mol"), (10.2, 13.2, "mass, g"))
ROWS = ("A", "B", "C")


@figure("t1-02-table-of-change", size=(FULL, H), kind="drawing",
        alt="An empty form with the columns substance, amount in moles, molar mass M, and mass in grams, and rows for A, B, C and the sum. An arrow at the top runs from amount to mass: multiply each row by its M. An arrow at the bottom runs back: divide each row by its M. The cell of M in the row of the sum is crossed out.")
def way(c):
    page(c, FULL, H)
    top, h = 4.75, 0.62
    for x0, x1, t in COLS:
        colour = SUGAR if "mol" in t and "g" not in t else MASS
        for k in range(5):
            y = top - h * k
            if k == 4 and t.startswith("M"):
                c.segment((x0 + 0.7, y - h / 2), (x1 - 0.7, y - h / 2), color="mutedtext", width=1.0)
                continue
            c.path([(x0, y), (x1, y), (x1, y - h), (x0, y - h)], closed=True, color="mutedtext", width=0.8,
                   fill=tint(colour, 0.85) if k in (0, 4) else "white", layer=BACK)
        words(c, (x0 + x1) / 2, top - h / 2, t)
    for k, r in enumerate((*ROWS, "sum")):
        words(c, 1.45, top - h * (k + 1.5), r)
    c.path([(4.35, top + 0.15), (4.35, top + 0.5), (11.7, top + 0.5), (11.7, top + 0.12)], arrow="->", color=MASS, width=1.4)
    words(c, 8.03, top + 0.85, "multiply each row by its own M", colour=MASS)
    b = top - 5 * h
    c.path([(11.7, b - 0.15), (11.7, b - 0.5), (4.35, b - 0.5), (4.35, b - 0.12)], arrow="->", color=SUGAR, width=1.4)
    words(c, 8.03, b - 0.85, "divide each row by its own M", colour=SUGAR)
