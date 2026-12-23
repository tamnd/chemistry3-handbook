"""E1, Chapter 7, fig:bak-solution-counting-units. Six units of baking soda and four hydrogen ions, counted step by step."""

from _e1_07 import ACID, BASE, page

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import chem as ch

H = 2.3
SODA, ACIDS = 6, 4
COLUMNS = ((2.4, "baking soda"), (6.9, "hydrogen ions"), (10.4, "gas"))


@figure("e1-07-solution-counting-units", size=(FULL, H), kind="particles",
        alt="Five rows. At the start there are six units of baking soda and four hydrogen ions. In each step one of both goes and one molecule of gas comes. After four steps "
            "there are two units of baking soda, no hydrogen ion and four molecules of gas.")
def solution_counting_units(c):
    page(c, FULL, H)
    for x, words in COLUMNS:
        c.text((x - 0.2, 5.4), words, pos="right", gap=0)
    c.segment((0.05, 5.05), (13.4, 5.05), color="muted", width=0.7)
    for k in range(ACIDS + 1):
        y = 4.6 - 0.95 * k
        ch.conserved({"HCO3-": SODA, "H+": ACIDS}, {s: n for s, n in {"HCO3-": SODA - k, "H+": ACIDS - k, "CO2": k, "H2O": k}.items() if n})
        c.text((0.05, y), "start" if k == 0 else f"step {k}", pos="right", gap=0)
        for i in range(SODA if k < ACIDS else SODA - k):
            here = i < SODA - k
            c.circle((COLUMNS[0][0] + 0.62 * i, y), 0.24, color=BASE if here else "#D4D4D8", width=0.8, fill=tint(BASE, 0.6) if here else "white", layer=FILL)
        for i in range(ACIDS):
            here = i < ACIDS - k
            c.circle((COLUMNS[1][0] + 0.62 * i, y), 0.24, color=ACID if here else "#D4D4D8", width=0.8, fill=tint(ACID, 0.6) if here else "white", layer=FILL)
        for i in range(k):
            c.circle((COLUMNS[2][0] + 0.62 * i, y), 0.24, color="muted", width=0.8, fill="white", layer=FILL)
    c.path([(2.0, 0.42), (3.42, 0.42), (3.42, 1.18), (2.0, 1.18)], closed=True, color=BASE, width=0.9, dash="dashed")
    c.text((3.5, 0.8), "left for the heat", pos="right", gap=2, color=BASE)
