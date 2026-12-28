"""Q2, Chapter 2, fig:lev-mixing. One reaction with the same set on both sides, and with the smaller set on one side. Data: data/Q2/methods-15."""
from _q2_02 import BAD, FULL, GOOD, INK, KJ, SET, STRUT, bar, card, figure, num, page, table, tint
from _q2_02_shop import formula, shop

METHOD, LARGE, SMALL, REACTION = "B3LYP", "def2-tzvp", "6-31g*", "ethanol"


@figure("q2-02-mixing-is-no-saving", size=(FULL, 2.3), kind="drawing",
        alt="The equation ethene plus water gives ethanol, twice. Above, all three molecules stand in the set def2-TZVP and the computed energy is a short bar near the reference. "
            "Below, ethanol alone stands in 6-31G*, and the bar is many times as long and points the wrong way.")
def mixing(c):
    page(c, FULL, 2.3)
    b = shop()
    large, small = b[METHOD, LARGE]["energy"], b[METHOD, SMALL]["energy"]
    left = large["c2h4"] + large["h2o"]
    known = next(float(r["reference_kJ_mol"]) for r in table("methods-15", "errors") if r["reaction"] == REACTION)
    values = ((large["ethanol"] - left) * KJ, (small["ethanol"] - left) * KJ)
    low, high = min(0, known, *values), max(0, known, *values)
    unit = 11.2 / (high - low)
    zero = 0.9 - low * unit
    for y, last, v, colour in ((4.6, LARGE, values[0], GOOD), (1.75, SMALL, values[1], BAD)):
        for i, (word, basis) in enumerate((("C2H4", LARGE), ("H2O", LARGE), ("C2H5OH", last))):
            x, shade = 1.2 + 4.0 * i, INK if basis == LARGE else BAD
            card(c, x, y, x + 2.9, y + 0.95, color=shade, fill=tint(shade, 0.92), width=1.0)
            c.text((x + 1.45, y + 0.68), STRUT + formula(word))
            c.text((x + 1.45, y + 0.26), STRUT + METHOD + "/" + SET[basis], size="small", color=shade)
        c.text((4.65, y + 0.48), "$+$", size="large")
        c.arrow((8.25, y + 0.48), (9.05, y + 0.48), color=INK, width=1.2)
        bar(c, min(zero, zero + v * unit), y - 0.68, max(zero, zero + v * unit), y - 0.3, colour)
        c.text((zero + v * unit if v * unit > 0 else zero, y - 0.49), STRUT + num(v, 0, sign=True) + " kJ/mol", pos="left" if v * unit > 9 else "right", gap=5)
        c.segment((zero, y - 0.85), (zero, y - 0.13), color=INK, width=1.0)
        c.segment((zero + known * unit, y - 0.85), (zero + known * unit, y - 0.13), color="muted", width=1.2, dash="dashed")
    c.text((0.4, 0.3), STRUT + "dashed: the reference, " + num(known, 0, sign=True) + " kJ/mol", pos="right", gap=0, size="small", color="muted")
