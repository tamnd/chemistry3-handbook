"""P2, Chapter 13, fig:sea-charge-gap. The ions that no acid can touch leave a gap of 2.30 mmol in the account of charge."""

from _p2_13 import BICARB, BORATE, CARB, PLUS, bar, table

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

MMOL = 35.16504 / 31.4038218 * 1000 * 1e-7
Q = {r["solute"]: int(r["charge"]) * int(r["x_1e-7"]) * MMOL for r in table("sea-water-reference", "composition.csv")}
WEAK = ("HCO3-", "CO3^2-", "B(OH)4-", "OH-")
UP = sum(q for q in Q.values() if q > 0)
DOWN = -sum(q for n, q in Q.items() if q < 0 and n not in WEAK)
GAP = UP - DOWN
assert (round(UP, 2), round(DOWN, 2), round(GAP, 2)) == (605.55, 603.25, 2.30)
assert abs(GAP + sum(Q[n] for n in WEAK)) < 1e-9 and [round(-Q[n], 2) for n in WEAK] == [1.72, 0.48, 0.10, 0.01]


@figure("p2-13-charge-gap", size=(FULL, 2.3), kind="graph",
        alt="Two long level bars. Plus: 605.55 millimoles of charge from sodium, magnesium, calcium, potassium and strontium. Minus: "
            "603.25 from chloride, sulfate, bromide and fluoride. The gap at the right end, 2.30, is drawn large below: "
            "hydrogencarbonate 1.72, carbonate 0.48, borate 0.10, and a line for hydroxide.")
def charge_gap(c):
    wide = 11.4
    k = wide / UP
    bar(c, 0, 3.6, wide, 4.3, PLUS, 0.6, "605.55 mmol of plus", math=False)
    bar(c, 0, 2.7, k * DOWN, 3.4, "#6B7280", 0.75, "603.25 mmol of minus, from the ions that no acid can touch", math=False)
    c.text((wide + 0.15, 3.05), "gap 2.30", pos="right", gap=0, color=CARB)
    a, b = 1.6, 1.6 + 8.6
    for p, q in (((k * DOWN, 2.7), (a, 1.45)), ((wide, 2.7), (b, 1.45))):
        c.segment(p, q, color="muted", width=0.6, dash="dashed")
    x = a
    for n, colour in zip(WEAK, (BICARB, CARB, BORATE, "ink")):
        w = (b - a) * -Q[n] / GAP
        bar(c, x, 0.6, x + w, 1.4, colour, 0.5 if n != "OH-" else 0.2, ch.tex(n) if w > 1 else "")
        if w > 1:
            c.text((x + w / 2, 0.32), f"{-Q[n]:.2f}", pos="center")
        x += w
    c.label((b + 0.15, 1.2), ch.tex("B(OH)4-") + r"\ 0.10", pos="right", gap=0, color=BORATE)
    c.label((b + 0.15, 0.72), ch.tex("OH-") + r"\ 0.01", pos="right", gap=0)
